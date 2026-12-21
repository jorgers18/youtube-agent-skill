"""RADIO SOMONTE · CAPÍTULO 7 (GRAN FINAL) — "La campana".

Serie original de ficción (ficha: studio/channels/historias/series/radio-somonte.md). Resumen rapidísimo del cap. 6
(Dani sigue en la torre y el agua sube). Julián y Tomás se ven por primera vez en cincuenta años, reman juntos en la
vieja barca, encuentran a Dani abrazado a la campana escondida, lo rescatan y tocan la campana a la vez: perdón.
Tomás le devuelve la llave; Julián: "Quédatela. Vuelve a casa." El agua cubre la torre. Guiño final: a medianoche la
radio se enciende otra vez: "Aquí Radio Peñavera… ¿hay alguien?". Final emotivo, sin violencia.

Ganchos candidatos (CRECIMIENTO.md §1):
  1. "Dani seguía en la torre. Y el agua subía."  <- elegido (promesa entera + resumen del cliffhanger, 9 palabras)
  2. "Cincuenta años sin hablarse. Diez minutos para salvarlo."
  3. "Una campana que no existe salvó a un niño."
Bucle: acaba con la radio y "¿Quién crees que habla?"; la primera escena enseña la torre en la tormenta.

Helpers de los caps. 2-6 copiados para que el archivo sea autónomo; dibujos nuevos: barca de remos con los dos
ancianos, campana de bronce escondida, amanecer en calma tras la tormenta, torre cubierta (solo la cruz asoma).
"""
import math
import random
from art import person
from core import ease, wt

TAG = "CAPÍTULO 7 · FINAL"

LINES = [
    "Dani seguía en la torre. Y el agua subía.",
    "En la orilla, Julián y Tomás se vieron por primera vez en cincuenta años.",
    "No dijeron nada. Empujaron la vieja barca y remaron juntos contra la tormenta.",
    "Dani estaba arriba, en el arco, abrazado a la campana escondida.",
    "Lo subieron a la barca. Y antes de irse, los dos tocaron la campana. A la vez.",
    "Perdóname, dijo Tomás, y le dio la llave. Julián sonrió: Quédatela. Vuelve a casa.",
    "El agua cubrió la torre. Pero a medianoche, la radio volvió a encenderse: Aquí Radio Peñavera… ¿hay alguien?",
    "Fin de Radio Somonte. Esta noche empieza una historia nueva: sígueme. ¿Quién crees que habla? Comenta.",
]

TEAL, RED, GOLD, CYAN, PINK, AMBER = "#2a9d8f", "#e63946", "#ffd166", "#4cc9f0", "#f72585", "#ff9f1c"
ORANGE, MUD = "#f3722c", "#6b4f3a"
FONT = 'font-family="DejaVu Sans" font-weight="bold"'
NORA_HAIR = "#3b2416"
NORA = dict(skin="light", hair="short", haircol=NORA_HAIR, shirt=ORANGE, pants="#264653", shoes="#111")


# ---------------------------------------------------------------- characters
def nora(x, y, s=1.0, flip=False, tilt=0, **kw):
    """Nora: long dark-brown hair behind the head, orange T-shirt."""
    tr = f'translate({x},{y}) rotate({tilt}) scale({-s if flip else s},{s})'
    back = (f'<g transform="{tr}"><path d="M-125 -120 Q-150 40 -108 120 L108 120 Q150 40 125 -120 Z" '
            f'fill="{NORA_HAIR}"/></g>')
    return back + person(x, y, s, flip=flip, tilt=tilt, **{**NORA, **kw})


# ---------------------------------------------------------------- props
def text_pop(txt, x, y, k, size=120, fill=PINK):
    return (f'<g transform="translate({x},{y}) scale({0.6 + 0.4 * k:.2f})" opacity="{k:.2f}">'
            f'<text x="0" y="0" {FONT} font-size="{size}" fill="{fill}" stroke="#111" stroke-width="9" '
            f'paint-order="stroke" text-anchor="middle">{txt}</text></g>')


def radio(x, y, s=1.0, on=0.0, muddy=False, open_back=False, t=0.0):
    """1960s transistor radio: leather case, round speaker grille, dial window with a needle, telescopic antenna.
    `on` lights the dial amber; `open_back` shows the empty battery slot."""
    nx = -40 + 80 * ((math.sin(t * 1.7) + 1) / 2) if on > 0 else -30
    o = [f'<g transform="translate({x},{y}) scale({s})">',
         '<line x1="110" y1="-120" x2="200" y2="-330" stroke="#ced4da" stroke-width="10" stroke-linecap="round"/>',
         '<circle cx="200" cy="-330" r="12" fill="#ced4da"/>',
         '<rect x="-180" y="-130" width="360" height="250" rx="34" fill="#7f4f24" stroke="#3d2b1f" stroke-width="8"/>',
         '<rect x="-160" y="-110" width="320" height="64" rx="12" fill="#2b2118"/>']
    if on > 0:
        o.append(f'<rect x="-160" y="-110" width="320" height="64" rx="12" fill="{AMBER}" opacity="{0.75 * on:.2f}"/>')
    for i in range(9):
        o.append(f'<line x1="{-140 + i * 35}" y1="-100" x2="{-140 + i * 35}" y2="{-86 if i % 2 else -76}" '
                 f'stroke="#111" stroke-width="3"/>')
    o.append(f'<line x1="{nx:.0f}" y1="-106" x2="{nx:.0f}" y2="-50" stroke="{RED}" stroke-width="6"/>')
    o.append('<circle cx="-70" cy="40" r="62" fill="#3d2b1f"/>')
    for r in (50, 36, 22, 8):
        o.append(f'<circle cx="-70" cy="40" r="{r}" fill="none" stroke="#a68a64" stroke-width="5"/>')
    o.append('<circle cx="90" cy="40" r="34" fill="#c9a227" stroke="#3d2b1f" stroke-width="6"/>'
             '<line x1="90" y1="40" x2="90" y2="12" stroke="#3d2b1f" stroke-width="6"/>'
             f'<text x="20" y="108" {FONT} font-size="22" fill="#e9d8a6" text-anchor="middle">SOMONTE 1960</text>')
    if open_back:
        o.append('<rect x="20" y="-30" width="130" height="70" rx="8" fill="#111" stroke="#adb5bd" stroke-width="4"/>'
                 f'<text x="85" y="15" {FONT} font-size="30" fill="{RED}" text-anchor="middle">VACÍO</text>')
    if muddy:
        o.append(f'<path d="M-180 60 Q-120 20 -60 70 Q0 110 60 60 Q120 30 180 80 L180 120 L-180 120 Z" fill="{MUD}" '
                 f'opacity=".85"/><circle cx="130" cy="-20" r="20" fill="{MUD}" opacity=".7"/>')
    o.append('</g>')
    return "".join(o)


