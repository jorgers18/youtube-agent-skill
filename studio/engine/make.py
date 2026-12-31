#!/usr/bin/env python3
"""Studio production CLI.

    python3 studio/engine/make.py preview <video_dir>   # stills of every scene, no voice needed
    python3 studio/engine/make.py tts     <video_dir> [i ...]  # narration (all lines, or only line i)
    python3 studio/engine/make.py render  <video_dir>   # animate + mux -> <video_dir>/out/video.mp4
    python3 studio/engine/make.py check   <video_dir>   # Whisper the final audio, compare to script
    python3 studio/engine/make.py kit     <video_dir>   # upload kit: out/upload.md
    python3 studio/engine/make.py all     <video_dir>   # tts + render + check + kit

Heavy deps live in $STUDIO_HOME (default ~/.studio); run studio/setup.sh once per machine.
"""
import difflib, json, os, re, subprocess, sys, shutil

ENGINE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ENGINE)
import core, sound, captions  # noqa: E402

HOME = os.path.expanduser(os.environ.get("STUDIO_HOME", "~/.studio"))
VPY = os.path.join(HOME, "venv", "bin", "python")
ENV = dict(os.environ, HF_HOME=os.path.join(HOME, "hf"), HF_HUB_DISABLE_XET="1", STUDIO_HOME=HOME)


def sh(*a, **k):
    subprocess.run(a, check=True, **k)


def need_setup():
    if not os.path.exists(VPY):
        raise SystemExit(f"Studio not set up: run  bash studio/setup.sh  (expects {VPY})")


def paths(vd):
    b = os.path.join(vd, "build"); o = os.path.join(vd, "out")
    for p in (b, o, os.path.join(b, "tts"), os.path.join(b, "audio")):
        os.makedirs(p, exist_ok=True)
    return b, o


def cmd_tts(vd, only=()):
    need_setup(); b, _ = paths(vd)
    v = core.load_video(vd); ch = core.load_channel(vd)
    json.dump(v.LINES, open(os.path.join(b, "lines.json"), "w"), ensure_ascii=False)
    json.dump(ch["voice"], open(os.path.join(b, "voice.json"), "w"))
    sh(VPY, os.path.join(ENGINE, "tts_verify.py"), os.path.join(b, "tts"), os.path.join(b, "lines.json"),
       os.path.join(b, "voice.json"), *[str(i) for i in only], env=ENV)


def prepare_audio(vd):
    """Apply channel tempo to the raw TTS lines; return per-scene (pcm path, words, dur)."""
    b, _ = paths(vd); ch = core.load_channel(vd); f = float(ch["voice"].get("tempo", 1.0))
    W = json.load(open(os.path.join(b, "tts", "words.json"))); out = []
    for i in range(len(W)):
        src = os.path.join(b, "tts", f"s{i}.wav"); dst = os.path.join(b, "audio", f"p{i}.wav")
        chain = ([ch["voice"]["fx"]] if ch["voice"].get("fx") else []) + ([f"atempo={f}"] if abs(f - 1) > 1e-3 else [])
        af = ["-af", ",".join(chain)] if chain else []
        sh("ffmpeg", "-y", "-v", "error", "-i", src, *af, "-ar", "44100", "-ac", "1", "-c:a", "pcm_s16le", dst)
        e = W[str(i)]
        out.append((dst, [(w, s / f, en / f) for w, s, en in e["words"]], e["dur"] / f))
    return out


def cover_svg(thumb, accent, op):
    """Portada (calidad v2): the thumb text, huge and centred, on a dark band; shown on the first frames."""
    txt = re.sub(r"^#\d+\s*", "", str(thumb or "")).strip().upper()
    if not txt or op <= 0:
        return ""
    words = txt.split(); lines, cur = [], ""
    for w in words:
        if cur and len(cur) + 1 + len(w) > 11:
            lines.append(cur); cur = w
        else:
            cur = (cur + " " + w).strip()
    lines.append(cur); lines = lines[:3]
    fs = min(160, int(960 / (0.7 * max(6, max(len(l) for l in lines)))))
    h = len(lines) * fs * 1.05 + 80; y0 = 1010 - h / 2
    esc = lambda x: x.replace("&", "&amp;").replace("<", "&lt;")
    t = "".join(f'<text x="540" y="{y0 + 50 + (k + 0.85) * fs * 1.05:.0f}" font-family="DejaVu Sans" font-weight="900" '
                f'font-size="{fs}" text-anchor="middle" fill="{accent if k == len(lines) - 1 else "#ffffff"}" stroke="#111" '
                f'stroke-width="16" stroke-linejoin="round" paint-order="stroke">{esc(l)}</text>' for k, l in enumerate(lines))
    return (f'<g opacity="{max(0, min(1, op)):.3f}"><rect x="0" y="{y0:.0f}" width="1080" height="{h:.0f}" fill="#000" '
            f'opacity="0.93"/>{t}</g>')


