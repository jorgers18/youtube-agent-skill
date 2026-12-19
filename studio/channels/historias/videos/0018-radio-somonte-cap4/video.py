"""RADIO SOMONTE · CAPÍTULO 4 — "El código".

Serie original de ficción (ficha: studio/channels/historias/series/radio-somonte.md). Resumen rapidísimo del cap. 3
(la voz es de Tomás, que se quedó en Somonte cuando llegó el agua); el abuelo se encierra; a medianoche la radio solo
dice números; Dani los descifra: coordenadas de la ermita abandonada de San Ciriaco, en el monte. Cliffhanger: una luz
parpadea allí arriba en morse: N-O-R-A. Misterio sin violencia.

Ganchos candidatos (CRECIMIENTO.md §1):
  1. "Esa voz era de alguien desaparecido en 1969."      <- elegido ("esto no debería existir", 8 palabras)
  2. "La radio ya no hablaba. Solo decía números."
  3. "Una luz en el monte deletreó su nombre."

Helpers del cap. 2/3 copiados para que el archivo sea autónomo; dibujos nuevos: puerta cerrada, cuaderno de Dani,
mapa del monte con la ermita, ventana nocturna con la luz y el morse.
"""
import math
import random
from art import person
from core import ease, wt

TAG = "CAPÍTULO 4"