def waves(x, y, t, k=1.0, col=AMBER, n=4):
    """Sound waves coming out of the radio."""
    o = []
    for i in range(n):
        p = ((t * 0.9 + i / n) % 1.0)
        o.append(f'<path d="M{x + 40 + p * 260:.0f} {y - 80 - p * 140:.0f} Q{x + 110 + p * 330:.0f} {y:.0f} '
                 f'{x + 40 + p * 260:.0f} {y + 80 + p * 140:.0f}" stroke="{col}" stroke-width="10" fill="none" '
                 f'stroke-linecap="round" opacity="{k * (1 - p):.2f}"/>')
    return "".join(o)


def tower(x, y, s=1.0, water=0.0, col="#8d7b68"):
    """The drowned bell tower of Somonte: stone, empty bell arch, cross. `water` = how much of it is covered (0..1)."""
    o = [f'<g transform="translate({x},{y}) scale({s})">',
         f'<rect x="-90" y="-520" width="180" height="620" fill="{col}" stroke="#4a3f35" stroke-width="6"/>']
    for r in range(8):
        for c in range(3):
            o.append(f'<rect x="{-84 + c * 60 + (30 if r % 2 else 0)}" y="{-500 + r * 75}" width="52" height="4" '
                     f'fill="#4a3f35" opacity=".5"/>')
    o.append('<path d="M-110 -520 L0 -640 L110 -520 Z" fill="#5e503f"/>'
             '<path d="M-45 -470 L-45 -380 L45 -380 L45 -470 Q0 -520 -45 -470 Z" fill="#14110f"/>'
             '<rect x="-6" y="-720" width="12" height="90" fill="#3d3d3d"/><rect x="-30" y="-700" width="60" height="12" fill="#3d3d3d"/>'
             '<path d="M-90 60 L90 60 L90 100 L-90 100 Z" fill="#3e8e7e" opacity=".5"/>')
    if water > 0:
        h = 720 * water
        o.append(f'<rect x="-100" y="{100 - h:.0f}" width="200" height="{h:.0f}" fill="#1d3557" opacity=".9"/>')
    o.append('</g>')
    return "".join(o)


def water_line(y, t, col="#457b9d", amp=10, depth=None):
    bot = 1920 if depth is None else y + depth
    pts = " ".join(f"{x},{y + amp * math.sin(x / 70 + t * 2):.0f}" for x in range(0, 1100, 40))
    return (f'<polygon points="0,{bot} {pts} 1080,{bot}" fill="{col}" opacity=".9"/>'
            f'<polyline points="{pts}" stroke="#a8dadc" stroke-width="5" fill="none" opacity=".7"/>')


def clock(x, y, txt, k=1.0, s=1.0, col=RED):
    return (f'<g transform="translate({x},{y}) scale({s})" opacity="{k:.2f}">'
            f'<rect x="-170" y="-70" width="340" height="140" rx="22" fill="#0b0b0f" stroke="#333" stroke-width="6"/>'
            f'<text x="0" y="38" font-family="DejaVu Sans Mono" font-weight="bold" font-size="96" fill="{col}" '
            f'text-anchor="middle">{txt}</text></g>')


def sparkle(x, y, t, k=1.0):
    r = 30 + 12 * math.sin(t * 8)
    return (f'<g opacity="{k:.2f}"><path d="M{x} {y - r * 2:.0f} L{x + 10} {y - 10} L{x + r * 2:.0f} {y} L{x + 10} {y + 10} '
            f'L{x} {y + r * 2:.0f} L{x - 10} {y + 10} L{x - r * 2:.0f} {y} L{x - 10} {y - 10} Z" fill="{GOLD}"/></g>')


# ---------------------------------------------------------------- backgrounds
def bg_reservoir(night=False, seed=3):
    """Dry reservoir: cracked mud banks, mountains, low water, hot sky (or night)."""
    random.seed(seed)
    sky = ("#03071e", "#1b263b") if night else ("#f8961e", "#ffd6a5")
    o = [f'<defs><linearGradient id="skyS{int(night)}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{sky[0]}"/>'
         f'<stop offset="1" stop-color="{sky[1]}"/></linearGradient></defs>',
         f'<rect width="1080" height="1920" fill="url(#skyS{int(night)})"/>']
    if night:
        for _ in range(50):
            o.append(f'<circle cx="{random.randint(0, 1080)}" cy="{random.randint(0, 700)}" r="{random.choice((2, 3))}" '
                     f'fill="#fff" opacity=".7"/>')
        o.append('<circle cx="840" cy="260" r="70" fill="#f1faee"/>')
    else:
        o.append('<circle cx="820" cy="300" r="110" fill="#fff3b0"/>')
    mc = "#2d3142" if night else "#9c6644"
    o.append(f'<path d="M0 900 L200 620 L380 820 L560 560 L760 800 L920 640 L1080 860 L1080 1100 L0 1100 Z" fill="{mc}"/>')
    o.append(f'<rect x="0" y="1000" width="1080" height="920" fill="{"#3a2e25" if night else "#b08968"}"/>')
    for _ in range(26):  # cracks
        x, y = random.randint(0, 1080), random.randint(1050, 1900)
        o.append(f'<path d="M{x} {y} l{random.randint(-60, 60)} {random.randint(10, 50)} l{random.randint(-50, 50)} '
                 f'{random.randint(10, 40)}" stroke="{"#241c16" if night else "#7f5539"}" stroke-width="4" fill="none"/>')
    o.append('<rect x="0" y="1000" width="1080" height="16" fill="#ddb892" opacity=".5"/>')  # old water mark
    return "".join(o)


def bg_bedroom():
    """Grandpa's house at night: blue walls, window with moon, bedside table."""
    return ('<rect width="1080" height="1920" fill="#14213d"/>'
            '<rect x="120" y="260" width="380" height="460" rx="10" fill="#0b132b" stroke="#5c4033" stroke-width="18"/>'
            '<line x1="310" y1="260" x2="310" y2="720" stroke="#5c4033" stroke-width="12"/>'
            '<line x1="120" y1="490" x2="500" y2="490" stroke="#5c4033" stroke-width="12"/>'
            '<circle cx="400" cy="370" r="46" fill="#f1faee"/>'
            '<rect x="0" y="1500" width="1080" height="420" fill="#2b1d14"/>'
            + "".join(f'<line x1="{x}" y1="1500" x2="{x}" y2="1920" stroke="#1a110b" stroke-width="5"/>'
                      for x in range(0, 1080, 135))
            + '<rect x="600" y="1180" width="420" height="40" fill="#6f4e37"/><rect x="630" y="1220" width="360" height="300" fill="#5c4033"/>')


