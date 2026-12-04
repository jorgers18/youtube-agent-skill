"""¡APRENDEMOS! #5 — Las partes de la cara: nariz, orejas y ojos. For children 2-5.

Same pattern as 0005-formas: question -> answer, big word on screen, gentle moves.
Each animal is asked "¿Dónde está...?"; on "¡Aquí!" it shows that part (paw next to the nose, paws up by the
ears, a happy blink) while a soft sparkly ring glows around it and the word pops in.
No touching the eyes (nothing a child could imitate and hurt themselves with): the cat just blinks.
"""
import math
from art import animal, bg_meadow, bg_room, ANIMALS
from core import ease, wt, confetti_fall

TAG = "¡APRENDEMOS!"

LINES = [
    "¡Hola, peques! ¿Jugamos con la carita?",
    "¿Dónde está la nariz? ¡Aquí está la nariz!",
    "¿Dónde están las orejas? ¡Aquí están las orejas!",
    "¿Dónde están los ojos? ¡Aquí están los ojos!",
    "¡Qué bien! ¿Lo repasamos todos juntos?",
    "Nariz, orejas y ojos. ¡Muy bien!",
    "¿Y la nariz del perrito? ¡Aquí está!",
    "¡Muy bien, peques! ¡Hasta la próxima!",
]

# part -> (fill, darker shade for word outline / ring)
COL = {"nariz": ("#ff8fab", "#b8336a"), "orejas": ("#3a86ff", "#1d4fa8"), "ojos": ("#06d6a0", "#03805f")}
KEY = {"nariz": "nariz", "orejas": "oreja", "ojos": "ojos"}  # wt() substrings for the recap line

# where each part is, in art.animal() local units (before scale): list of (x, y, rx, ry)
SPOTS = {
    "nariz": [(0, -68, 48, 40)],
    "orejas": {"conejo": [(-72, -300, 62, 140), (72, -300, 62, 140)],
               "oso": [(-105, -185, 72, 72), (105, -185, 72, 72)],
               "gato": [(-95, -200, 70, 80), (95, -200, 70, 80)],
               "perro": [(-150, -90, 62, 110), (150, -90, 62, 110)]},
    "ojos": [(-60, -115, 42, 44), (60, -115, 42, 44)],
}
# paws while showing the part (after "¡Aquí!")
SHOW_HANDS = {"nariz": ((-150, 200), (165, 20)), "orejas": ((-125, -255), (125, -255)), "ojos": None}


def nose_paw(ax, ay, s, kind, t):
    """Paw drawn in front of the face, gently pointing next to the nose (the arm itself sits behind the head)."""
    a = ANIMALS[kind]
    px, py = ax + (92 + 4 * math.sin(t * 5)) * s, ay - 40 * s
    return (f'<line x1="{ax + 165 * s:.0f}" y1="{ay + 20 * s:.0f}" x2="{px:.0f}" y2="{py:.0f}" stroke="{a["body"]}" '
            f'stroke-width="{50 * s:.0f}" stroke-linecap="round"/>'
            f'<circle cx="{px:.0f}" cy="{py:.0f}" r="{30 * s:.0f}" fill="{a["belly"]}" stroke="{a["body"]}" '
            f'stroke-width="{6 * s:.0f}"/>')


def spots(part, kind):
    s = SPOTS[part]
    return s[kind] if isinstance(s, dict) else s


