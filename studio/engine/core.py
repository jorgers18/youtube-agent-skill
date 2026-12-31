"""Animation core shared by every channel.

A video lives in a folder with a `video.py` that defines:
    TAG     chip text shown on every scene, e.g. "CURIOSIDAD #1"
    LINES   list of narration lines, one per scene (Spanish, numbers spelled out)
    SCENES  list of dicts, one per line:
              bg   static background SVG string (from art.py)
              fn   fn(t, a, words, dur) -> foreground SVG for time t (seconds into the scene)
                   a     = 0..1 voice loudness at t (use it for mouths)
                   words = [(word, start, end), ...] Whisper timings for this line
                   dur   = spoken length of the line in seconds
              big, h, sub   optional overlay texts (big number / headline / white label)
    META    dict: title, thumb, description, tags (list), made_for_kids (bool)
"""
import math, os, random, struct, wave, json, importlib.util

FPS = 30

CSS = """body{margin:0;width:1080px;height:1920px;overflow:hidden;font-family:'DejaVu Sans',sans-serif}
.s{position:absolute;inset:0}.t{position:absolute;left:60px;right:60px;top:200px;text-align:center}
.chip{display:inline-block;background:var(--chip,#ffd60a);color:#111;font-weight:800;font-size:44px;padding:14px 40px;border-radius:50px;letter-spacing:1px}
.big{font-weight:900;font-size:210px;color:var(--accent,#ffd60a);line-height:1;margin-top:30px;-webkit-text-stroke:6px #111;paint-order:stroke fill;text-shadow:0 10px 0 rgba(0,0,0,.35)}
.h{font-weight:900;font-size:84px;color:#fff;line-height:1.12;margin-top:28px;-webkit-text-stroke:10px #111;paint-order:stroke fill}
.sub{display:inline-block;font-weight:800;font-size:52px;color:#111;background:#fff;padding:10px 26px;border-radius:16px;margin-top:28px;line-height:1.2}
#bgs{transform-origin:50% 50%} #txt{transform-origin:50% 0}
#bgs[data-d]{filter:saturate(1.12) contrast(1.05) blur(1.2px) brightness(.93)}
#fg[data-d]{filter:drop-shadow(0 14px 10px rgba(0,0,0,.38)) saturate(1.1)}
.vig{position:absolute;inset:0;pointer-events:none;background:radial-gradient(ellipse 75% 62% at 50% 46%,rgba(0,0,0,0) 55%,rgba(0,0,0,.42) 100%)}
.glow{position:absolute;inset:0;pointer-events:none;background:linear-gradient(180deg,rgba(255,255,255,.10) 0%,rgba(255,255,255,0) 22%,rgba(0,0,0,0) 70%,rgba(0,0,0,.25) 100%)}"""


def ease(x):
    """Ease-out cubic, clamped to 0..1."""
    x = max(0.0, min(1.0, x))
    return 1 - (1 - x) ** 3


def wt(words, key, default):
    """Start time of the first spoken word containing `key` (case-insensitive), else `default`."""
    for w, s, e in words:
        if key.lower() in w.lower():
            return s
    return default


def bounce(t, speed=4.0, height=1.0):
    return abs(math.sin(t * speed)) * height


def confetti_fall(t, seed=5, n=120):
    random.seed(seed)
    cols = ["#ffd166", "#ef476f", "#06d6a0", "#118ab2", "#fff"]
    o = []
    for _ in range(n):
        x = random.randint(0, 1080); y0 = random.randint(-1920, 0)
        v = random.uniform(250, 520); r = random.randint(0, 180); sp = random.uniform(-200, 200)
        y = (y0 + v * t) % 2100 - 100
        o.append(f'<rect x="{x + 30 * math.sin(t * 3 + r):.0f}" y="{y:.0f}" width="18" height="30" '
                 f'fill="{random.choice(cols)}" transform="rotate({r + sp * t:.0f} {x} {y:.0f})"/>')
    return "".join(o)


def envelope(path):
    """Per-frame loudness 0..1 of a 16-bit mono WAV."""
    w = wave.open(path); n = w.getnframes(); sr = w.getframerate(); ch = w.getnchannels()
    s = struct.unpack("<%dh" % (n * ch), w.readframes(n))[::ch]
    hop = sr // FPS
    e = [(sum((v / 32768) ** 2 for v in s[i:i + hop]) / max(1, len(s[i:i + hop]))) ** 0.5 for i in range(0, len(s), hop)]
    m = max(e) or 1
    return [min(1.0, (x / m) * 1.4) for x in e]


def scene_html(bg, tag, big, h, sub, chip="#ffd60a", accent="#ffd60a", depth=True):
    t = (f'<div class="chip">{tag}</div>' + (f'<div class="big" style="font-size:{min(210, int(1500 / max(1, len(str(big)))))}px">{big}</div>' if big else '')
         + (f'<div class="h">{h}</div>' if h else '') + (f'<div class="sub">{sub}</div>' if sub else ''))
    d = 'data-d="1" ' if depth else ''
    ov = ('<svg class="s" width="1080" height="1920" style="mix-blend-mode:overlay;opacity:.16;pointer-events:none">'
          '<filter id="gr"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" stitchTiles="stitch"/>'
          '<feColorMatrix values="0 0 0 0 .5  0 0 0 0 .5  0 0 0 0 .5  0 0 0 1.2 0"/></filter>'
          '<rect width="1080" height="1920" filter="url(#gr)"/></svg>'
          '<div class="glow"></div><div class="vig"></div>') if depth else ''
    svg = 'class="s" width="1080" height="1920" viewBox="0 0 1080 1920" xmlns="http://www.w3.org/2000/svg"'
    return (f'<html><head><meta charset="utf-8"><style>:root{{--chip:{chip};--accent:{accent}}}{CSS}</style></head><body>'
            f'<svg id="bgs" {d}{svg}>{bg}</svg><svg id="fg" {d}{svg}></svg>{ov}<div class="t" id="txt">{t}</div></body></html>')


def load_video(video_dir):
    spec = importlib.util.spec_from_file_location("video", os.path.join(video_dir, "video.py"))
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    assert len(mod.LINES) == len(mod.SCENES), "LINES and SCENES must have the same length"
    return mod


def load_channel(video_dir):
    d = os.path.abspath(video_dir)
    while d != "/":
        p = os.path.join(d, "channel.json")
        if os.path.exists(p):
            return json.load(open(p))
        d = os.path.dirname(d)
    raise SystemExit("channel.json not found above " + video_dir)
