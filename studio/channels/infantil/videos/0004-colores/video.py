"""¡APRENDEMOS! #3 — Los colores con globos: rojo, azul y amarillo. For children 2-5.

Same pattern as 0002-sonidos / 0003-conejitos: question -> answer, big colour word on screen, gentle moves.
Each animal holds a balloon (drawn here in SVG); when the colour is said the balloon bobs and the word pops in.
"""
import math
from art import animal, bg_meadow, bg_room
from core import ease, wt, confetti_fall

TAG = "¡APRENDEMOS!"

LINES = [
    "¡Hola, peques! ¿Jugamos con globos de colores?",
    "Mira este globo. ¿De qué color es? ¡Rojo!",
    "¿Y este globo? ¿De qué color es? ¡Azul!",
    "¿Y este otro? ¿De qué color es? ¡Amarillo!",
    "¡Qué bonitos! ¿Los repasamos todos juntos?",
    "Rojo, azul y amarillo. ¡Muy bien!",
    "¿Dónde está el globo rojo? ¡Aquí está!",
    "¡Muy bien, peques! ¡Hasta la próxima!",
]

# (fill, darker shade for the word outline)
COL = {"rojo": ("#ef3b3b", "#9b1c1c"), "azul": ("#3a86ff", "#1d4fa8"), "amarillo": ("#ffd60a", "#b58900")}


def balloon(x, y, color, s=1.0, hand=None, tilt=0.0):
    """Round pastel-style balloon centred at (x, y); string curves down to `hand` (screen coords) or hangs."""
    rx, ry = 120 * s, 145 * s
    kx, ky = x, y + ry
    if hand:
        hx, hy = hand
    else:
        hx, hy = x + 20 * s, ky + 260 * s
    mx = (kx + hx) / 2 + 40 * s * math.sin(tilt * 0.2 + 1)
    my = (ky + hy) / 2
    return (f'<path d="M{kx:.0f} {ky + 14 * s:.0f} Q{mx:.0f} {my:.0f} {hx:.0f} {hy:.0f}" stroke="#6b6b6b" stroke-width="{5 * s:.1f}" fill="none"/>'
            f'<g transform="rotate({tilt:.1f} {x:.0f} {y + ry:.0f})">'
            f'<path d="M{kx - 18 * s:.0f} {ky + 18 * s:.0f} L{kx:.0f} {ky - 4 * s:.0f} L{kx + 18 * s:.0f} {ky + 18 * s:.0f}Z" fill="{color}"/>'
            f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{rx:.0f}" ry="{ry:.0f}" fill="{color}" stroke="rgba(0,0,0,.12)" stroke-width="{6 * s:.0f}"/>'
            f'<ellipse cx="{x - 45 * s:.0f}" cy="{y - 55 * s:.0f}" rx="{26 * s:.0f}" ry="{44 * s:.0f}" fill="#fff" opacity=".55" '
            f'transform="rotate(-25 {x - 45 * s:.0f} {y - 55 * s:.0f})"/>'
            f'<circle cx="{x - 20 * s:.0f}" cy="{y - 95 * s:.0f}" r="{10 * s:.0f}" fill="#fff" opacity=".6"/></g>')


def color_word(txt, key, k, y=580):
    """Big colour word that pops in (k 0..1)."""
    if k <= 0:
        return ""
    fill, dark = COL[key]
    s = 0.4 + 0.6 * ease(k)
    fs = min(170, int(860 / (0.72 * len(txt))))  # long words (AMARILLO) shrink to fit the width
    return (f'<g transform="translate(540,{y}) scale({s:.2f}) rotate(-4)"><text x="0" y="0" font-family="DejaVu Sans" font-weight="bold" '
            f'font-size="{fs}" text-anchor="middle" fill="{fill}" stroke="{dark}" stroke-width="34" stroke-linejoin="round" paint-order="stroke">{txt}</text>'
            f'<text x="0" y="0" font-family="DejaVu Sans" font-weight="bold" font-size="{fs}" text-anchor="middle" fill="{fill}" '
            f'stroke="#fff" stroke-width="14" stroke-linejoin="round" paint-order="stroke">{txt}</text>'
            f'<text x="0" y="0" font-family="DejaVu Sans" font-weight="bold" font-size="{fs}" text-anchor="middle" fill="{fill}">{txt}</text></g>')


def holder(t, ax, ay, s, kind, key, said_t, flip=False, talk=None, by=None):
    """Animal holding a balloon up with one arm; after said_t the animal jumps and the balloon bobs."""
    said = t >= said_t
    hop = abs(math.sin((t - said_t) * 6)) * 70 * s if said else 6 * abs(math.sin(t * 3))
    sway = 5 * math.sin(t * 2.2)
    hx_l, hy_l = 165, -60
    hand = (ax + (-hx_l if flip else hx_l) * s, ay - hop + hy_l * s)
    bx = hand[0] + (-40 if flip else 40) * s + 12 * math.sin(t * 2)
    by0 = by if by is not None else ay - 560 * s
    bob = abs(math.sin((t - said_t) * 6)) * 40 * s if said else 0
    body = animal(ax, ay - hop, s, kind=kind, face="joy" if said else "smile", mouth=talk,
                  hands=((-150, 200), (hx_l, hy_l)), flip=flip)
    return body + balloon(bx, by0 - hop - bob + 8 * math.sin(t * 2.5), COL[key][0], s * 1.0, hand=hand, tilt=sway)