def bg_static(t=0.0, seed=7):
    random.seed(seed)
    o = ['<rect width="1080" height="1920" fill="#111"/>']
    for _ in range(90):
        y = random.randint(0, 1920)
        o.append(f'<rect x="0" y="{y}" width="1080" height="{random.randint(2, 8)}" fill="#fff" opacity="{random.random() * 0.12:.2f}"/>')
    return "".join(o)


def bg_dial():
    """Close-up of a radio dial band, warm glow."""
    o = ['<rect width="1080" height="1920" fill="#1b130d"/>',
         '<ellipse cx="540" cy="960" rx="700" ry="500" fill="#ff9f1c" opacity=".08"/>']
    for i in range(30):
        o.append(f'<line x1="{60 + i * 33}" y1="300" x2="{60 + i * 33}" y2="{360 if i % 5 else 400}" stroke="#7f5539" stroke-width="5"/>')
    return "".join(o)


DANI = dict(skin="light", hair="curly", haircol="#c8553d", shirt="#2d6a4f", pants="#343a40", shoes="#111", glasses=True)


def dani(x, y, s=1.0, **kw):
    """Dani: curly red hair, glasses, green T-shirt."""
    return person(x, y, s, **{**DANI, **kw})


def key(x, y, s=1.0, rot=0):
    """Old rusty door key."""
    return (f'<g transform="translate({x},{y}) rotate({rot}) scale({s})">'
            '<circle cx="-110" cy="0" r="55" fill="none" stroke="#8b5a2b" stroke-width="22"/>'
            '<rect x="-60" y="-12" width="200" height="24" rx="8" fill="#8b5a2b"/>'
            '<rect x="100" y="10" width="20" height="45" fill="#8b5a2b"/><rect x="128" y="10" width="14" height="32" fill="#8b5a2b"/>'
            '<circle cx="-80" cy="-30" r="10" fill="#bc6c25" opacity=".8"/><circle cx="30" cy="5" r="8" fill="#6f1d1b" opacity=".7"/>'
            '</g>')


def chalk(txt, x, y, k, size=78):
    """Fresh white chalk handwriting on the stone wall."""
    return (f'<text x="{x}" y="{y}" font-family="DejaVu Sans" font-style="italic" font-size="{size}" fill="#f8f9fa" '
            f'opacity="{0.9 * k:.2f}" text-anchor="middle" stroke="#dee2e6" stroke-width="2" '
            f'stroke-dasharray="6 3">{txt}</text>')


def bell_rings(x, y, t, k=1.0, col=GOLD, n=4):
    """Concentric rings of a bell toll."""
    o = []
    for i in range(n):
        p = (t * 0.8 + i / n) % 1.0
        o.append(f'<circle cx="{x}" cy="{y}" r="{60 + p * 520:.0f}" fill="none" stroke="{col}" stroke-width="{14 * (1 - p) + 2:.0f}" '
                 f'opacity="{k * (1 - p):.2f}"/>')
    return "".join(o)


def bg_inside(seed=4):
    """Inside the drowned tower: wet stone walls, a shaft of light from the empty bell arch, mud floor."""
    random.seed(seed)
    o = ['<rect width="1080" height="1920" fill="#2b2622"/>']
    for r in range(26):
        for c in range(6):
            o.append(f'<rect x="{c * 190 - (95 if r % 2 else 0)}" y="{r * 76}" width="184" height="70" rx="6" '
                     f'fill="#3c3530" opacity="{0.5 + random.random() * 0.4:.2f}"/>')
    o.append('<path d="M420 0 L660 0 L860 1920 L220 1920 Z" fill="#ffd6a5" opacity=".12"/>')
    o.append('<rect x="0" y="0" width="1080" height="1300" fill="#1d3557" opacity=".12"/>')  # old water stain
    o.append('<rect x="0" y="1300" width="1080" height="10" fill="#a8dadc" opacity=".25"/>')
    o.append(f'<rect x="0" y="1560" width="1080" height="360" fill="{MUD}"/>')
    for _ in range(12):
        o.append(f'<ellipse cx="{random.randint(40, 1040)}" cy="{random.randint(1600, 1900)}" rx="{random.randint(30, 70)}" '
                 f'ry="18" fill="#4a3426"/>')
    return "".join(o)


def bg_up():
    """Looking up the tower shaft at the empty bell arch, sky through it."""
    o = ['<rect width="1080" height="1920" fill="#1f1b18"/>',
         '<path d="M0 1920 L330 520 L750 520 L1080 1920 Z" fill="#3c3530"/>',
         '<path d="M330 520 L330 260 Q540 120 750 260 L750 520 Z" fill="#a2d2ff"/>',
         '<line x1="540" y1="160" x2="540" y2="300" stroke="#3d3d3d" stroke-width="10" stroke-dasharray="12 10"/>']
    for i in range(8):
        y = 620 + i * 160
        o.append(f'<line x1="{330 - i * 42}" y1="{y}" x2="{750 + i * 42}" y2="{y}" stroke="#2b2622" stroke-width="6"/>')
    return "".join(o)


JULIAN = dict(skin="light", hair="short", haircol="#f1f3f5", shirt="#7f5539", pants="#495057", shoes="#111")
MORSE = {"N": "-.", "O": "---", "R": ".-.", "A": ".-"}


def julian(x, y, s=1.0, **kw):
    """Grandpa Julián: white hair, brown waistcoat over a pale shirt, white moustache."""
    tr = f'translate({x},{y}) scale({-s if kw.get("flip") else s},{s})'
    extra = (f'<g transform="{tr}"><path d="M-60 120 L-20 120 L0 260 L20 120 L60 120 L40 300 L-40 300 Z" fill="#e9ecef"/>'
             '<path d="M-55 -62 Q0 -92 55 -62 Q30 -48 0 -60 Q-30 -48 -55 -62 Z" fill="#f1f3f5"/></g>')
    return person(x, y, s, **{**JULIAN, **kw}) + extra


def photo(x, y, s=1.0, k=1.0, label="TOMÁS"):
    """Old b/w photo of a smiling boy (Tomás), slightly tilted."""
    return (f'<g transform="translate({x},{y}) rotate(-6) scale({s})" opacity="{k:.2f}">'
            '<rect x="-190" y="-240" width="380" height="460" fill="#f8f9fa" stroke="#adb5bd" stroke-width="4"/>'
            '<rect x="-160" y="-210" width="320" height="320" fill="#6c757d"/>'
            f'<g opacity=".9">{person(0, -20, 0.42, skin="light", hair="buzz", haircol="#212529", shirt="#adb5bd", pants="#495057", face="joy")}</g>'
            f'<text x="0" y="180" font-family="DejaVu Sans" font-style="italic" font-size="46" fill="#343a40" '
            f'text-anchor="middle">{label}, 1968</text></g>')


