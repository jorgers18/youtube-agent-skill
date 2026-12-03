"""¡APRENDEMOS! #4 — Las formas: círculo, cuadrado y triángulo. For children 2-5.

Same pattern as 0004-colores: question -> answer, big word on screen, gentle moves.
Each animal points at a big friendly shape (drawn here in SVG); when the shape is named it bounces and the word pops in.
"""
import math
from art import animal, bg_meadow, bg_room
from core import ease, wt, confetti_fall

TAG = "¡APRENDEMOS!"

LINES = [
    "¡Hola, peques! ¿Jugamos con las formas?",
    "Mira esta forma. ¿Qué forma es? ¡Un círculo!",
    "¿Y esta forma? ¿Qué forma es? ¡Un cuadrado!",
    "¿Y esta otra? ¿Qué forma es? ¡Un triángulo!",
    "¡Qué bonitas! ¿Las repasamos todas juntas?",
    "Círculo, cuadrado y triángulo. ¡Muy bien!",
    "¿Dónde está el círculo? ¡Aquí está!",
    "¡Muy bien, peques! ¡Hasta la próxima!",
]

# shape -> (fill, darker shade for outline/word)
COL = {"círculo": ("#3a86ff", "#1d4fa8"), "cuadrado": ("#ef476f", "#a3213f"), "triángulo": ("#ffc300", "#b07d00")}
KEY = {"círculo": "círcul", "cuadrado": "cuadrad", "triángulo": "triángul"}  # wt() substrings (survive ¡…! punctuation)


def shape(x, y, kind, r=200, rot=0.0, joy=False):
    """Big pastel shape centred at (x, y) with a tiny friendly face. r = half size."""
    fill, dark = COL[kind]
    sw = max(6, r * 0.07)
    if kind == "círculo":
        body = f'<circle cx="0" cy="0" r="{r:.0f}" fill="{fill}" stroke="{dark}" stroke-width="{sw:.0f}"/>'
        shine = f'<ellipse cx="{-r * .45:.0f}" cy="{-r * .5:.0f}" rx="{r * .14:.0f}" ry="{r * .24:.0f}" fill="#fff" opacity=".5" transform="rotate(-30 {-r * .45:.0f} {-r * .5:.0f})"/>'
        fy = 0
    elif kind == "cuadrado":
        rr = r * 0.9
        body = (f'<rect x="{-rr:.0f}" y="{-rr:.0f}" width="{2 * rr:.0f}" height="{2 * rr:.0f}" rx="{r * .12:.0f}" '
                f'fill="{fill}" stroke="{dark}" stroke-width="{sw:.0f}" stroke-linejoin="round"/>')
        shine = f'<rect x="{-rr * .8:.0f}" y="{-rr * .8:.0f}" width="{rr * .22:.0f}" height="{rr * .5:.0f}" rx="{rr * .1:.0f}" fill="#fff" opacity=".45"/>'
        fy = 0
    else:  # equilateral-ish triangle, centroid at origin
        h = r * 1.9
        top, bot, half = -h * 2 / 3, h / 3, h / math.sqrt(3)
        body = (f'<path d="M0 {top:.0f} L{half:.0f} {bot:.0f} L{-half:.0f} {bot:.0f}Z" fill="{fill}" stroke="{dark}" '
                f'stroke-width="{sw:.0f}" stroke-linejoin="round"/>')
        shine = f'<ellipse cx="{-r * .2:.0f}" cy="{-r * .55:.0f}" rx="{r * .07:.0f}" ry="{r * .2:.0f}" fill="#fff" opacity=".5" transform="rotate(30 {-r * .2:.0f} {-r * .55:.0f})"/>'
        fy = r * 0.15
    e = r * 0.28
    if joy:
        eyes = (f'<path d="M{-e - r * .09:.0f} {fy - r * .08:.0f} q{r * .09:.0f} {-r * .12:.0f} {r * .18:.0f} 0 '
                f'M{e - r * .09:.0f} {fy - r * .08:.0f} q{r * .09:.0f} {-r * .12:.0f} {r * .18:.0f} 0" stroke="#222" '
                f'stroke-width="{r * .045:.1f}" fill="none" stroke-linecap="round"/>')
    else:
        eyes = (f'<ellipse cx="{-e:.0f}" cy="{fy - r * .1:.0f}" rx="{r * .07:.0f}" ry="{r * .09:.0f}" fill="#222"/>'
                f'<ellipse cx="{e:.0f}" cy="{fy - r * .1:.0f}" rx="{r * .07:.0f}" ry="{r * .09:.0f}" fill="#222"/>'
                f'<circle cx="{-e + r * .03:.0f}" cy="{fy - r * .14:.0f}" r="{r * .025:.1f}" fill="#fff"/>'
                f'<circle cx="{e + r * .03:.0f}" cy="{fy - r * .14:.0f}" r="{r * .025:.1f}" fill="#fff"/>')
    mouth = (f'<path d="M{-r * .14:.0f} {fy + r * .1:.0f} Q0 {fy + r * .26:.0f} {r * .14:.0f} {fy + r * .1:.0f}" stroke="#222" '
             f'stroke-width="{r * .045:.1f}" fill="none" stroke-linecap="round"/>'
             f'<circle cx="{-e - r * .08:.0f}" cy="{fy + r * .08:.0f}" r="{r * .07:.0f}" fill="#ff8fab" opacity=".6"/>'
             f'<circle cx="{e + r * .08:.0f}" cy="{fy + r * .08:.0f}" r="{r * .07:.0f}" fill="#ff8fab" opacity=".6"/>')
    return f'<g transform="translate({x:.0f},{y:.0f}) rotate({rot:.1f})">{body}{shine}{eyes}{mouth}</g>'