LINES = [
    "Esa voz era de alguien desaparecido en 1969.",
    "Tomás, el mejor amigo del abuelo. El abuelo se encerró en su cuarto y no quiso hablar más.",
    "A medianoche, la radio no dijo ni una palabra. Solo números: cuarenta y dos, doce, tres, cincuenta y ocho.",
    "Dani los apuntó todos en su cuaderno. No es un código secreto, susurró. Son coordenadas.",
    "En el mapa marcaban un punto del monte: la ermita de San Ciriaco, abandonada desde hace años.",
    "Nora se asomó a la ventana. Allí arriba, en la oscuridad, una luz empezó a parpadear.",
    "Larga, corta. Larga, larga, larga. Dani tradujo el morse letra a letra: N, O, R, A.",
    "Continuará... ¡Sígueme para el capítulo cinco! ¿Tú subirías a la ermita? Comenta.",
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


# ---------------------------------------------------------------- scenes
def s0(t, a, W, D):  # hook: the old photo of Tomás + radio static
    k = ease(t / 0.25)
    return (photo(540, 1050, 1.25, k) + waves(200, 1050, t, 0.5)
            + text_pop("DESAPARECIDO", 540, 600, k, size=120, fill=RED)
            + text_pop("EN 1969", 540, 1600, ease((t - 0.5) / 0.3), size=130, fill="#fff"))


def s1(t, a, W, D):  # Julián shuts himself in; Nora at the door
    tc = wt(W, "encerró", D * 0.5)
    o = [door(620, 1040, 1.0, light=ease((t - tc) / 0.4) if t >= tc else 0.0)]
    o.append(nora(220, 1500, 0.5, face="sad", hands=((-140, 150), (230, -120))))
    o.append(text_pop("TOMÁS", 540, 560, ease(t / 0.3), size=110, fill=AMBER))
    if t >= tc:
        o.append(text_pop("PUERTA CERRADA", 620, 1720, ease((t - tc) / 0.3), size=70, fill="#fff"))
    return "".join(o)


def s2(t, a, W, D):  # midnight: only numbers on the dial
    nums = [("42", "cuarenta"), ("12", "doce"), ("3", "tres"), ("58", "cincuenta")]
    o = [clock(540, 560, "00:00", ease(t / 0.3), 0.8), radio(540, 1400, 1.1, on=1.0, t=t), waves(540, 1400, t, 0.8)]
    for i, (n, w) in enumerate(nums):
        tw = wt(W, w, D * (0.35 + 0.15 * i))
        if t >= tw:
            o.append(text_pop(n, 200 + i * 230, 860 + (i % 2) * 60, ease((t - tw) / 0.25), size=140, fill=AMBER))
    return "".join(o)


def s3(t, a, W, D):  # Dani's notebook: they're coordinates
    tc = wt(W, "coordenadas", D * 0.85)
    o = [notebook(540, 980, 1.0, n=4, k=ease(t / 0.3))]
    o.append(dani(820, 1640, 0.45, face="joy" if t >= tc else "smile", hands=((-160, -80), (170, 60))))
    o.append(nora(260, 1660, 0.42, face="shock" if t >= tc else "smile"))
    if t >= tc:
        o.append(text_pop("¡COORDENADAS!", 540, 560, ease((t - tc) / 0.3), size=110, fill=TEAL))
    return "".join(o)


def s4(t, a, W, D):  # the map: a point on the hill — the hermitage of San Ciriaco
    te = wt(W, "ermita", D * 0.55)
    p = ease(t / 1.2)
    o = [f'<g opacity="{p:.2f}">{hermitage(700, 700, 0.6)}</g>']
    o.append(f'<g transform="translate(700,{640 - 60 * (1 - p):.0f})"><path d="M0 0 C-50 -60 -50 -130 0 -130 '
             f'C50 -130 50 -60 0 0 Z" fill="{RED}"/><circle cx="0" cy="-88" r="20" fill="#fff"/></g>')
    if t >= te:
        k = ease((t - te) / 0.3)
        o.append(text_pop("ERMITA DE", 540, 980, k, size=90, fill="#3d2b1f"))
        o.append(text_pop("SAN CIRIACO", 540, 1100, k, size=110, fill=RED))
        o.append(text_pop("ABANDONADA", 540, 1240, ease((t - te - 0.5) / 0.3), size=70, fill="#fff"))
    return "".join(o)


def s5(t, a, W, D):  # from the window: a light starts blinking up there
    tl = wt(W, "luz", D * 0.7)
    o = [blink(540, 470, t >= tl and int(t * 3) % 2 == 0)]
    o.append(nora(380, 1700, 0.5, face="shock" if t >= tl else "smile", flip=True))
    o.append(dani(720, 1720, 0.45, face="shock" if t >= tl else "smile"))
    if t >= tl:
        o.append(text_pop("UNA LUZ", 540, 1150, ease((t - tl) / 0.3), size=120, fill=GOLD))
    return "".join(o)


def s6(t, a, W, D):  # Morse: N-O-R-A letter by letter
    o = [blink(540, 470, morse_on(t))]
    for i, ch in enumerate("NORA"):
        tw = wt(W, "morse", D * 0.5) + 0.6 + 0.55 * i
        x = 180 + i * 240
        o.append(f'<text x="{x}" y="1060" font-family="DejaVu Sans Mono" font-weight="bold" font-size="60" fill="#adb5bd" '
                 f'text-anchor="middle">{" ".join("·" if c == "." else "—" for c in MORSE[ch])}</text>')
        if t >= tw:
            o.append(text_pop(ch, x, 1260, ease((t - tw) / 0.25), size=200, fill=PINK))
    o.append(dani(540, 1720, 0.42, face="shock"))
    return "".join(o)


def s7(t, a, W, D):  # CTA + comment question
    k = ease(t / 0.5)
    return (blink(540, 470, morse_on(t))
            + text_pop("¿SUBIRÍAS?", 540, 1050, k, size=130, fill=AMBER)
            + text_pop("CONTINUARÁ...", 540, 1350, k, size=96, fill=PINK)
            + text_pop("COMENTA", 540, 1480, ease((t - 1.0) / 0.3), size=70, fill="#fff"))


SCENES = [
    dict(bg=bg_static(seed=21), fn=s0, h="Desaparecido"),
    dict(bg=bg_bedroom(), fn=s1, h="El abuelo calla"),
    dict(bg=bg_dial(), fn=s2, h="Medianoche"),
    dict(bg=bg_bedroom(), fn=s3, h="Coordenadas"),
    dict(bg=bg_map(), fn=s4, h="San Ciriaco"),
    dict(bg=bg_window_night(), fn=s5, h="Una luz"),
    dict(bg=bg_window_night(), fn=s6, h="Morse"),
    dict(bg=bg_window_night(), fn=s7, h="Radio Somonte", sub="Capítulo 5, muy pronto"),
]

META = dict(
    title="Radio Somonte 4: una luz en el monte dijo su NOMBRE",
    thumb="N · O · R · A",
    description="Radio Somonte, capítulo 4: la radio del pueblo sumergido ya no habla, solo dice números. Dani descubre "
                "que son coordenadas: la ermita abandonada de San Ciriaco, en el monte. Esa noche, allí arriba, una luz "
                "parpadea en morse… y deletrea el nombre de Nora. Historia original de misterio por capítulos. "
                "#shorts #misterio #historias #suspense",
    tags=["radio somonte", "misterio", "historias", "historia de misterio", "suspense", "serie", "capítulo 4",
          "código morse", "coordenadas", "ermita", "pueblo sumergido", "historias cortas", "ficción", "shorts"],
    pinned="¿Tú subirías a la ermita de noche, o te quedarías en casa? Te leo en comentarios. Mañana, capítulo 5: "
           "«La ermita». Sígueme para no perdértelo.",
    related="Radio Somonte 3: la voz de un amigo DESAPARECIDO (0017-radio-somonte-cap3)",
    made_for_kids=False,
)

facts = [
    ("Ficción original: personajes, lugares (Somonte, Peñavera, ermita de San Ciriaco) y coordenadas inventados; sin "
     "personas ni casos reales", "—", "no requiere verificación de datos"),
    ("Morse: N = —·, O = ———, R = ·—·, A = ·—", "Código morse internacional", "correcto"),
]