def ring(ax, ay, s, part, kind, k, t):
    """Soft glowing ring(s) around the body part, pulsing gently. k 0..1 fades it in."""
    if k <= 0:
        return ""
    fill, dark = COL[part]
    a = min(1.0, k)
    p = 1 + 0.07 * math.sin(t * 6)
    out = ""
    for lx, ly, rx, ry in spots(part, kind):
        cx, cy = ax + lx * s, ay + ly * s
        out += (f'<ellipse cx="{cx:.0f}" cy="{cy:.0f}" rx="{rx * s * p:.0f}" ry="{ry * s * p:.0f}" fill="none" '
                f'stroke="#fff" stroke-width="{16 * s:.0f}" opacity="{0.8 * a:.2f}"/>'
                f'<ellipse cx="{cx:.0f}" cy="{cy:.0f}" rx="{rx * s * p:.0f}" ry="{ry * s * p:.0f}" fill="none" '
                f'stroke="{fill}" stroke-width="{8 * s:.0f}" stroke-dasharray="{18 * s:.0f} {12 * s:.0f}" '
                f'opacity="{a:.2f}"/>')
        for j in range(3):  # tiny sparkles around the ring
            ang = t * 1.5 + j * 2.1
            sx, sy = cx + math.cos(ang) * (rx * s + 22 * s), cy + math.sin(ang) * (ry * s + 22 * s)
            r = 9 * s * (0.8 + 0.3 * math.sin(t * 7 + j))
            out += (f'<path d="M{sx:.0f} {sy - 2 * r:.0f} L{sx + r * .5:.0f} {sy - r * .5:.0f} L{sx + 2 * r:.0f} {sy:.0f} '
                    f'L{sx + r * .5:.0f} {sy + r * .5:.0f} L{sx:.0f} {sy + 2 * r:.0f} L{sx - r * .5:.0f} {sy + r * .5:.0f} '
                    f'L{sx - 2 * r:.0f} {sy:.0f} L{sx - r * .5:.0f} {sy - r * .5:.0f}Z" fill="#ffd93d" opacity="{a:.2f}"/>')
    return out


def word(txt, part, k, y=680, x=540, fs=None):
    """Big word that pops in (k 0..1)."""
    if k <= 0:
        return ""
    fill, dark = COL[part]
    s = 0.4 + 0.6 * ease(min(1, k))
    fs = fs or min(170, int(860 / (0.72 * len(txt))))
    base = f'font-family="DejaVu Sans" font-weight="bold" font-size="{fs}" text-anchor="middle" fill="{fill}"'
    sw1, sw2 = fs * 0.2, fs * 0.08
    return (f'<g transform="translate({x},{y}) scale({s:.2f}) rotate(-4)">'
            f'<text {base} stroke="{dark}" stroke-width="{sw1:.0f}" stroke-linejoin="round" paint-order="stroke">{txt}</text>'
            f'<text {base} stroke="#fff" stroke-width="{sw2:.0f}" stroke-linejoin="round" paint-order="stroke">{txt}</text>'
            f'<text {base}>{txt}</text></g>')


def qmark(t, x, y, k=1.0):
    """Friendly floating question mark (fades out with k -> 0)."""
    if k <= 0:
        return ""
    yy = y + 14 * math.sin(t * 3)
    return (f'<g transform="translate({x},{yy:.0f}) rotate({8 * math.sin(t * 2):.1f})" opacity="{min(1, k):.2f}">'
            f'<circle r="78" fill="#fff" stroke="#c77dff" stroke-width="10"/>'
            f'<text y="42" font-family="DejaVu Sans" font-weight="bold" font-size="120" text-anchor="middle" '
            f'fill="#c77dff">?</text></g>')


def blinking(t, ts):
    """Happy blink: eyes close briefly a few times after ts."""
    if t < ts:
        return False
    return ((t - ts) % 0.9) < 0.28


def ask_answer(kind, part, label, ax=540, ay=1270, s=1.2):
    """One big animal: question with a floating '?', on '¡Aquí!' it shows the part, ring glows, word pops."""
    def fn(t, a, W, D):
        ts = wt(W, "aquí", D * 0.5)
        said = t >= ts
        talk = a if a > 0.05 else None
        hop = abs(math.sin((t - ts) * 5)) * 45 if said and t < ts + 1.3 else 6 * abs(math.sin(t * 3))
        y = ay - hop
        if said:
            face = "joy" if (part == "ojos" and blinking(t, ts)) or part != "ojos" and t < ts + 0.6 else "smile"
            hands = SHOW_HANDS[part] or ((-150, 200), (150 + 12 * math.sin(t * 4), 200))
        else:
            face = "smile"
            hands = ((-175, 60), (175, 60))  # open paws: "where is it?"
        out = animal(ax, y, s, kind=kind, face=face, mouth=talk if face != "joy" else None, hands=hands)
        if said and part == "nariz":
            out += nose_paw(ax, y, s, kind, t)
        out += ring(ax, y, s, part, kind, (t - ts) / 0.4 if said else 0, t)
        out += qmark(t, 850, 760, 1 - (t - ts) / 0.3 if said else 1)
        out += word(label, part, (t - ts) / 0.35 if said else 0)
        return out
    return fn