def ask_answer(kind, key, label):
    """One animal with one balloon: question while it sways, colour word when the answer is said."""
    def fn(t, a, W, D):
        ts = wt(W, key, D * 0.75)
        said = t >= ts
        talk = a if (said and a > 0.05) else None
        return (holder(t, 420, 1430, 1.05, kind, key, ts, talk=talk, by=880)
                + color_word(label, key, (t - ts) / 0.35 if said else 0))
    return fn


def s0(t, a, W, D):  # hello: the bear waves, three balloons float around
    w = 22 * math.sin(t * 8)
    out = ""
    for i, (x, y, key) in enumerate(((230, 760, "rojo"), (540, 640, "azul"), (850, 760, "amarillo"))):
        out += balloon(x, y + 18 * math.sin(t * 2 + i * 1.7), COL[key][0], 0.85, tilt=6 * math.sin(t * 1.8 + i))
    return out + animal(540, 1420, 1.0, kind="oso", face="smile", mouth=a if a > 0.05 else None,
                        hands=((-150, 200), (165 + w, -60)))


TRIO = ((260, "oso", "rojo"), (560, "gato", "azul"), (870, "conejo", "amarillo"))  # x = balloon centre


def s4(t, a, W, D):  # the three friends with their balloons, gentle sway
    out = ""
    for i, (x, kind, key) in enumerate(TRIO):
        out += holder(t + i * 0.7, x - 127, 1470, 0.62, kind, key, 99, by=1000)
    return out


def s5(t, a, W, D):  # recap: each balloon bobs and its word appears when said
    out = ""
    for i, (x, kind, key) in enumerate(TRIO):
        tk = wt(W, key, D * (0.15 + 0.2 * i))
        out += holder(t, x - 127, 1470, 0.62, kind, key, tk if t < tk + 1.0 else 99, by=1000)
        if t >= tk:
            k = (t - tk) / 0.3
            fill, dark = COL[key]
            sc = 0.4 + 0.6 * ease(k)
            out += (f'<g transform="translate({x},{820}) scale({sc:.2f})"><text font-family="DejaVu Sans" font-weight="bold" font-size="56" '
                    f'text-anchor="middle" fill="{fill}" stroke="{dark}" stroke-width="16" stroke-linejoin="round" paint-order="stroke">{key.upper()}</text>'
                    f'<text font-family="DejaVu Sans" font-weight="bold" font-size="56" text-anchor="middle" fill="{fill}" '
                    f'stroke="#fff" stroke-width="6" stroke-linejoin="round" paint-order="stroke">{key.upper()}</text></g>')
    return out


def s6(t, a, W, D):  # where is the red balloon? the bear's balloon bobs on "aquí"
    ta = wt(W, "aquí", D * 0.8)
    out = ""
    for i, (x, kind, key) in enumerate(TRIO):
        st = ta if key == "rojo" else 99
        out += holder(t + (0 if key == "rojo" else i * 0.7), x - 127, 1470, 0.62, kind, key, st, by=1000)
    if t >= ta:
        out += color_word("¡ROJO!", "rojo", (t - ta) / 0.35, y=700)
    return out


def s7(t, a, W, D):  # goodbye with soft confetti
    out = confetti_fall(t, 3, 50)
    for i, (x, kind, key) in enumerate(TRIO):
        out += holder(t + i * 0.7, x - 127, 1470, 0.62, kind, key, 99, by=1000)
    return out


SCENES = [
    dict(bg=bg_meadow(1), fn=s0, h="¡Hola, peques!"),
    dict(bg=bg_meadow(2), fn=ask_answer("oso", "rojo", "¡ROJO!"), h="¿De qué color es?"),
    dict(bg=bg_room(), fn=ask_answer("gato", "azul", "¡AZUL!"), h="¿De qué color es?"),
    dict(bg=bg_meadow(3), fn=ask_answer("conejo", "amarillo", "¡AMARILLO!"), h="¿De qué color es?"),
    dict(bg=bg_meadow(5), fn=s4, h="¿Los repasamos?"),
    dict(bg=bg_room("#e0fbfc", "#98c1d9"), fn=s5, h="¡Repasamos!"),
    dict(bg=bg_meadow(4), fn=s6, h="¿Y el globo rojo?"),
    dict(bg=bg_room("#fff3b0", "#ffb4a2"), fn=s7, h="¡Muy bien, peques!"),
]

META = dict(
    title="Los colores con globos: rojo, azul y amarillo",
    thumb="¡ROJO!",
    description="Aprendemos los colores con globos: rojo, azul y amarillo. Vídeo para niños pequeños de 2 a 5 años. "
                "#niños #colores #aprender",
    tags=["colores para niños", "aprender los colores", "vídeos para niños", "globos de colores", "rojo azul amarillo", "infantil"],
    made_for_kids=True,
)

facts = [
    ("Cada globo es del color que se nombra: rojo, azul y amarillo (colores básicos que reconoce un niño pequeño)",
     "Comprobación visual en out/preview.png", "pendiente"),
]