def door(x, y, s=1.0, light=0.0):
    """Closed bedroom door with a strip of light underneath."""
    return (f'<g transform="translate({x},{y}) scale({s})">'
            '<rect x="-220" y="-520" width="440" height="1040" fill="#6f4e37" stroke="#3d2b1f" stroke-width="12"/>'
            '<rect x="-170" y="-460" width="340" height="400" fill="none" stroke="#3d2b1f" stroke-width="8"/>'
            '<rect x="-170" y="-10" width="340" height="440" fill="none" stroke="#3d2b1f" stroke-width="8"/>'
            '<circle cx="150" cy="20" r="22" fill="#c9a227"/>'
            f'<rect x="-220" y="512" width="440" height="14" fill="{GOLD}" opacity="{0.3 + 0.6 * light:.2f}"/></g>')


def notebook(x, y, s=1.0, n=4, k=1.0):
    """Dani's squared notebook with the numbers written on it."""
    nums = ["42", "12", "3", "58"]
    o = [f'<g transform="translate({x},{y}) rotate(-4) scale({s})" opacity="{k:.2f}">',
         '<rect x="-300" y="-360" width="600" height="720" rx="14" fill="#f8f9fa" stroke="#adb5bd" stroke-width="6"/>']
    for i in range(12):
        o.append(f'<line x1="-280" y1="{-320 + i * 60}" x2="280" y2="{-320 + i * 60}" stroke="#a2d2ff" stroke-width="3"/>')
    for i in range(min(n, 4)):
        o.append(f'<text x="{-150 + (i % 2) * 300}" y="{-170 + (i // 2) * 220}" font-family="DejaVu Sans Mono" '
                 f'font-weight="bold" font-size="150" fill="#1d3557" text-anchor="middle">{nums[i]}</text>')
    o.append('</g>')
    return "".join(o)


def bg_map():
    """Hand-drawn hiking map: contour lines, the reservoir, Peñavera and the hermitage on the hill."""
    o = ['<rect width="1080" height="1920" fill="#f1e3c6"/>']
    for i in range(7):
        r = 120 + i * 90
        o.append(f'<ellipse cx="700" cy="700" rx="{r}" ry="{r * 0.75:.0f}" fill="none" stroke="#a47148" stroke-width="4" '
                 f'opacity=".6"/>')
    o.append('<path d="M60 1500 Q260 1300 520 1420 Q760 1540 1020 1400 L1020 1800 L60 1800 Z" fill="#8ecae6"/>'
             f'<text x="540" y="1680" {FONT} font-size="46" fill="#1d3557" text-anchor="middle">EMBALSE DE SOMONTE</text>'
             '<rect x="150" y="1150" width="60" height="60" fill="#6c584c"/><rect x="230" y="1180" width="50" height="50" fill="#6c584c"/>'
             f'<text x="220" y="1290" {FONT} font-size="40" fill="#3d2b1f" text-anchor="middle">PEÑAVERA</text>'
             '<path d="M240 1150 Q400 950 520 900 Q620 860 700 700" stroke="#9d0208" stroke-width="8" fill="none" '
             'stroke-dasharray="20 14"/>')
    return "".join(o)


def hermitage(x, y, s=1.0):
    """Small abandoned hermitage silhouette with a bell gable."""
    return (f'<g transform="translate({x},{y}) scale({s})">'
            '<rect x="-120" y="-120" width="240" height="140" fill="#212529"/>'
            '<path d="M-140 -120 L0 -210 L140 -120 Z" fill="#212529"/>'
            '<rect x="-30" y="-290" width="60" height="90" fill="#212529"/>'
            '<path d="M-14 -265 L14 -265 L14 -225 L-14 -225 Z" fill="#0b0b0f"/></g>')


def bg_window_night():
    """View from the bedroom window: dark hills, the hermitage on top, starry sky, window frame."""
    random.seed(17)
    o = ['<rect width="1080" height="1920" fill="#03071e"/>']
    for _ in range(60):
        o.append(f'<circle cx="{random.randint(0, 1080)}" cy="{random.randint(0, 900)}" r="{random.choice((2, 3))}" '
                 f'fill="#fff" opacity=".7"/>')
    o.append('<path d="M0 1200 L250 900 L540 720 L820 900 L1080 1150 L1080 1920 L0 1920 Z" fill="#14213d"/>')
    o.append(hermitage(540, 730, 0.7))
    o.append('<rect x="0" y="0" width="1080" height="1920" fill="none" stroke="#5c4033" stroke-width="80"/>'
             '<line x1="540" y1="0" x2="540" y2="1920" stroke="#5c4033" stroke-width="24"/>'
             '<rect x="0" y="1600" width="1080" height="320" fill="#2b1d14"/>')
    return "".join(o)


def blink(x, y, on, t=0.0):
    """The flashing light at the hermitage."""
    if not on:
        return f'<circle cx="{x}" cy="{y}" r="10" fill="#495057"/>'
    return (f'<circle cx="{x}" cy="{y}" r="90" fill="{GOLD}" opacity=".25"/><circle cx="{x}" cy="{y}" r="40" fill="{GOLD}" '
            f'opacity=".6"/><circle cx="{x}" cy="{y}" r="18" fill="#fff"/>')


def morse_on(t, unit=0.22):
    """Is the light on at time t while flashing N-O-R-A (looped)?"""
    seq = []
    for ch in "NORA":
        for sym in MORSE[ch]:
            seq.append((True, 1 if sym == "." else 3)); seq.append((False, 1))
        seq.append((False, 2))
    total = sum(d for _, d in seq) * unit
    tt, acc = t % total, 0.0
    for on, d in seq:
        acc += d * unit
        if tt < acc:
            return on
    return False


# ---------------------------------------------------------------- drawings from cap. 5
def jacket(x, y, s=1.0, k=1.0, flip=False):
    """Grandpa's old brown leather jacket, worn over Nora's shirt (drawn on top of person())."""
    return (f'<g transform="translate({x},{y}) scale({-s if flip else s},{s})" opacity="{k:.2f}">'
            '<path d="M-118 0 L-150 230 L-60 240 L-40 40 Z" fill="#6b4226" stroke="#3d2b1f" stroke-width="6"/>'
            '<path d="M118 0 L150 230 L60 240 L40 40 Z" fill="#6b4226" stroke="#3d2b1f" stroke-width="6"/>'
            '<path d="M-118 0 L-40 -10 L-30 40 L-80 60 Z" fill="#8b5a2b"/><path d="M118 0 L40 -10 L30 40 L80 60 Z" fill="#8b5a2b"/>'
            '</g>')


