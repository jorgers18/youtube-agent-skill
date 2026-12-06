"""¡APRENDEMOS! #8 — Grande y pequeño (concepto de tamaño). For children 2-5.

Same pattern as 0008-juguetes: question -> answer, big word on screen, gentle moves.
Simple and true: two animals of the same kind side by side, one big and one small; on the answer word the right one
hops with a happy face and sparkles. The word GRANDE is drawn big and the word pequeño small, so the text itself shows
the idea. The big one swaps sides between scenes so the child has to look. Park drawn here with a mid-tone sky and a
deep green lawn so the white bunny and the cream bellies keep their contrast. No onomatopoeias.
"""
import math
from art import animal
from core import ease, wt, confetti_fall

TAG = "¡APRENDEMOS!"

LINES = [
    "¡Hola, peques! ¿Jugamos a grande y pequeño?",
    "¿Qué oso es grande? ¡Este oso es grande!",
    "¿Y qué gato es pequeño? ¡Este gato es pequeño!",
    "¿Qué conejo es grande? ¡Este conejo es grande!",
    "Repasamos: el perro grande y el perro pequeño.",
    "Brazos arriba, ¡grande! Hacemos una bolita, ¡pequeño!",
    "¡Muy bien, peques! ¡Hasta la próxima!",
]

GROUND = 1660                       # feet line
BIG, SMALL = 1.0, 0.48
WCOL = {"grande": ("#ffd93d", "#8a3b00"), "peque": ("#ffffff", "#1d4fa8"), "hola": ("#ffffff", "#b8336a")}


# ------------------------------------------------------------------ background
def bg_park(sky="#3f9fd8", hill="#2e9e4f", lawn="#238a3f"):
    """Mid-tone sky (not pale, so white/cream animals stand out), deep green lawn, a few soft clouds and flowers."""
    o = [f'<rect width="1080" height="1920" fill="{sky}"/>',
         '<circle cx="900" cy="250" r="95" fill="#ffd93d" stroke="#f4a259" stroke-width="10"/>']
    for cx, cy in ((180, 300), (520, 190)):
        o.append(f'<g fill="#ffffff" opacity=".9"><circle cx="{cx}" cy="{cy}" r="55"/><circle cx="{cx + 55}" cy="{cy - 22}" r="65"/>'
                 f'<circle cx="{cx + 120}" cy="{cy}" r="50"/><rect x="{cx}" y="{cy}" width="120" height="50"/></g>')
    o.append(f'<path d="M0 1240 Q300 1120 620 1220 T1080 1180 V1920 H0Z" fill="{hill}"/>'
             f'<path d="M0 1400 Q420 1300 1080 1400 V1920 H0Z" fill="{lawn}"/>')
    for i, (fx, fy) in enumerate(((90, 1820), (300, 1880), (780, 1860), (990, 1800), (560, 1900), (160, 1460), (930, 1480))):
        c = ("#ff8fab", "#ffd93d", "#ffffff", "#c77dff")[i % 4]
        o.append(f'<g><circle cx="{fx - 10}" cy="{fy}" r="10" fill="{c}"/><circle cx="{fx + 10}" cy="{fy}" r="10" fill="{c}"/>'
                 f'<circle cx="{fx}" cy="{fy - 10}" r="10" fill="{c}"/><circle cx="{fx}" cy="{fy + 10}" r="10" fill="{c}"/>'
                 f'<circle cx="{fx}" cy="{fy}" r="7" fill="#f4a259"/></g>')
    return "".join(o)


# ------------------------------------------------------------------ helpers
def word(txt, key, k, y=640, x=540, fs=None):
    if k <= 0:
        return ""
    fill, dark = WCOL[key]
    s = 0.4 + 0.6 * ease(min(1, k))
    fs = fs or min(170, int(900 / (0.72 * len(txt))))
    base = f'font-family="DejaVu Sans" font-weight="bold" font-size="{fs}" text-anchor="middle" fill="{fill}"'
    return (f'<g transform="translate({x},{y}) scale({s:.2f}) rotate(-4)">'
            f'<text {base} stroke="{dark}" stroke-width="{fs * 0.2:.0f}" stroke-linejoin="round" paint-order="stroke">{txt}</text>'
            f'<text {base} stroke="#fff" stroke-width="{fs * 0.07:.0f}" stroke-linejoin="round" paint-order="stroke">{txt}</text>'
            f'<text {base}>{txt}</text></g>')


