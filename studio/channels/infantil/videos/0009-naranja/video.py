"""¡APRENDEMOS! #8 — El color naranja (zanahoria, calabaza y naranja). For children 2-5.

A colour NOT in 0004-colores (rojo, azul, amarillo). One concept: things that are orange.
Same pattern as 0008-juguetes: question -> answer, big word on screen, gentle hops.
Simple and true: carrots, pumpkins and oranges are orange. The cat (orange fur) is left out on purpose so the
colour is only shown on the three objects. Garden drawn here with a mid-blue sky (orange is its complementary,
max contrast) and brown soil, so the white bunny and the green frog keep their contrast. No onomatopoeias.
"""
import math
from art import animal
from core import ease, wt, confetti_fall

TAG = "¡APRENDEMOS!"

LINES = [
    "¡Hola, peques! Hoy buscamos el color naranja.",
    "¿De qué color es la zanahoria? ¡Naranja!",
    "¿De qué color es la calabaza? ¡Naranja!",
    "¿Y de qué color es la naranja? ¡Naranja también!",
    "Repasamos: zanahoria, calabaza y naranja. ¡Todo naranja!",
    "¡Muy bien, peques! ¡Hasta la próxima!",
]

ORANGE, ODARK = "#ff8a1f", "#7a3300"


# ------------------------------------------------------------------ background
def bg_garden(sky="#4f9fe0", hill="#3f8f4a", soil="#8a5a32"):
    """Mid-blue sky (not pale), dark-green hills, brown soil with furrows."""
    o = [f'<rect width="1080" height="1920" fill="{sky}"/>',
         '<circle cx="900" cy="250" r="95" fill="#ffe680"/>']
    for cx, cy in ((180, 320), (520, 190)):
        o.append(f'<g fill="#ffffff" opacity=".9"><circle cx="{cx}" cy="{cy}" r="55"/><circle cx="{cx + 55}" cy="{cy - 22}" '
                 f'r="64"/><circle cx="{cx + 120}" cy="{cy}" r="50"/><rect x="{cx}" y="{cy}" width="120" height="50"/></g>')
    o.append(f'<path d="M0 1240 Q300 1120 620 1230 T1080 1190 V1920 H0Z" fill="{hill}"/>')
    o.append(f'<rect x="0" y="1460" width="1080" height="460" fill="{soil}"/>')
    for y in range(1520, 1920, 90):
        o.append(f'<path d="M0 {y} Q270 {y - 18} 540 {y} T1080 {y}" stroke="#6b4223" stroke-width="10" fill="none"/>')
    for x in range(60, 1080, 160):
        o.append(f'<path d="M{x} 1462 q-14 -34 -4 -52 M{x} 1462 q14 -34 4 -52" stroke="#2f6b37" stroke-width="8" '
                 f'fill="none" stroke-linecap="round"/>')
    return "".join(o)


# ------------------------------------------------------------------ orange things
def carrot(x, y, sc=1.0, rot=0.0):
    return (f'<g transform="translate({x:.0f},{y:.0f}) rotate({rot:.0f}) scale({sc:.2f})">'
            '<path d="M-14 -70 q-30 -50 -6 -78 q10 30 14 60 q4 -40 24 -64 q16 30 -12 82Z" fill="#3fbf5a" stroke="#1e5b2a" stroke-width="5"/>'
            f'<path d="M-42 -66 Q0 -84 42 -66 Q30 30 4 92 Q-2 100 -8 92 Q-34 30 -42 -66Z" fill="{ORANGE}" stroke="{ODARK}" stroke-width="6"/>'
            '<path d="M-26 -30 h20 M8 0 h20 M-18 34 h16" stroke="#c75a00" stroke-width="6" stroke-linecap="round"/>'
            '<ellipse cx="-18" cy="-48" rx="8" ry="16" fill="#fff" opacity=".5"/></g>')


def pumpkin(x, y, sc=1.0, rot=0.0):
    return (f'<g transform="translate({x:.0f},{y:.0f}) rotate({rot:.0f}) scale({sc:.2f})">'
            '<path d="M-6 -64 q-4 -30 14 -42 l10 8 q-12 10 -8 34Z" fill="#3a8a3f" stroke="#1e5b2a" stroke-width="5"/>'
            f'<ellipse cx="-50" cy="0" rx="50" ry="64" fill="{ORANGE}" stroke="{ODARK}" stroke-width="6"/>'
            f'<ellipse cx="50" cy="0" rx="50" ry="64" fill="{ORANGE}" stroke="{ODARK}" stroke-width="6"/>'
            f'<ellipse cx="0" cy="0" rx="46" ry="68" fill="#ff9a3c" stroke="{ODARK}" stroke-width="6"/>'
            '<ellipse cx="-16" cy="-34" rx="9" ry="18" fill="#fff" opacity=".45"/></g>')