def nora_j(x, y, s=1.0, **kw):
    """Nora wearing grandpa's jacket (cap. 5 detail that matters in the cliffhanger)."""
    flip = kw.get("flip", False)
    return nora(x, y, s, **kw) + jacket(x, y + 60 * s, s, flip=flip)


def bg_dawn_path():
    """Dawn on the mountain: pink sky, zig-zag path up to the hermitage, rocks and scrub."""
    random.seed(55)
    o = ['<defs><linearGradient id="dawn" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffafcc"/>'
         '<stop offset="1" stop-color="#ffd6a5"/></linearGradient></defs>',
         '<rect width="1080" height="1920" fill="url(#dawn)"/>',
         '<circle cx="220" cy="560" r="90" fill="#fff3b0" opacity=".9"/>',
         '<path d="M0 760 L300 520 L540 380 L800 540 L1080 720 L1080 1920 L0 1920 Z" fill="#6c584c"/>',
         '<path d="M0 1100 L400 900 L760 1000 L1080 900 L1080 1920 L0 1920 Z" fill="#a98467"/>',
         '<path d="M480 1920 Q760 1600 380 1380 Q160 1250 520 1050 Q760 900 560 470" stroke="#e9d8a6" '
         'stroke-width="40" fill="none" stroke-linecap="round" opacity=".85"/>']
    for _ in range(18):
        x, y = random.randint(0, 1080), random.randint(1000, 1880)
        o.append(f'<circle cx="{x}" cy="{y}" r="{random.randint(18, 40)}" fill="#606c38" opacity=".8"/>')
    o.append(hermitage(560, 470, 0.55))
    return "".join(o)


def bg_hermit_in():
    """Inside the hermitage: whitewashed stone, little arched window, wooden table, a corner turned radio shack."""
    o = ['<rect width="1080" height="1920" fill="#d6ccc2"/>',
         '<rect width="1080" height="1920" fill="#3d405b" opacity=".35"/>',
         '<path d="M440 260 L440 120 Q540 40 640 120 L640 260 Z" fill="#ffd6a5"/>',
         '<path d="M420 120 L660 120 L900 1500 L180 1500 Z" fill="#ffd6a5" opacity=".08"/>',
         '<rect x="0" y="1500" width="1080" height="420" fill="#8d6e63"/>']
    for x in range(0, 1080, 120):
        o.append(f'<line x1="{x}" y1="1500" x2="{x - 60}" y2="1920" stroke="#6d4c41" stroke-width="4"/>')
    return "".join(o)


def antennas(x, y, s=1.0, t=0.0):
    """Tangle of ham-radio antennas and cables on the wall, with a blinking red LED."""
    on = int(t * 2) % 2 == 0
    return (f'<g transform="translate({x},{y}) scale({s})">'
            '<line x1="-300" y1="0" x2="-300" y2="-420" stroke="#adb5bd" stroke-width="10"/>'
            + "".join(f'<line x1="-380" y1="{-400 + i * 60}" x2="-220" y2="{-400 + i * 60}" stroke="#adb5bd" stroke-width="8"/>'
                      for i in range(5))
            + '<line x1="250" y1="0" x2="320" y2="-460" stroke="#adb5bd" stroke-width="8"/>'
            '<path d="M-300 0 Q-100 120 60 20 Q200 -60 250 0" stroke="#212529" stroke-width="8" fill="none"/>'
            '<path d="M-300 -200 Q0 -120 250 -300" stroke="#e63946" stroke-width="6" fill="none"/>'
            f'<circle cx="320" cy="-470" r="16" fill="{RED if on else "#5c0f14"}"/></g>')


def transmitter(x, y, s=1.0, t=0.0):
    """Ham-radio transmitter on the table: metal box, VU meter, knobs, microphone on a stand."""
    nx = 40 * math.sin(t * 3)
    return (f'<g transform="translate({x},{y}) scale({s})">'
            '<rect x="-260" y="-160" width="520" height="220" rx="16" fill="#495057" stroke="#212529" stroke-width="8"/>'
            '<rect x="-220" y="-130" width="200" height="110" rx="10" fill="#f8f9fa"/>'
            '<path d="M-200 -40 Q-120 -120 -40 -40" stroke="#adb5bd" stroke-width="4" fill="none"/>'
            f'<line x1="-120" y1="-30" x2="{-120 + nx:.0f}" y2="-110" stroke="{RED}" stroke-width="5"/>'
            '<circle cx="60" cy="-60" r="34" fill="#212529"/><circle cx="160" cy="-60" r="34" fill="#212529"/>'
            f'<circle cx="220" cy="20" r="12" fill="{GOLD}"/>'
            '<line x1="320" y1="60" x2="320" y2="-160" stroke="#343a40" stroke-width="10"/>'
            '<rect x="290" y="-250" width="60" height="100" rx="30" fill="#212529"/>'
            '<rect x="-300" y="60" width="700" height="30" fill="#6f4e37"/></g>')


def cup(x, y, s=1.0, t=0.0, k=1.0):
    """Enamel cup of tea with rising steam (it's still hot)."""
    o = [f'<g transform="translate({x},{y}) scale({s})">']
    for i in range(3):
        dy = (t * 120 + i * 90) % 270
        o.append(f'<path d="M{-50 + i * 50} {-120 - dy:.0f} q30 -40 0 -80 q-30 -40 0 -80" stroke="#f8f9fa" '
                 f'stroke-width="12" fill="none" stroke-linecap="round" opacity="{k * (1 - dy / 270):.2f}"/>')
    o.append('<path d="M-110 -110 L110 -110 L90 90 Q0 120 -90 90 Z" fill="#f1faee" stroke="#1d3557" stroke-width="10"/>'
             '<path d="M110 -60 Q190 -50 170 20 Q150 70 95 50" stroke="#1d3557" stroke-width="16" fill="none"/>'
             '<ellipse cx="0" cy="-110" rx="110" ry="22" fill="#9c6644"/>'
             '<rect x="-110" y="-110" width="220" height="16" fill="#1d3557"/></g>')
    return "".join(o)


