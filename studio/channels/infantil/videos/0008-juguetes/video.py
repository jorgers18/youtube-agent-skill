"""¡APRENDEMOS! #7 — Recogemos los juguetes (hábito). For children 2-5.

Same pattern as 0006-cuerpo / 0007-dientes: question -> answer, big word on screen, gentle moves.
Simple and true: when we finish playing, each toy goes back to its place (ball and blocks into the toy box,
the storybook onto the shelf) and the room is tidy. The toy flies in a soft arc to its place on the answer word.
Playroom drawn here with mid-tone walls and a teal rug so the light animals (white bunny, cream bellies) keep
their contrast. No onomatopoeias (Whisper confuses them).
"""
import math
from art import animal, ANIMALS
from core import ease, wt, confetti_fall

TAG = "¡APRENDEMOS!"

LINES = [
    "¡Hola, peques! ¿Recogemos los juguetes?",
    "¿Dónde va la pelota? ¡Dentro de la caja!",
    "¿Y los bloques? ¡También a la caja!",
    "¿Dónde va el cuento? ¡En la estantería!",
    "Repasamos: pelota, bloques y cuento. ¡Cada uno a su sitio!",
    "¿Cómo queda la habitación? ¡Ordenada y bonita!",
    "¡Muy bien, peques! ¡Hasta la próxima!",
]

# word colours: (fill, dark outline)
WCOL = {"caja": ("#ffd93d", "#8a5a00"), "bloques": ("#ffffff", "#1d4fa8"), "estant": ("#ffb4f0", "#7b2d8b"),
        "pelota": ("#ff8fab", "#b8336a"), "cuento": ("#c7d2ff", "#2b2d7c"), "orden": ("#ffffff", "#03805f")}

BX, BY = 800, 1480       # toy box centre (opening at BY-110)
SX, SY = 800, 900        # shelf plank (top surface)


# ------------------------------------------------------------------ background
def bg_play(wall="#4ea8de", stripe="#3b8fc4", floor="#b5793f"):
    """Playroom: mid-tone striped wall (not pale, so white/cream animals stand out), wooden floor, teal rug."""
    o = [f'<rect width="1080" height="1920" fill="{wall}"/>']
    for x in range(0, 1081, 120):
        o.append(f'<rect x="{x}" y="0" width="56" height="1420" fill="{stripe}"/>')
    o.append(f'<rect x="0" y="1420" width="1080" height="500" fill="{floor}"/>')
    for x in range(-200, 1300, 150):
        o.append(f'<line x1="{x}" y1="1420" x2="{x - 140}" y2="1920" stroke="#8f5a2b" stroke-width="6"/>')
    o.append('<ellipse cx="540" cy="1700" rx="440" ry="110" fill="#2a9d8f"/>'
             '<ellipse cx="540" cy="1700" rx="380" ry="80" fill="none" stroke="#7fd8cc" stroke-width="8" stroke-dasharray="26 18"/>')
    return "".join(o)


# ------------------------------------------------------------------ toys and furniture
def ball(x, y, sc=1.0, rot=0.0):
    return (f'<g transform="translate({x:.0f},{y:.0f}) rotate({rot:.0f}) scale({sc:.2f})">'
            '<circle r="60" fill="#ef476f" stroke="#222" stroke-width="6"/>'
            '<path d="M-58 -14 Q0 14 58 -14 L58 14 Q0 42 -58 14Z" fill="#ffd93d"/>'
            '<circle r="60" fill="none" stroke="#222" stroke-width="6"/>'
            '<ellipse cx="-22" cy="-30" rx="14" ry="9" fill="#fff" opacity=".85"/></g>')


def blocks(x, y, sc=1.0, rot=0.0):
    def cube(cx, cy, col, dots):
        d = "".join(f'<circle cx="{cx + dx}" cy="{cy + dy}" r="7" fill="#fff"/>' for dx, dy in dots)
        return (f'<rect x="{cx - 34}" y="{cy - 34}" width="68" height="68" rx="10" fill="{col}" stroke="#222" '
                f'stroke-width="5"/>{d}')
    return (f'<g transform="translate({x:.0f},{y:.0f}) rotate({rot:.0f}) scale({sc:.2f})">'
            + cube(-36, 30, "#3a86ff", [(0, 0)]) + cube(36, 30, "#06d6a0", [(-14, -14), (14, 14)])
            + cube(0, -38, "#ffd93d", [(-16, -16), (0, 0), (16, 16)]) + '</g>')


def book(x, y, sc=1.0, rot=0.0):
    return (f'<g transform="translate({x:.0f},{y:.0f}) rotate({rot:.0f}) scale({sc:.2f})">'
            '<rect x="-52" y="-70" width="104" height="140" rx="10" fill="#8338ec" stroke="#222" stroke-width="6"/>'
            '<rect x="-52" y="-70" width="20" height="140" rx="6" fill="#5f1fc0"/>'
            '<path d="M10 -34 L20 -10 L46 -10 L25 6 L33 32 L10 16 L-13 32 L-5 6 L-26 -10 L0 -10Z" '
            'fill="#ffd93d" stroke="#8a5a00" stroke-width="3"/></g>')