def qmark(t, x, y, k=1.0):
    if k <= 0:
        return ""
    yy = y + 14 * math.sin(t * 3)
    return (f'<g transform="translate({x},{yy:.0f}) rotate({8 * math.sin(t * 2):.1f})" opacity="{min(1, k):.2f}">'
            f'<circle r="78" fill="#fff" stroke="#c77dff" stroke-width="10"/>'
            f'<text y="42" font-family="DejaVu Sans" font-weight="bold" font-size="120" text-anchor="middle" '
            f'fill="#c77dff">?</text></g>')


def sparkles(cx, cy, w, t, k=1.0):
    if k <= 0:
        return ""
    o = []
    for j, (dx, dy) in enumerate(((-w, -40), (w, -70), (-w * 0.4, -150), (w * 0.6, 40))):
        r = 13 * (0.8 + 0.35 * math.sin(t * 6 + j * 2))
        sx, sy = cx + dx, cy + dy
        o.append(f'<path d="M{sx:.0f} {sy - 2 * r:.0f} L{sx + r * .45:.0f} {sy - r * .45:.0f} L{sx + 2 * r:.0f} {sy:.0f} '
                 f'L{sx + r * .45:.0f} {sy + r * .45:.0f} L{sx:.0f} {sy + 2 * r:.0f} L{sx - r * .45:.0f} {sy + r * .45:.0f} '
                 f'L{sx - 2 * r:.0f} {sy:.0f} L{sx - r * .45:.0f} {sy - r * .45:.0f}Z" fill="#fff" stroke="#ffd93d" '
                 f'stroke-width="3" opacity="{min(1, k):.2f}"/>')
    return "".join(o)


def stand(x, s, kind, t, hop=0.0, **kw):
    """Animal standing with its feet on the ground line whatever its size."""
    y = GROUND - 330 * s - hop
    return animal(x, y, s, kind=kind, **kw), y


def label(s):
    return ("¡GRANDE!", "grande", 170) if s == BIG else ("¡pequeño!", "peque", 90)


# ------------------------------------------------------------------ scenes
def s0(t, a, W, D):  # hello: big bear and small bear wave
    w = 22 * math.sin(t * 6)
    out, _ = stand(380, BIG, "oso", t, 6 * abs(math.sin(t * 3)), face="smile", mouth=a if a > 0.05 else None,
                   hands=((-150, 200), (170 + w, -80)))
    o2, _ = stand(800, SMALL, "oso", t, 8 * abs(math.sin(t * 3 + 1)), face="joy",
                  hands=((-150, 200), (170 - w, -80)))
    return out + o2


def pair(kind, target, big_left=True):
    """Big and small animal of the same kind; on the answer word the target one hops and its word appears."""
    def fn(t, a, W, D):
        ts = wt(W, "este", D * 0.5); said = t >= ts
        xs = (300, 800) if big_left else (780, 300)
        out = ""
        for x, s in zip(xs, (BIG, SMALL)):
            hot = said and s == target
            hop = (abs(math.sin((t - ts) * 5)) * 45 * s if t < ts + 1.4 else 6 * s * abs(math.sin(t * 3))) if hot \
                else 5 * s * abs(math.sin(t * 3 + x))
            hands = ((-175, -60), (175, -60)) if hot else ((-150, 200), (150, 200))
            mouth = a if (a > 0.05 and s == BIG and not said) else None
            svg, y = stand(x, s, kind, t, hop, face="joy" if hot else "smile", mouth=mouth, hands=hands)
            out += svg
            if hot:
                txt, key, fs = label(s)
                out += sparkles(x, y - 60 * s, 190 * s + 40, t, (t - ts) / 0.3)
                out += word(txt, key, (t - ts) / 0.35, y=800, fs=fs)
        if not said:
            out += qmark(t, 540, 800)
        return out
    return fn