def cmd_render(vd):
    b, o = paths(vd); v = core.load_video(vd); ch = core.load_channel(vd)
    style = ch.get("style", {}); audio = prepare_audio(vd)
    n_sc = len(v.SCENES); gaps = [style.get("gap", 0.35)] * (n_sc - 1) + [style.get("end_hold", 1.0)]
    parts = []; cuts = []; t0 = 0.0
    _n = lambda x: re.sub(r"[^a-z0-9ñáéíóúü]", "", str(x or "").lower())
    _th = _n(re.sub(r"^#\d+\s*", "", str(getattr(v, "META", {}).get("thumb", ""))))
    use_cover = style.get("cover", True) and bool(_th) and _th not in (_n(v.SCENES[0].get("big")) + _n(v.SCENES[0].get("h")))
    for i, sc in enumerate(v.SCENES):
        pcm, words, D = audio[i]; e = core.envelope(pcm)
        T = D + gaps[i]; n = int(round(T * core.FPS)); fr = []
        cap = captions.chunks(v.LINES[i], words, getattr(v, "CAPTIONS", None), i) if style.get("captions", True) else []
        cuts.append(t0); t0 += n / core.FPS
        for k in range(n):
            t = k / core.FPS; a = e[min(k, len(e) - 1)] if t < D else 0.0
            svg = sc["fn"](t, a, words, D)
            if style.get("punch", True) and i > 0:  # transition: quick zoom-in punch + flash on every cut
                z = 1 + 0.07 * (1 - core.ease(t / 0.22))
                svg = (f'<g transform="translate(540 960) scale({z:.4f}) translate(-540 -960)">{svg}</g>'
                       + (f'<rect width="1080" height="1920" fill="#fff" opacity="{0.55 * (1 - t / 0.07):.3f}"/>' if t < 0.07 else ""))
            if i == 0 and use_cover and t < 0.5:  # portada: frame 0 = cover with the thumb text
                svg += cover_svg(getattr(v, "META", {}).get("thumb", ""), style.get("accent", "#ffd60a"),
                                 1.0 if t < 0.35 else 1 - (t - 0.35) / 0.15)
            if cap:
                svg += captions.svg(cap, t, style.get("captions_y", 1430), style.get("accent", "#ffd60a"))
            first = i == 0 and use_cover
            fr.append({"svg": svg, "ts": 1.0 if first else 0.6 + 0.4 * core.ease(t / 0.25),
                       "to": 1.0 if first else min(1, t / 0.12), "bz": 1 + 0.05 * t / T})
        html = os.path.abspath(os.path.join(b, f"s{i}.html"))
        open(html, "w").write(core.scene_html(sc["bg"], v.TAG, sc.get("big"), sc.get("h"), sc.get("sub"),
                                              style.get("chip", "#ffd60a"), style.get("accent", "#ffd60a"), style.get("depth", True)))
        fj = os.path.join(b, f"fr{i}.json"); json.dump(fr, open(fj, "w"))
        d = os.path.join(b, "frames", f"s{i}"); shutil.rmtree(d, ignore_errors=True); os.makedirs(d)
        sh("node", os.path.join(ENGINE, "frames.js"), html, fj, d)
        seg = os.path.join(b, "audio", f"a{i}.wav")
        sh("ffmpeg", "-y", "-v", "error", "-i", pcm, "-af", f"apad=whole_dur={T:.3f}", "-t", f"{n / core.FPS:.4f}", seg)
        parts.append((d, n, seg)); print(f"scene {i}: {n} frames", flush=True)
    with open(os.path.join(b, "imgs.txt"), "w") as fh:
        for d, n, _ in parts:
            for k in range(n):
                fh.write(f"file '{os.path.abspath(d)}/f{k:05d}.jpg'\nduration {1 / core.FPS:.6f}\n")
    with open(os.path.join(b, "auds.txt"), "w") as fh:
        for *_, a in parts:
            fh.write(f"file '{os.path.abspath(a)}'\n")
    full = os.path.join(b, "full.wav")
    sh("ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", os.path.join(b, "auds.txt"), "-c:a", "pcm_s16le", full)
    if style.get("music", True) or style.get("sfx", True):
        mixed = os.path.join(b, "mixed.wav")
        sound.mix(full, mixed, t0, cuts, style.get("mood", "energy"), style.get("music", True), style.get("sfx", True))
        full = mixed
    mp4 = os.path.join(o, "video.mp4")
    sh("ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", os.path.join(b, "imgs.txt"), "-i", full,
       "-vf", "fps=30,format=yuv420p", "-c:v", "libx264", "-crf", "18", "-preset", "medium",
       "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-c:a", "aac", "-b:a", "160k", "-ar", "44100", "-shortest", mp4)
    print("RENDERED", mp4, flush=True)