def word(txt, kind, k, y=520, x=540, fs=None):
    """Big shape word that pops in (k 0..1)."""
    if k <= 0:
        return ""
    fill, dark = COL[kind]
    s = 0.4 + 0.6 * ease(min(1, k))
    fs = fs or min(160, int(860 / (0.72 * len(txt))))  # long words (TRIÁNGULO) shrink to fit the width
    base = f'font-family="DejaVu Sans" font-weight="bold" font-size="{fs}" text-anchor="middle" fill="{fill}"'
    sw1, sw2 = fs * 0.2, fs * 0.08
    return (f'<g transform="translate({x},{y}) scale({s:.2f}) rotate(-4)">'
            f'<text {base} stroke="{dark}" stroke-width="{sw1:.0f}" stroke-linejoin="round" paint-order="stroke">{txt}</text>'
            f'<text {base} stroke="#fff" stroke-width="{sw2:.0f}" stroke-linejoin="round" paint-order="stroke">{txt}</text>'
            f'<text {base}>{txt}</text></g>')


def pointer(t, ax, ay, s, kind, said_t, talk=None, flip=False):
    """Animal pointing up-right (or up-left if flip) at a shape; hops happily after said_t."""
    said = t >= said_t
    hop = abs(math.sin((t - said_t) * 6)) * 60 * s if said and t < said_t + 1.6 else 6 * abs(math.sin(t * 3))
    wig = 10 * math.sin(t * 4)
    return animal(ax, ay - hop, s, kind=kind, face="joy" if said else "smile", mouth=talk,
                  hands=((-150, 200), (185 + wig, -70)), flip=flip)


def bounce_of(t, ts):
    """Shape bounce (px) and gentle wiggle (deg) after it is named."""
    if t < ts:
        return 0.0, 0.0
    d = t - ts
    damp = max(0.0, 1 - d / 2.0)
    return abs(math.sin(d * 7)) * 70 * damp, 8 * math.sin(d * 9) * damp


def ask_answer(animal_kind, kind, label):
    """One animal points at one big shape: question while it floats, word pops on the answer."""
    def fn(t, a, W, D):
        ts = wt(W, KEY[kind], D * 0.75)
        said = t >= ts
        talk = a if (said and a > 0.05) else None
        b, rot = bounce_of(t, ts)
        sc = 1 + (0.08 * math.sin((t - ts) * 10) * max(0, 1 - (t - ts)) if said else 0)
        return (shape(630, 960 - b + 12 * math.sin(t * 2), kind, r=210 * sc, rot=rot + 3 * math.sin(t * 1.5), joy=said)
                + pointer(t, 300, 1440, 0.95, animal_kind, ts, talk=talk)
                + word(label, kind, (t - ts) / 0.35 if said else 0, y=560))
    return fn


TRIO = ((200, "oso", "círculo"), (540, "gato", "cuadrado"), (880, "conejo", "triángulo"))  # x = column centre