def orange_fruit(x, y, sc=1.0, rot=0.0):
    return (f'<g transform="translate({x:.0f},{y:.0f}) rotate({rot:.0f}) scale({sc:.2f})">'
            f'<circle r="66" fill="{ORANGE}" stroke="{ODARK}" stroke-width="6"/>'
            + "".join(f'<circle cx="{dx}" cy="{dy}" r="4" fill="#d96a00"/>' for dx, dy in
                      ((-24, 10), (14, 24), (30, -8), (-6, 40), (-34, -20), (20, 46)))
            + '<ellipse cx="-24" cy="-28" rx="14" ry="9" fill="#fff" opacity=".55"/>'
            '<path d="M0 -64 q2 -12 -2 -20" stroke="#5b3a1a" stroke-width="7" stroke-linecap="round"/>'
            '<path d="M2 -78 q30 -26 56 -8 q-26 22 -56 8Z" fill="#3fbf5a" stroke="#1e5b2a" stroke-width="5"/></g>')


THING = {"zanahoria": carrot, "calabaza": pumpkin, "naranja": orange_fruit}


def word(txt, k, y=620, x=540, fs=None):
    if k <= 0:
        return ""
    s = 0.4 + 0.6 * ease(min(1, k))
    fs = fs or min(150, int(900 / (0.72 * len(txt))))
    base = f'font-family="DejaVu Sans" font-weight="bold" font-size="{fs}" text-anchor="middle" fill="{ORANGE}"'
    return (f'<g transform="translate({x},{y}) scale({s:.2f}) rotate(-4)">'
            f'<text {base} stroke="{ODARK}" stroke-width="{fs * 0.2:.0f}" stroke-linejoin="round" paint-order="stroke">{txt}</text>'
            f'<text {base} stroke="#fff" stroke-width="{fs * 0.07:.0f}" stroke-linejoin="round" paint-order="stroke">{txt}</text>'
            f'<text {base}>{txt}</text></g>')


def qmark(t, x, y, k=1.0):
    if k <= 0:
        return ""
    yy = y + 14 * math.sin(t * 3)
    return (f'<g transform="translate({x},{yy:.0f}) rotate({8 * math.sin(t * 2):.1f})" opacity="{min(1, k):.2f}">'
            f'<circle r="78" fill="#fff" stroke="#8338ec" stroke-width="10"/>'
            f'<text y="42" font-family="DejaVu Sans" font-weight="bold" font-size="120" text-anchor="middle" '
            f'fill="#8338ec">?</text></g>')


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


# ------------------------------------------------------------------ scenes
def s0(t, a, W, D):  # hello: the frog waves, the three orange things rest on the soil
    w = 22 * math.sin(t * 6)
    out = carrot(170, 1700, 0.9, -70) + pumpkin(540, 1760, 0.9) + orange_fruit(910, 1720, 0.9)
    out += animal(540, 1180, 1.0, kind="rana", face="smile", mouth=a if a > 0.05 else None,
                  hands=((-150, 200), (170 + w, -80)))
    tn = wt(W, "naranja", D * 0.7)
    if t >= tn:
        out += word("NARANJA", (t - tn) / 0.35, y=560)
    return out


def ask(kind, thing, key):
    """Animal holds the orange thing up; on the answer it hops, the thing grows a bit and the word pops."""
    def fn(t, a, W, D):
        ts = wt(W, key, D * 0.6); said = t >= ts
        ax, s = 380, 1.0
        hop = abs(math.sin((t - ts) * 5)) * 40 if said and t < ts + 1.2 else 6 * abs(math.sin(t * 3))
        y = 1250 - hop
        hands = ((-175, -60), (175, -60)) if said and t >= ts + 1.2 else ((-150, 200), (165, -90))
        out = animal(ax, y, s, kind=kind, face="joy" if said else "smile",
                     mouth=a if a > 0.05 else None, hands=hands)
        if said and t >= ts + 1.2:  # thing placed big on the right, sparkling
            out += THING[thing](790, 1150, 1.9, 6 * math.sin(t * 2))
            out += sparkles(790, 1150, 170, t, (t - ts - 1.2) / 0.3)
        else:
            p = ease((t - ts) / 1.2) if said else 0.0
            px, py = ax + 165 * s, y - 90 * s - 70
            tx, ty = px + (790 - px) * p, py + (1150 - py) * p - 160 * math.sin(math.pi * p)
            out += THING[thing](tx, ty, 1.2 + 0.7 * p, -15 * (1 - p))
        if not said:
            out += qmark(t, 800, 760)
        else:
            out += word("¡NARANJA!", (t - ts) / 0.35, y=640)
        return out
    return fn