def cmd_check(vd):
    need_setup(); b, o = paths(vd); v = core.load_video(vd)
    code = ("import torchaudio as ta,sys\nfrom faster_whisper import WhisperModel\n"
            "m=WhisperModel('small',device='cpu',compute_type='int8')\nw,sr=ta.load(sys.argv[1])\n"
            "a=ta.functional.resample(w.mean(0),sr,16000).numpy()\nprint(''.join(s.text for s in m.transcribe(a,language='es',vad_filter=False,condition_on_previous_text=False)[0]).strip())")
    heard = subprocess.run([VPY, "-c", code, os.path.join(b, "full.wav")], env=ENV, capture_output=True, text=True, check=True).stdout.strip().splitlines()[-1]
    sys.path.insert(0, ENGINE)
    norm = lambda s: re.sub(r"[^a-záéíóúüñ0-9 ]", " ", s.lower()).split()
    script = " ".join(v.LINES)
    sim = difflib.SequenceMatcher(None, norm(script), norm(heard)).ratio()
    rep = {"script": script, "heard": heard, "similarity_raw": round(sim, 3),
           "note": "Numbers are heard as digits, so raw similarity below 1.0 is normal; read both texts."}
    json.dump(rep, open(os.path.join(o, "check.json"), "w"), ensure_ascii=False, indent=1)
    print(json.dumps(rep, ensure_ascii=False, indent=1))


def cmd_kit(vd):
    _, o = paths(vd); v = core.load_video(vd); m = v.META; ch = core.load_channel(vd)
    tags = ", ".join(m.get("tags", []))
    hora = {"deportes": "18:00 si es el A / 21:00 si es el B", "gta6": "18:30 si es el A / 21:30 si es el B",
            "curiosidades": "19:00 si es el A / 22:00 si es el B", "historias": "20:00 si es el A / 22:30 si es el B"}
    slug = os.path.basename(os.path.dirname(os.path.dirname(os.path.abspath(vd))))
    extra = ""
    if m.get("pinned"): extra += f"\n## Comentario fijado\n{m['pinned']}\n"
    if m.get("related"): extra += f"\n## Vídeo relacionado (enlazar desde el Short)\n{m['related']}\n"
    if slug in hora: extra += f"\n## Hora recomendada de subida\n{hora[slug]} (Madrid)\n"
    md = f"""# Paquete de subida

**Canal:** {ch['name']}
**Archivo:** `out/video.mp4` (vertical 1080x1920, Short)

## Título
{m['title']}

## Texto de portada
{m.get('thumb', '')}

## Descripción
{m['description']}

## Etiquetas
{tags}
{extra}
## Ajustes en YouTube Studio
- Público: **{'Contenido para niños (made for kids): SÍ' if m.get('made_for_kids') else 'No es contenido para niños'}**
- Contenido alterado o sintético: **Sí** (voz generada por IA)
- Licencia: estándar de YouTube

## Checklist antes de publicar
- [ ] Escuchado entero: voz completa, sin cortes ni palabras raras
- [ ] Datos verificados (ver `facts` en video.py)
- [ ] Título y portada revisados con /yt-package
"""
    open(os.path.join(o, "upload.md"), "w").write(md); print("KIT", os.path.join(o, "upload.md"))


def cmd_preview(vd):
    """Render one still per scene at 60% of a fake 4 s line, mouth half open. No voice needed."""
    b, o = paths(vd); v = core.load_video(vd); ch = core.load_channel(vd); style = ch.get("style", {})
    fs = []
    for i, sc in enumerate(v.SCENES):
        fake = [(w, j * 0.3, j * 0.3 + 0.25) for j, w in enumerate(v.LINES[i].split())]
        D = max(1.0, len(fake) * 0.3); svg = sc["fn"](D * 0.6, 0.5, fake, D)
        page = core.scene_html(sc["bg"], v.TAG, sc.get("big"), sc.get("h"), sc.get("sub"),
                               style.get("chip", "#ffd60a"), style.get("accent", "#ffd60a")).replace(
            '<svg id="fg" data-d="1" class="s" width="1080" height="1920" viewBox="0 0 1080 1920" xmlns="http://www.w3.org/2000/svg"></svg>',
            f'<svg id="fg" data-d="1" class="s" width="1080" height="1920" viewBox="0 0 1080 1920" xmlns="http://www.w3.org/2000/svg">{svg}</svg>')
        p = os.path.abspath(os.path.join(b, f"preview{i}.html")); open(p, "w").write(page); fs.append(p)
    sh("node", os.path.join(ENGINE, "shot.js"), *fs)
    from PIL import Image
    n = len(fs); cols = min(n, 3); rows = (n + cols - 1) // cols
    sheet = Image.new("RGB", (cols * 360, rows * 640))
    for k, p in enumerate(fs):
        sheet.paste(Image.open(p.replace(".html", ".png")).resize((360, 640)), ((k % cols) * 360, (k // cols) * 640))
    out = os.path.join(o, "preview.png"); sheet.save(out); print("PREVIEW", out)


if __name__ == "__main__":
    if len(sys.argv) < 3:
        raise SystemExit(__doc__)
    c, vd, rest = sys.argv[1], sys.argv[2], sys.argv[3:]
    if c == "tts": cmd_tts(vd, [int(x) for x in rest])
    elif c == "render": cmd_render(vd)
    elif c == "check": cmd_check(vd)
    elif c == "kit": cmd_kit(vd)
    elif c == "preview": cmd_preview(vd)
    elif c == "all":
        cmd_tts(vd); cmd_render(vd); cmd_check(vd); cmd_kit(vd)
    else:
        raise SystemExit(__doc__)
