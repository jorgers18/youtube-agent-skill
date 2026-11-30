"""Generate narration with Chatterbox and check every line with Whisper.

Runs inside the studio venv (see studio/setup.sh). Usage:
    tts_verify.py <work_dir> <lines.json> <voice.json> [line_index ...]
Writes <work_dir>/s<i>.wav and <work_dir>/words.json. Each line is retried until Whisper hears
the exact script (similarity >= 0.95), the last words are present and nothing extra trails it.
"""
import difflib, json, os, re, sys
import torch, torchaudio as ta
from num2words import num2words
from chatterbox.mtl_tts import ChatterboxMultilingualTTS
from faster_whisper import WhisperModel

work, lines_p, voice_p = sys.argv[1:4]
only = [int(x) for x in sys.argv[4:]]
lines = json.load(open(lines_p)); voice = json.load(open(voice_p))
os.makedirs(work, exist_ok=True)
tts = ChatterboxMultilingualTTS.from_pretrained(device="cpu")
asr = WhisperModel(voice.get("whisper", "small"), device="cpu", compute_type="int8")


ALIASES = {k.lower(): v.lower() for k, v in voice.get("aliases", {}).items()}


def norm(s):
    s = s.lower()
    for k, v in ALIASES.items():  # what Whisper writes -> how the script spells it for the voice
        s = s.replace(k, v)
    s = re.sub(r"\d+", lambda m: " " + num2words(int(m.group()), lang="es") + " ", s)
    s = re.sub(r"[^a-záéíóúüñ ]", " ", s)
    return s.split()


def trim_lead(w, sr, th=0.012):
    e = w.abs().squeeze(0); idx = (e > th).nonzero()
    if len(idx) == 0:
        return w
    w = w[:, max(0, int(idx[0]) - int(0.05 * sr)):]
    f = int(0.015 * sr); w[:, :f] *= torch.linspace(0, 1, f)
    return w


def transcribe(w):
    a = ta.functional.resample(w.mean(0), tts.sr, 16000).numpy()
    segs, _ = asr.transcribe(a, language="es", word_timestamps=True)
    return [(x.word.strip(), float(x.start), float(x.end)) for s in segs for x in s.words]


wp = os.path.join(work, "words.json")
out = json.load(open(wp)) if os.path.exists(wp) else {}
kw = dict(language_id="es", exaggeration=voice.get("exaggeration", 0.5), cfg_weight=voice.get("cfg_weight", 0.5),
          temperature=voice.get("temperature", 0.8))
if voice.get("reference"):
    kw["audio_prompt_path"] = os.path.expanduser(os.path.expandvars(voice["reference"]))
tries = voice.get("max_tries", 6)

for i, text in enumerate(lines):
    if only and i not in only:
        continue
    ref = norm(text); best = None
    for k in range(tries):
        w = trim_lead(tts.generate(text, **kw), tts.sr)
        words = transcribe(w); hyp = norm(" ".join(x[0] for x in words))
        sim = difflib.SequenceMatcher(None, ref, hyp).ratio()
        tail = bool(hyp) and hyp[-1] == ref[-1] and len(hyp) <= len(ref) + 1
        print(f"line {i} try {k}: sim={sim:.2f} tail={'ok' if tail else 'BAD'} :: {' '.join(hyp)}", flush=True)
        score = sim + (0.2 if tail else 0)
        if best is None or score > best[0]:
            best = (score, w, words, sim, tail)
        if sim >= 0.95 and tail:
            break
    _, w, words, sim, tail = best
    # cut right after the last scripted word, so trailing artefacts never reach the video
    last = ref[-1]
    ends = [e for wd, s, e in words if last in norm(wd)]
    end = min((ends[-1] if ends else words[-1][2]) + 0.25, w.shape[-1] / tts.sr)
    w = w[:, :int(end * tts.sr)]
    g = int(0.08 * tts.sr); w[:, -g:] *= torch.linspace(1, 0, g)
    ta.save(os.path.join(work, f"s{i}.wav"), w, tts.sr)
    out[str(i)] = {"words": words, "sim": round(sim, 3), "tail_ok": tail, "dur": end, "text": text}
    json.dump(out, open(wp, "w"), ensure_ascii=False, indent=1)
print("TTS_DONE", flush=True)