TRIO = ((200, "oso", "nariz"), (540, "conejo", "orejas"), (880, "gato", "ojos"))  # x = column centre


def trio(t, W, D, hot=None, joy_all=False):
    """Three friends in a row, each with its part. hot: {part: said_t} -> ring + word + hop."""
    out = ""
    for i, (x, ak, part) in enumerate(TRIO):
        ts = (hot or {}).get(part, 99)
        on = t >= ts
        hop = abs(math.sin((t - ts) * 6)) * 40 if ts <= t < ts + 1.2 else 5 * abs(math.sin(t * 3 + i))
        y, s = 1330 - hop, 0.62
        wave = 15 * math.sin(t * 3 + i)
        if on and SHOW_HANDS[part]:
            hands = SHOW_HANDS[part]
        else:
            hands = ((-150, 200), (165 + wave, -70))
        face = "joy" if joy_all or (part == "ojos" and blinking(t, ts)) else "smile"
        out += animal(x, y, s, kind=ak, face=face, hands=hands)
        if on and part == "nariz":
            out += nose_paw(x, y, s, ak, t)
        if on:
            out += ring(x, y, s, part, ak, (t - ts) / 0.3, t)
            out += word(part.upper(), part, (t - ts) / 0.3, y=880, x=x, fs=64)
    return out


def s0(t, a, W, D):  # hello: the bear waves
    w = 22 * math.sin(t * 8)
    return animal(540, 1300, 1.15, kind="oso", face="smile", mouth=a if a > 0.05 else None,
                  hands=((-150, 200), (170 + w, -80)))


def s4(t, a, W, D):  # the three friends together
    return trio(t, W, D)


def s5(t, a, W, D):  # recap: each part glows and its word appears when said
    tk = {k: wt(W, KEY[k], D * (0.08 + 0.2 * i)) for i, (_, _, k) in enumerate(TRIO)}
    return trio(t, W, D, hot=tk)


s6 = ask_answer("perro", "nariz", "¡NARIZ!")


def s7(t, a, W, D):  # goodbye with soft confetti
    return confetti_fall(t, 3, 50) + trio(t, W, D, joy_all=True)


SCENES = [
    dict(bg=bg_meadow(1), fn=s0, h="¡Hola, peques!"),
    dict(bg=bg_meadow(2), fn=ask_answer("oso", "nariz", "¡NARIZ!"), h="¿Dónde está la nariz?"),
    dict(bg=bg_room(), fn=ask_answer("conejo", "orejas", "¡OREJAS!", ay=1330), h="¿Y las orejas?"),
    dict(bg=bg_meadow(3), fn=ask_answer("gato", "ojos", "¡OJOS!"), h="¿Y los ojos?"),
    dict(bg=bg_meadow(5), fn=s4, h="¿Lo repasamos?"),
    dict(bg=bg_room("#e0fbfc", "#98c1d9"), fn=s5, h="¡Repasamos!"),
    dict(bg=bg_meadow(4), fn=s6, h="¿Y el perrito?"),
    dict(bg=bg_room("#fff3b0", "#ffb4a2"), fn=s7, h="¡Muy bien, peques!"),
]

META = dict(
    title="Partes de la cara para niños: nariz, orejas y ojos",
    thumb="¿DÓNDE ESTÁ?",
    description="¿Dónde está la nariz? ¿Y las orejas? ¿Y los ojos? Aprendemos las partes de la cara con animalitos. "
                "Vídeo para niños pequeños de 2 a 5 años, con preguntas y respuestas. "
                "#niños #partesdelcuerpo #aprender",
    tags=["partes de la cara para niños", "partes del cuerpo para niños", "nariz orejas ojos",
          "dónde está la nariz", "vídeos para niños", "infantil", "aprender jugando"],
    made_for_kids=True,
)

facts = [
    ("Cada anillo brillante rodea la parte que se nombra (nariz, orejas, ojos) en el animal dibujado",
     "Comprobación visual en out/preview.png", "pendiente"),
]