def trio(t, W, D, hot=None, words_at=None, joy_all=False):
    """Three shapes in a row with their animal friends below. hot: {kind: said_t}; words_at: {kind: said_t}."""
    out = ""
    for i, (x, ak, kind) in enumerate(TRIO):
        ts = (hot or {}).get(kind, 99)
        b, rot = bounce_of(t, ts)
        out += shape(x, 860 - b + 10 * math.sin(t * 2 + i * 1.7), kind, r=118, rot=rot, joy=joy_all or t >= ts)
        hop = abs(math.sin((t - ts) * 6)) * 40 if ts <= t < ts + 1.2 else 5 * abs(math.sin(t * 3 + i))
        wave = 15 * math.sin(t * 3 + i)
        out += animal(x, 1420 - hop, 0.55, kind=ak, face="joy" if (joy_all or t >= ts) else "smile",
                      hands=((-150, 200), (165 + wave, -70)))
        tw = (words_at or {}).get(kind)
        if tw is not None and t >= tw:
            out += word(kind.upper(), kind, (t - tw) / 0.3, y=1095, x=x, fs=44)
    return out


def s0(t, a, W, D):  # hello: the bear waves, three shapes float around
    w = 22 * math.sin(t * 8)
    out = ""
    for i, (x, y, kind) in enumerate(((220, 760, "círculo"), (540, 620, "cuadrado"), (860, 760, "triángulo"))):
        out += shape(x, y + 18 * math.sin(t * 2 + i * 1.7), kind, r=120, rot=6 * math.sin(t * 1.8 + i))
    return out + animal(540, 1420, 1.0, kind="oso", face="smile", mouth=a if a > 0.05 else None,
                        hands=((-150, 200), (165 + w, -60)))


def s4(t, a, W, D):  # the three friends with their shapes
    return trio(t, W, D)


def s5(t, a, W, D):  # recap: each shape bounces and its word appears when said
    tk = {k: wt(W, KEY[k], D * (0.1 + 0.22 * i)) for i, (_, _, k) in enumerate(TRIO)}
    return trio(t, W, D, hot=tk, words_at=tk)


def s6(t, a, W, D):  # where is the circle? it bounces on "aquí"
    ta = wt(W, "aquí", D * 0.75)
    out = trio(t, W, D, hot={"círculo": ta})
    if t >= ta:
        out += word("¡CÍRCULO!", "círculo", (t - ta) / 0.35, y=560)
    return out


def s7(t, a, W, D):  # goodbye with soft confetti
    return confetti_fall(t, 3, 50) + trio(t, W, D, joy_all=True)


SCENES = [
    dict(bg=bg_meadow(1), fn=s0, h="¡Hola, peques!"),
    dict(bg=bg_meadow(2), fn=ask_answer("oso", "círculo", "¡CÍRCULO!"), h="¿Qué forma es?"),
    dict(bg=bg_room(), fn=ask_answer("gato", "cuadrado", "¡CUADRADO!"), h="¿Qué forma es?"),
    dict(bg=bg_meadow(3), fn=ask_answer("conejo", "triángulo", "¡TRIÁNGULO!"), h="¿Qué forma es?"),
    dict(bg=bg_meadow(5), fn=s4, h="¿Las repasamos?"),
    dict(bg=bg_room("#e0fbfc", "#98c1d9"), fn=s5, h="¡Repasamos!"),
    dict(bg=bg_meadow(4), fn=s6, h="¿Y el círculo?"),
    dict(bg=bg_room("#fff3b0", "#ffb4a2"), fn=s7, h="¡Muy bien, peques!"),
]

META = dict(
    title="Las formas para niños: círculo, cuadrado y triángulo",
    thumb="¡FORMAS!",
    description="Aprendemos las formas con animalitos: círculo, cuadrado y triángulo. "
                "Vídeo para niños pequeños de 2 a 5 años, con preguntas y respuestas. "
                "#niños #formas #aprender",
    tags=["formas para niños", "aprender las formas", "círculo cuadrado triángulo", "formas geométricas niños",
          "vídeos para niños", "infantil", "aprender jugando"],
    made_for_kids=True,
)

facts = [
    ("El círculo es redondo, el cuadrado tiene 4 lados iguales y el triángulo tiene 3 lados: cada forma dibujada "
     "corresponde a la palabra que se dice",
     "Comprobación visual en out/preview.png", "pendiente"),
]