TRIO = ((200, "conejo", "zanahoria"), (540, "oso", "calabaza"), (880, "perro", "naranja"))


def s4(t, a, W, D):  # recap: each animal lifts its thing on its word, all cheer on "todo"
    hots = (wt(W, "zanahoria", D * 0.15), wt(W, "calabaza", D * 0.3), wt(W, "naranja", D * 0.45))
    tall = wt(W, "todo", D * 0.75)
    out = ""
    for i, (x, kind, thing) in enumerate(TRIO):
        hot = hots[i]; on = t >= hot
        hop = abs(math.sin((t - hot) * 6)) * 35 if hot <= t < hot + 1.2 else 5 * abs(math.sin(t * 3 + i))
        y, s = 1300 - hop, 0.62
        hands = ((-150, 200), (175, -110)) if on else ((-150, 200), (150, 200))
        out += animal(x, y, s, kind=kind, face="joy" if t >= tall else "smile", hands=hands)
        if on:
            out += THING[thing](x + 175 * s, y - 110 * s - 55, 0.75, 0)
            out += word(thing.upper(), (t - hot) / 0.3, y=840 + 70 * (i % 2), x=x, fs=42)
        else:
            out += THING[thing](x - 110, 1640, 0.6, 0)
    if t >= tall:
        out += word("¡TODO NARANJA!", (t - tall) / 0.35, y=600)
        out += sparkles(540, 1000, 380, t, (t - tall) / 0.3)
    return out


def s5(t, a, W, D):  # goodbye: everyone waves with soft confetti
    out = confetti_fall(t, 3, 50)
    out += carrot(200, 1720, 0.7, -70) + pumpkin(540, 1760, 0.7) + orange_fruit(880, 1730, 0.7)
    for i, (x, kind, _) in enumerate(TRIO):
        y, s = 1300 - 5 * abs(math.sin(t * 3 + i)), 0.62
        out += animal(x, y, s, kind=kind, face="joy", hands=((-150, 200), (165 + 15 * math.sin(t * 3 + i), -70)))
    return out


SCENES = [
    dict(bg=bg_garden(), fn=s0, h="¡Hola, peques!"),
    dict(bg=bg_garden("#5b6ee1"), fn=ask("conejo", "zanahoria", "¡naranja"), h="¿De qué color es?"),
    dict(bg=bg_garden("#3d8fd1"), fn=ask("oso", "calabaza", "¡naranja"), h="¿De qué color es?"),
    dict(bg=bg_garden("#7b6ad8"), fn=ask("perro", "naranja", "tamb"), h="¿De qué color es?"),
    dict(bg=bg_garden("#5b6ee1"), fn=s4, h="¡Repasamos!"),
    dict(bg=bg_garden(), fn=s5, h="¡Muy bien, peques!"),
]

META = dict(
    title="El color naranja para niños: zanahoria, calabaza y naranja",
    thumb="¡NARANJA!",
    description="¿De qué color es la zanahoria? ¿Y la calabaza? ¿Y la naranja? "
                "Aprendemos el color naranja con animalitos: el conejo, el oso y el perrito nos enseñan "
                "cosas de color naranja. Vídeo para niños pequeños de 2 a 5 años, con preguntas y respuestas. "
                "#niños #colores #colornaranja",
    tags=["color naranja niños", "aprender los colores", "colores para niños", "el color naranja",
          "vídeos para niños", "infantil", "aprender jugando", "zanahoria calabaza naranja"],
    made_for_kids=True,
)

facts = [
    ("La zanahoria, la calabaza y la naranja son de color naranja (las variedades comunes que ve un niño)",
     "Conocimiento general", "color, sin dato numérico"),
]