def photo_wall(k, t=0.0, n=9):
    """Wall covered in old b/w photos of the same boy (young Julián)."""
    o = []
    for i in range(n):
        kk = ease((k * n - i) / 1.0)
        if kk <= 0:
            continue
        x, y = 200 + (i % 3) * 340, 620 + (i // 3) * 420
        rot = (-8, 5, -3, 7, -6, 4, 6, -5, 3)[i]
        o.append(f'<g transform="translate({x},{y}) rotate({rot}) scale({0.55 * (0.7 + 0.3 * kk):.2f})" opacity="{kk:.2f}">'
                 '<rect x="-190" y="-240" width="380" height="460" fill="#f8f9fa" stroke="#adb5bd" stroke-width="4"/>'
                 '<rect x="-160" y="-210" width="320" height="320" fill="#6c757d"/>'
                 f'{person(0, -20, 0.42, skin="light", hair="short", haircol="#212529", shirt="#ced4da", pants="#495057", face=("joy", "smile")[i % 2])}'
                 f'<text x="0" y="170" font-family="DejaVu Sans" font-style="italic" font-size="44" fill="#343a40" '
                 f'text-anchor="middle">JULIÁN · {1960 + i}</text></g>')
    return "".join(o)


def doorway_shadow(k, t=0.0):
    """Long shadow of an old man with a shepherd's crook falling across the floor from the doorway."""
    return (f'<g opacity="{0.85 * k:.2f}">'
            '<path d="M0 1920 L0 900 L260 900 L260 1920 Z" fill="#fff3b0" opacity=".35"/>'
            f'<g transform="translate(130,{1900 - 40 * k:.0f}) skewX(-28) scale(1.5,{0.8 + 0.4 * k:.2f})">'
            '<ellipse cx="0" cy="-520" rx="60" ry="70" fill="#0b0b0f"/>'
            '<path d="M-90 -450 L90 -450 L120 0 L-120 0 Z" fill="#0b0b0f"/>'
            '<line x1="130" y1="0" x2="160" y2="-640" stroke="#0b0b0f" stroke-width="22"/>'
            '<path d="M160 -640 q50 -40 20 -90" stroke="#0b0b0f" stroke-width="22" fill="none"/></g></g>')


def footsteps(t, k=1.0):
    """Creaking footstep marks appearing one by one."""
    o = []
    for i in range(4):
        if t * 2.2 > i:
            x, y = 220 + (i % 2) * 90, 1840 - i * 120
            o.append(f'<ellipse cx="{x}" cy="{y}" rx="40" ry="22" fill="#3d2b1f" opacity="{0.7 * k:.2f}"/>')
    return "".join(o)




# ---------------------------------------------------------------- new drawings (cap. 6)
TOMAS = dict(skin="light", hair="buzz", haircol="#dee2e6", shirt="#606c38", pants="#3d2b1f", shoes="#111")


def tomas(x, y, s=1.0, crook=True, **kw):
    """Tomás: old shepherd, grey stubble hair, long white beard, green-olive jersey, wooden crook."""
    flip = kw.get("flip", False)
    tr = f'translate({x},{y}) scale({-s if flip else s},{s})'
    beard = (f'<g transform="{tr}"><path d="M-80 -30 Q-90 90 0 140 Q90 90 80 -30 Q40 10 0 0 Q-40 10 -80 -30 Z" '
             'fill="#f1f3f5" stroke="#ced4da" stroke-width="4"/>'
             '<path d="M-50 -40 Q0 -70 50 -40 Q25 -25 0 -35 Q-25 -25 -50 -40 Z" fill="#f8f9fa"/>')
    if crook:
        beard += ('<line x1="190" y1="330" x2="200" y2="-260" stroke="#8b5a2b" stroke-width="22" stroke-linecap="round"/>'
                  '<path d="M200 -260 q10 -90 -70 -80" stroke="#8b5a2b" stroke-width="22" fill="none" stroke-linecap="round"/>')
    beard += '</g>'
    return person(x, y, s, **{**TOMAS, **kw}) + beard


def bg_sepia():
    """Sepia flashback: Somonte street in 1969, stone houses and the bell tower behind."""
    return ('<rect width="1080" height="1920" fill="#e6ccb2"/>'
            '<rect x="0" y="1400" width="1080" height="520" fill="#b08968"/>'
            '<rect x="40" y="820" width="300" height="580" fill="#ddb892" stroke="#7f5539" stroke-width="6"/>'
            '<rect x="740" y="760" width="300" height="640" fill="#ddb892" stroke="#7f5539" stroke-width="6"/>'
            '<rect x="120" y="950" width="90" height="110" fill="#7f5539"/><rect x="820" y="900" width="90" height="110" fill="#7f5539"/>'
            + tower(540, 1300, 0.9, col="#b08968")
            + '<rect width="1080" height="1920" fill="#7f5539" opacity=".15"/>'
            '<rect x="0" y="0" width="1080" height="1920" fill="none" stroke="#3d2b1f" stroke-width="40" opacity=".4"/>')


def bg_storm(seed=9):
    """Storm over the reservoir: black-violet clouds, the drowned tower, water level rising."""
    random.seed(seed)
    o = ['<rect width="1080" height="1920" fill="#14111f"/>']
    for _ in range(14):
        o.append(f'<ellipse cx="{random.randint(-100, 1180)}" cy="{random.randint(80, 600)}" rx="{random.randint(160, 300)}" '
                 f'ry="{random.randint(70, 130)}" fill="#2b2d42" opacity=".9"/>')
    o.append('<path d="M0 1000 L200 760 L380 900 L560 700 L760 880 L920 760 L1080 950 L1080 1200 L0 1200 Z" fill="#1b1b2f"/>')
    return "".join(o)


def rain(t, k=1.0, seed=3):
    random.seed(seed)
    o = []
    for _ in range(70):
        x0, y0, v = random.randint(-200, 1080), random.randint(0, 1920), random.randint(1400, 2200)
        y = (y0 + t * v) % 2000 - 80
        x = x0 + (y + 80) * 0.18
        o.append(f'<line x1="{x:.0f}" y1="{y:.0f}" x2="{x - 14:.0f}" y2="{y - 70:.0f}" stroke="#a8dadc" stroke-width="4" '
                 f'opacity="{0.55 * k:.2f}"/>')
    return "".join(o)


def lightning(t, every=1.7, x=760):
    """Short white flash + bolt every `every` seconds."""
    ph = t % every
    if ph > 0.18:
        return ""
    a = 1 - ph / 0.18
    return (f'<rect width="1080" height="1920" fill="#fff" opacity="{0.45 * a:.2f}"/>'
            f'<path d="M{x} 120 L{x - 70} 420 L{x + 10} 420 L{x - 90} 780" stroke="#fff" stroke-width="14" fill="none" '
            f'stroke-linejoin="round" opacity="{a:.2f}"/>')


def kids_fight(k, t=0.0):
    """Flashback 1969: two boys (Julián and Tomás) shouting at each other, angry squiggles, no contact."""
    sh = 6 * math.sin(t * 20) * k
    o = [person(330 + sh, 1500, 0.55, skin="light", hair="short", haircol="#3d2b1f", shirt="#ced4da", pants="#6c584c",
                face="shock", hands=((-160, 60), (210, -60))),
         person(750 - sh, 1500, 0.55, skin="light", hair="buzz", haircol="#3d2b1f", shirt="#adb5bd", pants="#6c584c",
                face="sad", flip=True, hands=((-160, 60), (210, -60)))]
    for i in range(3):
        o.append(f'<path d="M{470 + i * 40} {1300 - i * 30} l20 -30 l20 30 l20 -30" stroke="{RED}" stroke-width="8" '
                 f'fill="none" opacity="{k:.2f}"/>')
    o.append(f'<text x="330" y="1880" font-family="DejaVu Sans" font-style="italic" font-size="44" fill="#3d2b1f" '
             f'text-anchor="middle">Julián</text><text x="750" y="1880" font-family="DejaVu Sans" font-style="italic" '
             f'font-size="44" fill="#3d2b1f" text-anchor="middle">Tomás</text>')
    return "".join(o)



# ---------------------------------------------------------------- new drawings (cap. 7)
def boat(x, y, s=1.0, t=0.0, oars=True):
    """Old wooden rowing boat with Julián (front) and Tomás (back) rowing together; hull hides their legs."""
    rock = 4 * math.sin(t * 2.5)
    o = [f'<g transform="translate({x},{y}) rotate({rock:.1f})">',
         julian(-130, -60, 0.42 * s, face="sad", hands=((-170, 120), (190, 140))),
         tomas(150, -60, 0.42 * s, crook=False, face="sad", flip=True, hands=((-170, 120), (190, 140)))]
    if oars:
        sw = 30 * math.sin(t * 4)
        for ox in (-250, 250):
            o.append(f'<line x1="{ox * 0.5:.0f}" y1="0" x2="{ox * 1.3:.0f}" y2="{120 + sw:.0f}" stroke="#8b5a2b" '
                     f'stroke-width="14" stroke-linecap="round"/>'
                     f'<ellipse cx="{ox * 1.3:.0f}" cy="{125 + sw:.0f}" rx="40" ry="16" fill="#8b5a2b"/>')
    o.append(f'<path d="M{-300 * s:.0f} -10 L{300 * s:.0f} -10 Q{260 * s:.0f} 110 {150 * s:.0f} 120 '
             f'L{-150 * s:.0f} 120 Q{-260 * s:.0f} 110 {-300 * s:.0f} -10 Z" fill="#6f4e37" stroke="#3d2b1f" stroke-width="8"/>'
             f'<line x1="{-280 * s:.0f}" y1="30" x2="{280 * s:.0f}" y2="30" stroke="#3d2b1f" stroke-width="5"/>'
             f'<text x="0" y="95" {FONT} font-size="34" fill="#e9d8a6" text-anchor="middle">SOMONTE</text></g>')
    return "".join(o)


def bell(x, y, s=1.0, swing=0.0, glow=0.0):
    """Hidden bronze bell, a little green with age, swinging on its yoke."""
    return (f'<g transform="translate({x},{y}) scale({s})">'
            f'<circle cx="0" cy="40" r="260" fill="{GOLD}" opacity="{0.25 * glow:.2f}"/>'
            '<rect x="-150" y="-200" width="300" height="34" rx="10" fill="#5c4033"/>'
            f'<g transform="rotate({swing:.1f} 0 -170)">'
            '<path d="M-40 -170 Q-120 -160 -130 40 L-170 150 L170 150 L130 40 Q120 -160 40 -170 Z" fill="#b8860b" '
            'stroke="#6b4f1d" stroke-width="8"/>'
            '<path d="M-110 20 Q0 40 110 20" stroke="#6b4f1d" stroke-width="8" fill="none"/>'
            '<path d="M-120 100 Q-60 60 -20 110" stroke="#52796f" stroke-width="10" fill="none" opacity=".7"/>'
            '<circle cx="0" cy="175" r="26" fill="#6b4f1d"/>'
            f'<text x="0" y="90" {FONT} font-size="34" fill="#6b4f1d" text-anchor="middle">1969</text></g></g>')


def bg_calm():
    """Morning after the storm: clear pink-gold sky, full reservoir, only the cross of the tower peeking out."""
    o = ['<defs><linearGradient id="calm" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffcad4"/>'
         '<stop offset="1" stop-color="#ffe5b4"/></linearGradient></defs>',
         '<rect width="1080" height="1920" fill="url(#calm)"/>',
         '<circle cx="540" cy="980" r="150" fill="#fff3b0" opacity=".9"/>',
         '<path d="M0 1000 L200 760 L380 900 L560 700 L760 880 L920 760 L1080 950 L1080 1100 L0 1100 Z" fill="#6c584c"/>',
         '<rect x="0" y="1060" width="1080" height="860" fill="#457b9d"/>',
         '<rect x="534" y="1000" width="12" height="70" fill="#3d3d3d"/><rect x="514" y="1016" width="52" height="10" fill="#3d3d3d"/>',
         '<path d="M380 1100 L700 1100" stroke="#fff3b0" stroke-width="8" opacity=".6"/>',
         '<path d="M300 1160 L780 1160" stroke="#fff3b0" stroke-width="6" opacity=".4"/>',
         '<path d="M0 1500 Q300 1440 540 1500 Q800 1560 1080 1480 L1080 1920 L0 1920 Z" fill="#a98467"/>']
    return "".join(o)


def bg_flooded_night(seed=21):
    """Night after it all: calm full reservoir under stars; the tower gone, only the cross."""
    random.seed(seed)
    o = ['<rect width="1080" height="1920" fill="#03071e"/>']
    for _ in range(70):
        o.append(f'<circle cx="{random.randint(0, 1080)}" cy="{random.randint(0, 950)}" r="{random.choice((2, 3))}" '
                 f'fill="#fff" opacity=".75"/>')
    o.append('<circle cx="820" cy="300" r="70" fill="#f1faee"/>'
             '<path d="M0 1000 L200 760 L380 900 L560 700 L760 880 L920 760 L1080 950 L1080 1100 L0 1100 Z" fill="#1b263b"/>'
             '<rect x="0" y="1060" width="1080" height="860" fill="#1d3557"/>'
             '<path d="M760 1080 L880 1080 M740 1130 L900 1130 M780 1180 L860 1180" stroke="#f1faee" stroke-width="5" opacity=".5"/>'
             '<rect x="534" y="1000" width="12" height="70" fill="#adb5bd"/><rect x="514" y="1016" width="52" height="10" fill="#adb5bd"/>')
    return "".join(o)


# ---------------------------------------------------------------- scenes
def s0(t, a, W, D):  # hook: Dani in the tower, water rising
    p = min(1.0, t / max(D, 0.1))
    lvl = 1500 - 260 * ease(p)
    return (tower(540, 1500, 0.95) + dani(540, 1085, 0.14, face="shock")
            + water_line(lvl, t, col="#1d3557", amp=18) + rain(t) + lightning(t, 1.6)
            + text_pop("DANI SIGUE", 540, 580, ease(t / 0.25), size=120, fill="#fff")
            + text_pop("DENTRO", 540, 730, ease((t - 0.3) / 0.25), size=150, fill=RED))


def s1(t, a, W, D):  # Julián and Tomás face each other on the shore
    tc = wt(W, "cincuenta", D * 0.6)
    o = [water_line(1560, t, col="#1d3557", amp=14), rain(t, 0.7),
         julian(300, 1450, 0.55, face="shock"), tomas(790, 1450, 0.55, face="sad", flip=True)]
    if t >= tc:
        o.append(text_pop("50 AÑOS", 540, 620, ease((t - tc) / 0.3), size=150, fill=AMBER))
    return "".join(o)


def s2(t, a, W, D):  # rowing together through the storm
    return (water_line(1300, t, col="#1d3557", amp=26) + boat(540, 1340, 1.0, t) + rain(t) + lightning(t, 2.1, x=300)
            + text_pop("REMAN JUNTOS", 540, 600, ease(t / 0.3), size=110, fill=TEAL))


def s3(t, a, W, D):  # Dani hugging the hidden bell up in the arch
    tc = wt(W, "campana", D * 0.6)
    k = ease((t - tc) / 0.4) if t >= tc else 0.0
    return (bell(540, 900, 1.3, swing=3 * math.sin(t * 2), glow=k)
            + dani(780, 1520, 0.42, face="joy", hands=((-200, -120), (-60, -160)))
            + (text_pop("¡LA CAMPANA!", 540, 1780, k, size=110, fill=GOLD) if k else ""))


def s4(t, a, W, D):  # both ring the bell at once
    tv = wt(W, "vez", D * 0.75)
    k = ease((t - tv) / 0.3) if t >= tv else 0.0
    sw = 18 * math.sin(t * 6) * k
    o = [bell(540, 760, 1.0, swing=sw, glow=k)]
    if k:
        o.append(bell_rings(540, 800, t, k))
    o += [water_line(1500, t, col="#1d3557", amp=14), boat(540, 1520, 1.0, t, oars=False),
          dani(540, 1420, 0.22, face="joy")]
    if k:
        o.append(text_pop("A LA VEZ", 540, 360, k, size=140, fill=GOLD))
    return "".join(o)


def s5(t, a, W, D):  # forgiveness, the key
    tq = wt(W, "Quédatela", D * 0.5)
    o = [julian(320, 1560, 0.5, face="smile" if t >= tq else "sad"),
         tomas(780, 1560, 0.5, face="joy" if t >= tq else "sad", flip=True, crook=False),
         key(540, 1250, 0.8, rot=-10 + 6 * math.sin(t * 2))]
    o.append(text_pop("PERDÓN", 540, 620, ease(t / 0.3), size=140, fill=GOLD))
    if t >= tq:
        o.append(text_pop("«VUELVE A CASA»", 540, 790, ease((t - tq) / 0.3), size=84, fill="#fff"))
    return "".join(o)


def s6(t, a, W, D):  # the radio turns on again: Radio Peñavera
    tp = wt(W, "Peñavera", D * 0.55)
    on = t >= tp
    o = [radio(540, 1300, 1.4, on=1.0 if on else 0.0, t=t)]
    if on:
        o.append(waves(600, 1240, t, 1.0))
        o.append(clock(540, 1700, "00:00", 1.0, 0.9))
        o.append(text_pop("RADIO PEÑAVERA", 540, 560, ease((t - tp) / 0.3), size=92, fill=AMBER))
        o.append(text_pop("¿HAY ALGUIEN?", 540, 720, ease((t - tp - 0.8) / 0.3), size=104, fill=RED))
    else:
        o.append(text_pop("LA TORRE SE HUNDE", 540, 600, ease(t / 0.3), size=80, fill=CYAN))
    return "".join(o)


def s7(t, a, W, D):  # end card + new series + question
    k = ease(t / 0.5)
    return (text_pop("FIN", 540, 760, k, size=200, fill=GOLD)
            + text_pop("ESTA NOCHE:", 540, 900, ease((t - 0.6) / 0.3), size=70, fill="#fff")
            + text_pop("SERIE NUEVA", 540, 1020, ease((t - 0.9) / 0.3), size=100, fill=PINK)
            + text_pop("¿QUIÉN HABLA? COMENTA", 540, 1400, ease((t - 1.6) / 0.3), size=64, fill=AMBER))


SCENES = [
    dict(bg=bg_storm(), fn=s0, h="Gran final"),
    dict(bg=bg_storm(seed=14), fn=s1, h="Julián y Tomás"),
    dict(bg=bg_storm(seed=16), fn=s2, h="La barca"),
    dict(bg=bg_up(), fn=s3, h="Dani"),
    dict(bg=bg_storm(seed=18), fn=s4, h="La campana"),
    dict(bg=bg_calm(), fn=s5, h="Perdón"),
    dict(bg=bg_bedroom(), fn=s6, h="Medianoche"),
    dict(bg=bg_flooded_night(), fn=s7, h="Radio Somonte", sub="Esta noche: «El último tren de Nochebuena»"),
]

META = dict(
    title="Radio Somonte 7 (FINAL): la campana que no existía",
    thumb="EL FINAL",
    description="Radio Somonte, capítulo 7 y GRAN FINAL: Dani sigue en la torre y el embalse sube. Julián y Tomás, "
                "sin hablarse desde 1969, reman juntos en la tormenta, encuentran la campana escondida… y se perdonan. "
                "Pero a medianoche la radio vuelve a encenderse. Historia original de misterio por capítulos. "
                "#shorts #misterio #historias #finaldeserie",
    tags=["radio somonte", "misterio", "historias", "historia de misterio", "suspense", "serie", "capítulo 7",
          "gran final", "pueblo sumergido", "campana", "amistad", "perdón", "historias cortas", "ficción", "shorts"],
    pinned="¿Quién crees que habla en «Radio Peñavera»? ¿Y tú le habrías perdonado? Te leo en comentarios. "
           "Esta noche empieza «El último tren de Nochebuena»: sígueme para no perderte el capítulo 1.",
    related="Radio Somonte 6: el amigo AHOGADO en 1969 estaba vivo (0020-radio-somonte-cap6)",
    made_for_kids=False,
)

facts = [
    ("Ficción original: personajes, lugares (Somonte, Peñavera, ermita de San Ciriaco) inventados; sin personas ni "
     "casos reales", "—", "no requiere verificación de datos"),
]
