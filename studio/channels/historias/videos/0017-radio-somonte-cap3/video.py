"""RADIO SOMONTE · CAPÍTULO 3 — "El abuelo".

Serie original de ficción (ficha: studio/channels/historias/series/radio-somonte.md). Resumen rapidísimo del cap. 2
(la torre sin campana suena); Nora y Dani vuelven con la llave; el abuelo Julián la reconoce: es la de su casa de
Somonte y la enterró él en 1969. A medianoche la radio le habla a él. Cliffhanger: "esa voz es de Tomás... y Tomás se
quedó en el pueblo cuando llegó el agua". Misterio sin violencia.

Ganchos candidatos (CRECIMIENTO.md §1):
  1. "Una torre sin campana acababa de sonar."            <- elegido (contradicción, 7 palabras, enlaza con el cap. 2)
  2. "Su abuelo vio la llave y se quedó blanco."
  3. "Esa llave llevaba enterrada desde 1969."

Helpers del cap. 2 copiados para que el archivo sea autónomo; dibujos nuevos: Julián (abuelo), cocina de noche,
flashback sepia de 1969 (llave enterrada, pueblo bajo el agua) y la foto de Tomás.
"""
import math
import random
from art import person
from core import ease, wt

TAG = "CAPÍTULO 3"

LINES = [
    "Una torre sin campana acababa de sonar.",
    "Nora y Dani huyeron por el barro, con la llave oxidada bien apretada en la mano.",
    "En la cocina, el abuelo Julián vio la llave... y se quedó blanco.",
    "Es la llave de mi casa de Somonte. La enterré yo mismo, en 1969.",
    "A medianoche, la radio se encendió otra vez. Pero ahora no buscaba a Nora: Julián, ¿has encontrado la llave?",
    "Al abuelo le temblaron las manos. Esa voz es de Tomás, mi mejor amigo. Pero no puede ser. Tomás se quedó en el pueblo cuando llegó el agua.",
    "Continuará... ¡Sígueme para el capítulo cuatro! ¿Quién crees que habla por la radio? Comenta.",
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


def julian(x, y, s=1.0, **kw):
    """Grandpa Julián: white hair, brown waistcoat over a pale shirt, white moustache."""
    tr = f'translate({x},{y}) scale({-s if kw.get("flip") else s},{s})'
    extra = (f'<g transform="{tr}"><path d="M-60 120 L-20 120 L0 260 L20 120 L60 120 L40 300 L-40 300 Z" fill="#e9ecef"/>'
             '<path d="M-55 -62 Q0 -92 55 -62 Q30 -48 0 -60 Q-30 -48 -55 -62 Z" fill="#f1f3f5"/></g>')
    return person(x, y, s, **{**JULIAN, **kw}) + extra


def bg_kitchen():
    """Grandpa's kitchen at night: tiled wall, hanging lamp, wooden table."""
    o = ['<rect width="1080" height="1920" fill="#2b2d42"/>']
    for r in range(10):
        for c in range(9):
            o.append(f'<rect x="{c * 120 + 4}" y="{700 + r * 80}" width="112" height="72" fill="#3d405b" opacity=".7"/>')
    o.append('<line x1="540" y1="0" x2="540" y2="260" stroke="#111" stroke-width="6"/>'
             '<path d="M440 330 L640 330 L590 260 L490 260 Z" fill="#ffd166"/>'
             '<path d="M440 330 L640 330 L900 1500 L180 1500 Z" fill="#ffd166" opacity=".08"/>'
             '<rect x="0" y="1500" width="1080" height="420" fill="#3a2a1e"/>'
             '<rect x="140" y="1440" width="800" height="50" rx="10" fill="#8b5e3c"/>'
             '<rect x="190" y="1490" width="40" height="430" fill="#6f4e37"/><rect x="850" y="1490" width="40" height="430" fill="#6f4e37"/>')
    return "".join(o)


def bg_sepia():
    """1969 flashback: sepia village street with the church tower, old-photo frame."""
    o = ['<rect width="1080" height="1920" fill="#e9d8a6"/>',
         '<rect x="40" y="40" width="1000" height="1840" fill="none" stroke="#7f5539" stroke-width="16"/>']
    for i, x in enumerate((80, 300, 760)):
        o.append(f'<rect x="{x}" y="{900 + (i % 2) * 60}" width="220" height="{520 - (i % 2) * 60}" fill="#cbb07a" '
                 f'stroke="#7f5539" stroke-width="6"/><path d="M{x - 20} {900 + (i % 2) * 60} L{x + 110} {800 + (i % 2) * 60} '
                 f'L{x + 240} {900 + (i % 2) * 60} Z" fill="#a47148"/>'
                 f'<rect x="{x + 80}" y="{1300}" width="60" height="120" fill="#7f5539"/>')
    o.append(tower(620, 1300, 0.75, col="#b08968"))
    o.append('<rect x="40" y="1420" width="1000" height="460" fill="#c2a878"/>')
    return "".join(o)


def photo(x, y, s=1.0, k=1.0, label="TOMÁS"):
    """Old b/w photo of a smiling boy (Tomás), slightly tilted."""
    return (f'<g transform="translate({x},{y}) rotate(-6) scale({s})" opacity="{k:.2f}">'
            '<rect x="-190" y="-240" width="380" height="460" fill="#f8f9fa" stroke="#adb5bd" stroke-width="4"/>'
            '<rect x="-160" y="-210" width="320" height="320" fill="#6c757d"/>'
            f'<g opacity=".9">{person(0, -20, 0.42, skin="light", hair="buzz", haircol="#212529", shirt="#adb5bd", pants="#495057", face="joy")}</g>'
            f'<text x="0" y="180" font-family="DejaVu Sans" font-style="italic" font-size="46" fill="#343a40" '
            f'text-anchor="middle">{label}, 1968</text></g>')


# ---------------------------------------------------------------- scenes
def s0(t, a, W, D):  # hook: looking up the empty arch, the bell toll
    k = ease(t / 0.25)
    return (bell_rings(540, 380, t, k) + text_pop("SIN CAMPANA", 540, 900, k, size=120, fill="#fff")
            + text_pop("...Y SONÓ", 540, 1060, ease((t - 0.6) / 0.3), size=140, fill=GOLD)
            + dani(540, 1700, 0.4, face="shock"))


def s1(t, a, W, D):  # running back across the mud at dusk, key in hand
    p = ease(t / max(1.0, D * 0.9))
    o = [tower(860, 1100, 0.5, water=0.05), water_line(1110, t, amp=6, depth=80)]
    x = 700 - 380 * p
    o.append(nora(x, 1500 + 60 * p, 0.45 + 0.1 * p, face="shock", flip=True, tilt=-6, hands=((-170, -40), (170, 60))))
    o.append(dani(x + 190, 1530 + 60 * p, 0.4 + 0.08 * p, face="shock", flip=True, tilt=-6))
    o.append(key(x - 120, 1460 + 60 * p, 0.35, rot=20 + 8 * math.sin(t * 9)))
    o.append(text_pop("LA LLAVE", 540, 600, ease(t / 0.3), size=110, fill=GOLD))
    return "".join(o)


def s2(t, a, W, D):  # kitchen: Julián sees the key and turns pale
    tb = wt(W, "blanco", D * 0.8)
    o = [key(540, 1400, 0.7, rot=-8)]
    if t >= tb:
        o.append(sparkle(600, 1380, t, ease((t - tb) / 0.3)))
    o.append(nora(220, 1580, 0.45, face="smile", hands=((-150, 150), (190, -20))))
    o.append(julian(800, 1560, 0.55, face="shock" if t >= tb else "smile",
                    hands=((-150, -80), (150, -80)) if t >= tb else None))
    o.append(text_pop("EL ABUELO", 540, 560, ease(t / 0.3), size=110, fill="#fff"))
    if t >= tb:
        o.append(text_pop("SE QUEDÓ BLANCO", 540, 700, ease((t - tb) / 0.3), size=80, fill=RED))
    return "".join(o)


def s3(t, a, W, D):  # sepia flashback: the key buried in 1969
    ty = wt(W, "1969", D * 0.75)
    o = [text_pop("MI CASA DE SOMONTE", 540, 560, ease(t / 0.3), size=70, fill="#7f5539")]
    o.append('<ellipse cx="540" cy="1640" rx="200" ry="60" fill="#7f5539"/>')
    o.append(key(540, 1620 - 80 * (1 - ease(t / 1.5)), 0.6, rot=6))
    o.append(person(260, 1560, 0.45, skin="light", hair="short", haircol="#3b2416", shirt="#6c584c", pants="#495057",
                    face="sad", hands=((120, 160), (190, 180))))
    if t >= ty:
        o.append(text_pop("1969", 540, 800, ease((t - ty) / 0.3), size=220, fill=RED))
    return "".join(o)


def s4(t, a, W, D):  # midnight: the radio asks for Julián
    tj = wt(W, "Julián", D * 0.55)
    o = [clock(540, 560, "00:00", ease(t / 0.3), 0.8), radio(540, 1300, 1.0, on=1.0, t=t), waves(540, 1300, t, 0.9)]
    o.append(julian(870, 1640, 0.4, face="shock" if t >= tj else "smile"))
    o.append(nora(210, 1660, 0.38, face="shock"))
    if t >= tj:
        o.append(text_pop("JULIÁN,", 540, 760, ease((t - tj) / 0.3), size=110, fill=AMBER))
        o.append(text_pop("¿HAS ENCONTRADO LA LLAVE?", 540, 870, ease((t - tj - 0.3) / 0.3), size=58, fill="#fff"))
    return "".join(o)


def s5(t, a, W, D):  # the voice is Tomás... who stayed under the water
    tt, tn, ta = wt(W, "Tomás", D * 0.2), wt(W, "puede", D * 0.5), wt(W, "agua", D * 0.85)
    o = []
    if t >= ta:  # the water floods the old photo
        o.append(water_line(1900 - 1300 * ease((t - ta) / 1.2), t, col="#1d3557", amp=14))
    o.insert(0, photo(540, 940, 1.1, ease((t - tt) / 0.4) if t >= tt else 0.0))
    o.append(julian(540, 1650, 0.45, face="sad" if t >= tn else "shock", hands=((-120, 60), (120, 60))))
    if t >= tn:
        o.append(text_pop("NO PUEDE SER", 540, 560, ease((t - tn) / 0.3), size=110, fill=RED))
    if t >= ta:
        o.append(text_pop("SE QUEDÓ BAJO EL AGUA", 540, 1400, ease((t - ta) / 0.3), size=66, fill="#fff"))
    return "".join(o)


def s6(t, a, W, D):  # CTA + comment question
    k = ease(t / 0.5)
    return (tower(540, 1260, 1.0, col="#4a4e69") + waves(420, 700, t, 0.5)
            + water_line(1290, t, col="#1d3557")
            + text_pop("¿QUIÉN HABLA?", 540, 640, k, size=110, fill=AMBER)
            + text_pop("CONTINUARÁ...", 540, 1600, k, size=96, fill=PINK)
            + text_pop("COMENTA", 540, 1740, ease((t - 1.0) / 0.3), size=70, fill="#fff"))


SCENES = [
    dict(bg=bg_up(), fn=s0, h="Sin campana"),
    dict(bg=bg_reservoir(seed=21), fn=s1, h="Huida"),
    dict(bg=bg_kitchen(), fn=s2, h="El abuelo"),
    dict(bg=bg_sepia(), fn=s3, h="1969"),
    dict(bg=bg_kitchen(), fn=s4, h="Medianoche"),
    dict(bg=bg_static(seed=12), fn=s5, h="Tomás"),
    dict(bg=bg_reservoir(night=True, seed=9), fn=s6, h="Radio Somonte", sub="Capítulo 4, muy pronto"),
]

META = dict(
    title="Radio Somonte 3: la voz de un amigo DESAPARECIDO",
    thumb="ENTERRADA EN 1969",
    description="Radio Somonte, capítulo 3: el abuelo Julián reconoce la llave de la torre: es la de su casa de Somonte, "
                "el pueblo que cubrió el agua, y la enterró él en 1969. A medianoche la radio le habla a él… con la voz "
                "de Tomás, su mejor amigo. Pero Tomás se quedó en el pueblo cuando llegó el agua. Historia original de "
                "misterio por capítulos. #shorts #misterio #historias #suspense",
    tags=["radio somonte", "misterio", "historias", "historia de misterio", "suspense", "serie", "capítulo 3",
          "pueblo sumergido", "embalse", "abuelo", "llave", "historias cortas", "ficción", "shorts"],
    pinned="¿Quién crees que habla por la radio: Tomás, otra persona… o algo que no tiene explicación? Te leo en "
           "comentarios. Hoy mismo, capítulo 4: «El código». Sígueme para no perdértelo.",
    related="Radio Somonte · Capítulo 2: La torre no tenía campana… y aun así, sonó (0016-radio-somonte-cap2)",
    made_for_kids=False,
)

facts = [
    ("Ficción original: personajes, pueblos (Somonte, Peñavera) y embalse inventados; sin personas ni casos reales", "—",
     "no requiere verificación de datos"),
]