def s4(t, a, W, D):  # recap: big dog lights up on "grande", small dog on "pequeño"
    tg, tp = wt(W, "grande", D * 0.35), wt(W, "peque", D * 0.75)
    out = ""
    for x, s, hot in ((320, BIG, tg), (810, SMALL, tp)):
        on = t >= hot
        hop = abs(math.sin((t - hot) * 5)) * 40 * s if hot <= t < hot + 1.2 else 5 * s * abs(math.sin(t * 3 + x))
        svg, y = stand(x, s, "perro", t, hop, face="joy" if on else "smile",
                       hands=((-175, -60), (175, -60)) if on else ((-150, 200), (150, 200)))
        out += svg
        txt, key, fs = label(s)
        out += word(txt, key, (t - hot) / 0.3 if on else 0, y=800 if s == BIG else 1080, x=540 if s == BIG else 810,
                    fs=150 if s == BIG else 80)
    return out


def s5(t, a, W, D):  # stretch big, curl small: the frog grows with arms up, then shrinks
    tg, tb = wt(W, "grande", D * 0.3), wt(W, "bolita", D * 0.65)
    if t < tg:
        s, hands, face, txt = 0.75, ((-150, 200), (150, 200)), "smile", None
    elif t < tb:
        k = ease((t - tg) / 0.6)
        s, hands, face, txt = 0.75 + 0.3 * k, ((-210, -170), (210, -170)), "joy", ("¡GRANDE!", "grande", 170, (t - tg) / 0.35)
    else:
        k = ease((t - tb) / 0.6)
        s, hands, face, txt = 1.05 - 0.6 * k, ((-90, 120), (90, 120)), "joy", ("¡pequeño!", "peque", 90, (t - tb) / 0.35)
    out, y = stand(540, s, "rana", t, 4 * abs(math.sin(t * 3)), face=face,
                   mouth=a if (a > 0.05 and txt is None) else None, hands=hands)
    if txt:
        out += word(txt[0], txt[1], txt[3], y=800, fs=txt[2])
        out += sparkles(540, y - 80 * s, 220 * s + 40, t, txt[3])
    return out


def s6(t, a, W, D):  # goodbye: big and small friends wave, soft confetti
    out = confetti_fall(t, 3, 50)
    for i, (x, s, kind) in enumerate(((190, BIG * 0.62, "oso"), (450, SMALL * 0.7, "gato"),
                                       (690, BIG * 0.62, "conejo"), (930, SMALL * 0.7, "perro"))):
        svg, _ = stand(x, s, kind, t, 5 * abs(math.sin(t * 3 + i)), face="joy",
                       hands=((-150, 200), (165 + 15 * math.sin(t * 3 + i), -70)))
        out += svg
    return out


SCENES = [
    dict(bg=bg_park(), fn=s0, h="¡Hola, peques!"),
    dict(bg=bg_park("#7b6fd6", "#2e9e4f", "#238a3f"), fn=pair("oso", BIG, big_left=True), h="¿Qué oso es grande?"),
    dict(bg=bg_park("#2a9d8f", "#3fae5a", "#2e8f45"), fn=pair("gato", SMALL, big_left=False), h="¿Qué gato es pequeño?"),
    dict(bg=bg_park("#3a8fb7", "#2e9e4f", "#238a3f"), fn=pair("conejo", BIG, big_left=False), h="¿Qué conejo es grande?"),
    dict(bg=bg_park("#e07a5f", "#2e9e4f", "#238a3f"), fn=s4, h="¡Repasamos!"),
    dict(bg=bg_park("#7b6fd6", "#2e9e4f", "#238a3f"), fn=s5, h="¡Grande y pequeño!"),
    dict(bg=bg_park(), fn=s6, h="¡Muy bien, peques!"),
]

META = dict(
    title="Grande y pequeño para niños con animalitos",
    thumb="¿GRANDE O PEQUEÑO?",
    description="¿Qué oso es grande? ¿Qué gato es pequeño? ¿Y qué conejo es grande? "
                "Aprendemos grande y pequeño con animalitos: miramos, comparamos y respondemos. "
                "Al final estiramos los brazos para ser grandes y nos hacemos bolita para ser pequeños. "
                "Vídeo para niños pequeños de 2 a 5 años, con preguntas y respuestas. "
                "#niños #grandeypequeño #aprenderjugando",
    tags=["grande y pequeño niños", "conceptos de tamaño", "opuestos para niños", "grande pequeño infantil",
          "vídeos para niños", "infantil", "aprender jugando", "animales para niños"],
    made_for_kids=True,
)

facts = [
    ("Grande/pequeño es un concepto básico de tamaño adecuado para niños de 2 a 5 años",
     "Currículo de educación infantil (nociones básicas de medida y comparación)", "concepto, sin dato numérico"),
]
