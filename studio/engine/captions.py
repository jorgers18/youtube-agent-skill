"""Calidad v2 (31/12/2026): word-by-word captions (the current word lights up), 2-4 words on screen at a time.

Captions only appear when the video defines CAPTIONS = [...] (one entry per LINE) with the WRITTEN text: real names
and digits ("GTA 6", "Rockstar", "156.000"), because LINES are phonetic ("Ge te a seis", "Rocstar") for the voice.
Timing: each caption word gets a slice of the spoken span (Whisper first-word start -> last-word end) proportional
to its spoken weight (letters; digits count as 4).
"""
import re

FONT = "font-family=\"DejaVu Sans\" font-weight=\"900\" text-anchor=\"middle\""


def _weight(w):
    return sum(4 if c.isdigit() else 1 for c in w if c.isalnum()) or 1


def chunks(line, words, captions, i):
    """-> [(start, end, [(word, ws, we), ...]), ...] for one scene, or [] when the video has no CAPTIONS."""
    if not captions or i >= len(captions) or not captions[i] or not words:
        return []
    toks = captions[i].split()
    s0, s1 = words[0][1], words[-1][2]
    tot = sum(_weight(t) for t in toks); acc = 0.0; timed = []
    for t in toks:
        a = s0 + (s1 - s0) * acc / tot; acc += _weight(t); timed.append((t, a, s0 + (s1 - s0) * acc / tot))
    out, cur = [], []
    for k, w in enumerate(timed):
        cur.append(w)
        brk = re.search(r"[.,:;!?…»]$", w[0]) or len(cur) == 3 or (len(cur) >= 2 and len("".join(x[0] for x in cur)) > 16) or (k + 2 == len(timed) and len(cur) >= 2)
        if brk or k == len(timed) - 1:
            out.append(cur); cur = []
    res = []
    for k, c in enumerate(out):
        end = out[k + 1][0][1] if k + 1 < len(out) else c[-1][2] + 0.4
        res.append((c[0][1], end, c))
    return res


def _esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def svg(cap, t, y=1430, accent="#ffd60a"):
    for st, en, ws in cap:
        if st - 0.05 <= t < en:
            k = min(1.0, (t - st + 0.05) / 0.12); sc = 0.85 + 0.15 * k
            text = " ".join(w for w, *_ in ws)
            fs = 74 if len(text) <= 18 else 62 if len(text) <= 24 else 52
            spans = "".join(
                f'<tspan fill="{accent if a <= t < b else "#ffffff"}">{_esc(w)}</tspan>' + ("" if j == len(ws) - 1 else " ")
                for j, (w, a, b) in enumerate(ws))
            wpx = int(len(text) * fs * 0.62) + 70
            return (f'<g transform="translate(540 {y}) scale({sc:.3f})">'
                    f'<rect x="{-wpx // 2}" y="{-fs - 14}" width="{wpx}" height="{fs + 46}" rx="22" fill="#000" opacity="0.55"/>'
                    f'<text x="0" y="0" {FONT} font-size="{fs}" stroke="#111" stroke-width="14" stroke-linejoin="round" '
                    f'paint-order="stroke" fill="#fff">{spans}</text></g>')
    return ""
