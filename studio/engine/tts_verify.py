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
ENGINE = voice.get("engine", "chatterbox")
tts = ChatterboxMultilingualTTS.from_pretrained(device="cpu") if ENGINE == "chatterbox" else None
SR = tts.sr if tts else 24000


def eleven(text):
    """ElevenLabs TTS. The API key is injected by the environment's network proxy (Network secret for
    api.elevenlabs.io, header xi-api-key), so the value sent here is only a placeholder."""
    import io, subprocess, urllib.request
    hdr = {"xi-api-key": os.environ.get("ELEVENLABS_API_KEY", "placeholder"), "Content-Type": "application/json"}
    vid = voice.get("voice_id")
    if not vid:  # look the voice up by name, e.g. "Adam"
        req = urllib.request.Request("https://api.elevenlabs.io/v1/voices", headers=hdr)
        vs = json.load(urllib.request.urlopen(req, timeout=60))["voices"]
        match = [v for v in vs if v["name"].lower().startswith(voice["voice_name"].lower())]
        if not match:
            raise SystemExit(f"ElevenLabs voice {voice['voice_name']!r} not found; available: {[v['name'] for v in vs]}")
        vid = voice["voice_id"] = match[0]["voice_id"]
    body = json.dumps({"text": text, "model_id": voice.get("model_id", "eleven_multilingual_v2"),
                       "language_code": "es", "voice_settings": voice.get("settings", {})}).encode()
    req = urllib.request.Request(f"https://api.elevenlabs.io/v1/text-to-speech/{vid}?output_format=mp3_44100_128",
                                 data=body, headers=hdr, method="POST")
    mp3 = urllib.request.urlopen(req, timeout=120).read()
    wav = subprocess.run(["ffmpeg", "-v", "error", "-i", "pipe:0", "-ar", str(SR), "-ac", "1", "-f", "wav", "pipe:1"],
                         input=mp3, capture_output=True, check=True).stdout
    w, _ = ta.load(io.BytesIO(wav))
    return w


def speechma(text):
    """Speechma API. Key injected by the network proxy (Network secret for speechma.com, header X-API-Key)."""
    import io, subprocess, urllib.request
    hdr = {"X-API-Key": os.environ.get("SPEECHMA_API_KEY", "placeholder"), "Content-Type": "application/json"}
    vid = voice.get("voice_id")
    if not vid:  # look the voice up by name, e.g. "Ximena"
        req = urllib.request.Request("https://speechma.com/api/v1/voices", headers=hdr)
        data = json.load(urllib.request.urlopen(req, timeout=60))
        vs = data.get("voices", data.get("data", data)) if isinstance(data, dict) else data
        name = voice["voice_name"].lower()
        match = [v for v in vs if name in str(v.get("name", "")).lower()
                 and str(v.get("language", v.get("locale", ""))).lower().replace("_", "-").startswith(("es-es", "spanish (spain)", "es"))]
        if not match:
            raise SystemExit(f"Speechma voice {voice['voice_name']!r} not found")
        vid = voice["voice_id"] = match[0].get("voice_id", match[0].get("id"))
        print("speechma voice", voice["voice_name"], "->", vid, flush=True)
    body = {"text": text, "voice": vid}
    for k in ("rate", "pitch", "style"):
        if k in voice.get("settings", {}):
            body[k] = voice["settings"][k]
    req = urllib.request.Request("https://speechma.com/api/v1/tts", data=json.dumps(body).encode(), headers=hdr, method="POST")
    mp3 = urllib.request.urlopen(req, timeout=120).read()
    wav = subprocess.run(["ffmpeg", "-v", "error", "-i", "pipe:0", "-ar", str(SR), "-ac", "1", "-f", "wav", "pipe:1"],
                         input=mp3, capture_output=True, check=True).stdout
    w, _ = ta.load(io.BytesIO(wav))
    return w


def kokoro(text):
    """Kokoro (Apache-2.0, local). Runs kokoro-onnx with the system python via voice['script']."""
    import subprocess, tempfile
    out = tempfile.mktemp(suffix=".wav")
    script = os.path.expanduser(os.path.expandvars(voice["script"]))
    if not os.path.isabs(script):
        script = os.path.join(os.path.dirname(os.path.abspath(__file__)), os.path.basename(script))
    subprocess.run(["python3", script, voice["voice_name"],
                    str(voice.get("speed", 1.0)), out], input=text, text=True, check=True, capture_output=True)
    w, sr = ta.load(out)
    return ta.functional.resample(w.mean(0, keepdim=True), sr, SR)


def synth(text):
    if ENGINE == "kokoro":
        return kokoro(text)
    if ENGINE == "elevenlabs":
        return eleven(text)
    if ENGINE == "speechma":
        return speechma(text)
    return tts.generate(text, **kw)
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
    a = ta.functional.resample(w.mean(0), SR, 16000).numpy()
    segs, _ = asr.transcribe(a, language="es", word_timestamps=True)
    return [(x.word.strip(), float(x.start), float(x.end)) for s in segs for x in s.words]


wp = os.path.join(work, "words.json")
out = json.load(open(wp)) if os.path.exists(wp) else {}
kw = {} if ENGINE != "chatterbox" else dict(language_id="es", exaggeration=voice.get("exaggeration", 0.5), cfg_weight=voice.get("cfg_weight", 0.5),
          temperature=voice.get("temperature", 0.8))
if voice.get("reference") and ENGINE == "chatterbox":
    kw["audio_prompt_path"] = os.path.expanduser(os.path.expandvars(voice["reference"]))
tries = voice.get("max_tries", 6)

for i, text in enumerate(lines):
    if only and i not in only:
        continue
    ref = norm(text); best = None
    for k in range(tries):
        w = trim_lead(synth(text), SR)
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
    end = min((ends[-1] if ends else words[-1][2]) + 0.25, w.shape[-1] / SR)
    w = w[:, :int(end * SR)]
    g = int(0.08 * SR); w[:, -g:] *= torch.linspace(1, 0, g)
    ta.save(os.path.join(work, f"s{i}.wav"), w, SR)
    out[str(i)] = {"words": words, "sim": round(sim, 3), "tail_ok": tail, "dur": end, "text": text}
    json.dump(out, open(wp, "w"), ensure_ascii=False, indent=1)
print("TTS_DONE", flush=True)