TOY = {"pelota": ball, "bloques": blocks, "cuento": book}


def box_back(x=BX, y=BY):
    return (f'<rect x="{x - 160}" y="{y - 130}" width="320" height="40" rx="12" fill="#a23b5a" stroke="#222" '
            f'stroke-width="6"/>')


def box_front(x=BX, y=BY):
    return (f'<g><rect x="{x - 165}" y="{y - 110}" width="330" height="230" rx="18" fill="#ef476f" stroke="#222" '
            f'stroke-width="7"/><rect x="{x - 165}" y="{y - 110}" width="330" height="34" rx="12" fill="#ff7a96" '
            f'stroke="#222" stroke-width="6"/>'
            f'<path d="M{x} {y - 40} l18 38 l42 4 l-32 28 l10 42 l-38 -22 l-38 22 l10 -42 l-32 -28 l42 -4Z" '
            f'fill="#ffd93d" stroke="#8a5a00" stroke-width="4"/></g>')


def shelf(x=SX, y=SY):
    return (f'<rect x="{x - 190}" y="{y}" width="380" height="30" rx="8" fill="#e09f3e" stroke="#222" stroke-width="6"/>'
            f'<path d="M{x - 150} {y + 30} v50 l40 -50Z M{x + 150} {y + 30} v50 l-40 -50Z" fill="#c07d22" '
            f'stroke="#222" stroke-width="5" stroke-linejoin="round"/>'
            f'<rect x="{x + 70}" y="{y - 120}" width="44" height="120" rx="6" fill="#06d6a0" stroke="#222" stroke-width="5"/>'
            f'<rect x="{x + 118}" y="{y - 100}" width="40" height="100" rx="6" fill="#ffd93d" stroke="#222" stroke-width="5"/>')


def word(txt, key, k, y=620, x=540, fs=None):
    if k <= 0:
        return ""
    fill, dark = WCOL[key]
    s = 0.4 + 0.6 * ease(min(1, k))
    fs = fs or min(150, int(900 / (0.72 * len(txt))))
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


def hop_y(t, ts, said):
    return abs(math.sin((t - ts) * 5)) * 40 if said and t < ts + 1.2 else 6 * abs(math.sin(t * 3))


# ------------------------------------------------------------------ scenes
def s0(t, a, W, D):  # hello: toys on the rug, the bear waves
    w = 22 * math.sin(t * 6)
    out = ball(190, 1760, 0.9, 20) + blocks(900, 1760, 0.9, -8) + book(560, 1840, 0.8, 75)
    out += animal(540, 1260, 1.1, kind="oso", face="smile", mouth=a if a > 0.05 else None,
                  hands=((-150, 200), (170 + w, -80)))
    return out


def put_in(kind, toy, key, wkey, label, target="box", inside=()):
    """Animal holds the toy up; on the answer word the toy flies in a soft arc to the box or the shelf."""
    def fn(t, a, W, D):
        ts = wt(W, key, D * 0.5); said = t >= ts
        ax, s = 330, 1.0
        y = 1260 - hop_y(t, ts, said)
        hands = ((-150, 200), (165, -90))
        px, py = ax + 165 * s, y - 90 * s - 80
        if target == "box":
            ex, ey = BX, BY - 120
        else:
            ex, ey = SX - 60, SY - 70
        p = ease((t - ts) / 0.8) if said else 0.0
        tx = px + (ex - px) * p
        ty = py + (ey - py) * p - 260 * math.sin(math.pi * p)
        trot = (0 if target == "box" else -20) * (1 - p) + 200 * p if toy == "pelota" else -20 * (1 - p)
        out = ""
        if target == "box":
            out += box_back()
            for j, it in enumerate(inside):
                out += TOY[it](BX + (60 if j == 0 else -70), BY - 115, 0.8, 0)
            out += TOY[toy](tx, ty, 1.0, trot)
            out += box_front()
        else:
            out += shelf() + TOY[toy](tx, ty, 1.0, trot)
        if said and p < 1:
            hands = ((-150, 200), (175, -40))
        if p >= 1:
            hands = ((-175, -60), (175, -60))
            out = out  # toy already placed
        out = (out + animal(ax, y, s, kind=kind, face="joy" if said and t < ts + 1.2 else "smile",
                            mouth=a if a > 0.05 else None, hands=hands))
        if not said:  # draw toy in front of the paw while holding it
            out += TOY[toy](px, py, 1.0, -20)
            out += qmark(t, BX, 860 if target == "box" else 680)
        else:
            out += word(label, wkey, (t - ts) / 0.35, y=720 if target == "box" else 600)
            if p >= 1:
                out += sparkles(ex, ey, 110, t, (t - ts - 0.8) / 0.3)
        return out
    return fn


TRIO = ((200, "oso", "pelota"), (540, "perro", "bloques"), (880, "conejo", "cuento"))


def s4(t, a, W, D):  # recap: each animal lifts its toy on its word
    hots = (wt(W, "pelota", D * 0.15), wt(W, "bloque", D * 0.3), wt(W, "cuento", D * 0.45))
    tsit = wt(W, "sitio", D * 0.8)
    out = ""
    for i, (x, kind, toy) in enumerate(TRIO):
        hot = hots[i]; on = t >= hot
        hop = abs(math.sin((t - hot) * 6)) * 35 if hot <= t < hot + 1.2 else 5 * abs(math.sin(t * 3 + i))
        y, s = 1340 - hop, 0.62
        hands = ((-150, 200), (175, -110)) if on else ((-150, 200), (150, 200))
        if t >= tsit:
            hands = ((-175, -60), (175, -60))
        out += animal(x, y, s, kind=kind, face="joy" if t >= tsit else "smile", hands=hands)
        if on and t < tsit:
            out += TOY[toy](x + 175 * s, y - 110 * s - 55, 0.7, 0)
        elif not on:
            out += TOY[toy](x - 120, 1600, 0.6, 15)
        k = (t - hot) / 0.3 if on else 0
        out += word(toy.upper(), toy if toy != "bloques" else "bloques", k, y=880, x=x, fs=58)
    if t >= tsit:
        out += sparkles(540, 1050, 380, t, (t - tsit) / 0.3)
    return out


def s5(t, a, W, D):  # tidy room: box full, book on the shelf
    ts = wt(W, "orden", D * 0.55); said = t >= ts
    ax, s = 330, 1.0
    y = 1260 - hop_y(t, ts, said)
    out = shelf() + book(SX - 60, SY - 70, 1.0, 0)
    out += box_back() + ball(BX + 60, BY - 115, 0.8) + blocks(BX - 70, BY - 115, 0.8) + box_front()
    if said:
        out += animal(ax, y, s, kind="gato", face="joy", hands=((-175, -60), (175, -60)))
        out += word("¡ORDENADA!", "orden", (t - ts) / 0.35, y=600)
        out += sparkles(BX, BY - 200, 170, t, (t - ts) / 0.3) + sparkles(SX - 60, SY - 120, 120, t + 1, (t - ts) / 0.3)
    else:
        out += animal(ax, y, s, kind="gato", face="smile", mouth=a if a > 0.05 else None,
                      hands=((-175, 60), (175, 60)))
        out += qmark(t, 330, 700)
    return out


def s6(t, a, W, D):  # goodbye: everyone waves, soft confetti, tidy box behind
    out = confetti_fall(t, 3, 50)
    for i, (x, kind, _) in enumerate(TRIO):
        y, s = 1340 - 5 * abs(math.sin(t * 3 + i)), 0.62
        out += animal(x, y, s, kind=kind, face="joy", hands=((-150, 200), (165 + 15 * math.sin(t * 3 + i), -70)))
    return out


SCENES = [
    dict(bg=bg_play(), fn=s0, h="¡Hola, peques!"),
    dict(bg=bg_play("#5fbf8f", "#4aa679"), fn=put_in("oso", "pelota", "dentro", "caja", "¡EN LA CAJA!"),
         h="¿Dónde va la pelota?"),
    dict(bg=bg_play("#9b8cf0", "#8574dd"), fn=put_in("perro", "bloques", "tambi", "bloques", "¡A LA CAJA!",
                                                       inside=("pelota",)), h="¿Y los bloques?"),
    dict(bg=bg_play("#f28482", "#de6e6c"), fn=put_in("conejo", "cuento", "estant", "estant", "¡ESTANTERÍA!",
                                                       target="shelf"), h="¿Dónde va el cuento?"),
    dict(bg=bg_play("#5fbf8f", "#4aa679"), fn=s4, h="¡Repasamos!"),
    dict(bg=bg_play("#9b8cf0", "#8574dd"), fn=s5, h="¿Cómo queda?"),
    dict(bg=bg_play(), fn=s6, h="¡Muy bien, peques!"),
]

META = dict(
    title="Recoger los juguetes para niños: cada uno a su sitio",
    thumb="¡A RECOGER!",
    description="¿Dónde va la pelota? ¿Y los bloques? ¿Dónde va el cuento? "
                "Aprendemos a recoger los juguetes con animalitos: la pelota y los bloques a la caja, "
                "el cuento a la estantería, y la habitación queda ordenada y bonita. "
                "Vídeo para niños pequeños de 2 a 5 años, con preguntas y respuestas. "
                "#niños #recogerjuguetes #hábitos",
    tags=["recoger los juguetes niños", "ordenar la habitación", "hábitos para niños", "a recoger",
          "vídeos para niños", "infantil", "aprender jugando", "rutinas para niños"],
    made_for_kids=True,
)

facts = [
    ("Recoger los juguetes al terminar de jugar es un hábito sencillo de orden adecuado para niños de 2 a 5 años",
     "Pauta educativa habitual (rutinas y autonomía en educación infantil)", "hábito, sin dato numérico"),
]
