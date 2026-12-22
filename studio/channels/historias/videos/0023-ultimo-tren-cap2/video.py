"""EL ÚLTIMO TREN DE NOCHEBUENA · CAPÍTULO 2 — "Vagón 7".

Serie 4 del canal, ficción original (ficha: studio/channels/historias/series/ultimo-tren-nochebuena.md).
Lucía y Hugo suben al Expreso 24-12. En el vagón 7 los pasajeros visten como hace 50 años, una señora de abrigo rojo
busca algo por la ventana y el reloj del vagón va hacia atrás. Cliffhanger: Hugo ya no está en su asiento.

Ganchos candidatos (CRECIMIENTO.md §1, gancho = resumen rapidísimo del cliffhanger anterior):
  1. "Un tren que no existe. Y un revisor que los esperaba desde 1975."  <- elegido (resumen + misterio en 1 frase)
  2. "Subieron al tren imposible. Y algo no cuadraba."
  3. "En el vagón 7, el tiempo iba al revés."
Bucle: acaba con "¿Dónde está Hugo?" sobre el asiento vacío; el vídeo empieza con el tren imposible.

Dibujos nuevos: interior del vagón 7 (asientos de madera, lámparas, ventanas con nieve), pasajeros de los 70
(pantalones de campana, gafas enormes, peinados afro), Marga (abrigo rojo largo, pelo gris), reloj de pared con las
agujas hacia atrás, asiento vacío con la bufanda amarilla de Hugo.
"""
import math
import random
from art import person
from core import ease, wt

TAG = "CAPÍTULO 2"

LINES = [
    "Un tren que no existe. Y un revisor que los esperaba desde mil novecientos setenta y cinco.",
    "Lucía y Hugo subieron. Dentro olía a carbón, a madera vieja y a turrón.",
    "Vagón siete. Los pasajeros llevaban pantalones de campana, gafas enormes y peinados de hace cincuenta años.",
    "Una señora con un abrigo rojo largo miraba por la ventana, como si esperara a alguien.",
    "Hugo tiró de la manga de Lucía y señaló el reloj del vagón. Las agujas iban hacia atrás.",
    "Lucía, agotada, cerró los ojos un segundo. Solo un segundo.",
    "Al abrirlos, el asiento de Hugo estaba vacío. Solo quedaba su bufanda amarilla.",
    "Continuará… ¡Sígueme para el capítulo tres! ¿Dónde crees que está Hugo? Comenta.",
]

RED, GOLD, CYAN, PINK, AMBER, GREEN = "#e63946", "#ffd166", "#4cc9f0", "#f72585", "#ff9f1c", "#2a9d8f"
FONT = 'font-family="DejaVu Sans" font-weight="bold"'
LUCIA_HAIR = "#1b1b1b"
LUCIA = dict(skin="light", hair="short", haircol=LUCIA_HAIR, shirt="#c1121f", pants="#22223b", shoes="#111")
HUGO = dict(skin="light", hair="buzz", haircol="#7f5539", shirt="#1d4e89", pants="#343a40", shoes="#111")
AURELIO = dict(skin="light", hair="short", haircol="#f1f3f5", shirt="#14213d", pants="#14213d", shoes="#111",
               cap="#14213d")


# ---------------------------------------------------------------- characters
def lucia(x, y, s=1.0, flip=False, **kw):
    """Lucía (15): long black hair, red winter coat."""
    tr = f'translate({x},{y}) scale({-s if flip else s},{s})'
    back = (f'<g transform="{tr}"><path d="M-125 -120 Q-150 40 -108 130 L108 130 Q150 40 125 -120 Z" '
            f'fill="{LUCIA_HAIR}"/></g>')
    coat = (f'<g transform="{tr}"><path d="M-110 10 L-130 260 L130 260 L110 10 Z" fill="#9d0208" opacity=".55"/>'
            '<circle cx="0" cy="80" r="9" fill="#ffd166"/><circle cx="0" cy="150" r="9" fill="#ffd166"/></g>')
    return back + person(x, y, s, flip=flip, **{**LUCIA, **kw}) + coat


def hugo(x, y, s=1.0, flip=False, **kw):
    """Hugo (10): brown buzz hair, blue anorak, long yellow scarf."""
    tr = f'translate({x},{y}) scale({-s if flip else s},{s})'
    scarf = (f'<g transform="{tr}"><path d="M-95 20 Q0 70 95 20 L95 55 Q0 105 -95 55 Z" fill="{GOLD}"/>'
             '<rect x="40" y="50" width="40" height="150" rx="10" fill="#f4a261"/></g>')
    return person(x, y, s, flip=flip, **{**HUGO, **kw}) + scarf


def aurelio(x, y, s=1.0, flip=False, **kw):
    """Aurelio: very old train conductor, navy uniform, peaked cap with gold band, white moustache, pocket watch."""
    tr = f'translate({x},{y}) scale({-s if flip else s},{s})'
    extra = (f'<g transform="{tr}"><rect x="-118" y="-150" width="236" height="16" fill="{GOLD}"/>'
             '<path d="M-60 -62 Q0 -95 60 -62 Q30 -46 0 -58 Q-30 -46 -60 -62 Z" fill="#f8f9fa"/>'
             '<circle cx="-50" cy="60" r="8" fill="#ffd166"/><circle cx="-50" cy="120" r="8" fill="#ffd166"/>'
             '<circle cx="50" cy="60" r="8" fill="#ffd166"/><circle cx="50" cy="120" r="8" fill="#ffd166"/></g>')
    return person(x, y, s, flip=flip, **{**AURELIO, **kw}) + extra


# ---------------------------------------------------------------- props
def text_pop(txt, x, y, k, size=120, fill=PINK):
    return (f'<g transform="translate({x},{y}) scale({0.6 + 0.4 * k:.2f})" opacity="{k:.2f}">'
            f'<text x="0" y="0" {FONT} font-size="{size}" fill="{fill}" stroke="#111" stroke-width="9" '
            f'paint-order="stroke" text-anchor="middle">{txt}</text></g>')


def snow(t, k=1.0, seed=8, n=80):
    random.seed(seed)
    o = []
    for _ in range(n):
        x0, y0, v, r = random.randint(0, 1080), random.randint(0, 1920), random.randint(90, 220), random.choice((4, 6, 8))
        y = (y0 + t * v) % 1960 - 20
        x = x0 + 25 * math.sin(t * 1.5 + y0)
        o.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r}" fill="#fff" opacity="{0.8 * k:.2f}"/>')
    return "".join(o)


def steam(x, y, t, k=1.0, n=5):
    o = []
    for i in range(n):
        p = (t * 0.6 + i / n) % 1.0
        o.append(f'<circle cx="{x - p * 260:.0f}" cy="{y - p * 420:.0f}" r="{40 + p * 120:.0f}" fill="#f8f9fa" '
                 f'opacity="{k * 0.7 * (1 - p):.2f}"/>')
    return "".join(o)


def locomotive(x, y, s=1.0, t=0.0, light=1.0):
    """Old black-and-red steam locomotive (side view) with a lit headlight and a brass number 2412."""
    o = [f'<g transform="translate({x},{y}) scale({s})">',
         f'<path d="M-420 -40 L-560 160 L-420 160 Z" fill="#6c757d"/>',  # cowcatcher
         '<rect x="-420" y="-200" width="560" height="260" rx="120" fill="#1b1b1b" stroke="#3d3d3d" stroke-width="8"/>',
         '<rect x="-340" y="-330" width="70" height="140" fill="#1b1b1b"/><rect x="-360" y="-350" width="110" height="34" fill="#3d3d3d"/>',
         '<ellipse cx="-80" cy="-215" rx="50" ry="36" fill="#b8860b"/>',
         '<rect x="140" y="-360" width="300" height="420" fill="#9d0208" stroke="#3d0000" stroke-width="8"/>',
         '<rect x="120" y="-390" width="340" height="40" fill="#1b1b1b"/>',
         f'<rect x="190" y="-310" width="200" height="140" rx="10" fill="{GOLD}" opacity="{0.4 + 0.5 * light:.2f}"/>',
         '<rect x="-420" y="40" width="860" height="40" fill="#3d3d3d"/>',
         f'<text x="290" y="0" {FONT} font-size="56" fill="#ffd166" text-anchor="middle">24-12</text>']
    for wx, r in ((-320, 80), (-120, 110), (120, 110), (330, 80)):
        o.append(f'<g transform="translate({wx},140) rotate({t * 220 % 360:.0f})"><circle r="{r}" fill="#9d0208" '
                 f'stroke="#1b1b1b" stroke-width="14"/><line x1="-{r}" y1="0" x2="{r}" y2="0" stroke="#1b1b1b" '
                 f'stroke-width="10"/><line x1="0" y1="-{r}" x2="0" y2="{r}" stroke="#1b1b1b" stroke-width="10"/></g>')
    o.append(f'<line x1="-320" y1="{140 + 40 * math.sin(t * 3.8):.0f}" x2="120" y2="{140 + 40 * math.sin(t * 3.8):.0f}" '
             'stroke="#adb5bd" stroke-width="16"/>')
    o.append(f'<circle cx="-430" cy="-110" r="46" fill="#fff3b0" opacity="{light:.2f}"/>'
             f'<path d="M-470 -110 L-1100 -320 L-1100 120 Z" fill="#fff3b0" opacity="{0.25 * light:.2f}"/>')
    o.append('</g>')
    return "".join(o)


def carriage(x, y, s=1.0, num="7", lit=1.0, door_open=0.0):
    """Wooden 1970s carriage: green, warm lit windows, number on the side, a door that slides open."""
    o = [f'<g transform="translate({x},{y}) scale({s})">',
         '<rect x="-460" y="-380" width="920" height="440" rx="30" fill="#2d6a4f" stroke="#1b4332" stroke-width="10"/>',
         '<path d="M-480 -380 Q0 -470 480 -380 Z" fill="#1b4332"/>']
    for i in range(4):
        wx = -400 + i * 190
        o.append(f'<rect x="{wx}" y="-320" width="140" height="160" rx="16" fill="{GOLD}" opacity="{0.35 + 0.6 * lit:.2f}"/>')
    o.append('<rect x="360" y="-330" width="80" height="370" fill="#1b4332"/>')
    if door_open > 0:
        o.append(f'<rect x="360" y="-330" width="{80 * door_open:.0f}" height="370" fill="#fff3b0" opacity=".9"/>')
    o.append(f'<text x="-30" y="-40" {FONT} font-size="80" fill="#ffd166" text-anchor="middle">{num}</text>')
    for wx in (-320, 320):
        o.append(f'<circle cx="{wx}" cy="90" r="60" fill="#1b1b1b"/><circle cx="{wx}" cy="90" r="22" fill="#6c757d"/>')
    o.append('</g>')
    return "".join(o)


def platform_clock(x, y, s=1.0, hh=0, mm=0):
    """Round station clock on a post."""
    ah = math.radians(hh % 12 * 30 + mm * 0.5 - 90)
    am = math.radians(mm * 6 - 90)
    return (f'<g transform="translate({x},{y}) scale({s})">'
            '<rect x="-10" y="120" width="20" height="500" fill="#343a40"/>'
            '<circle r="130" fill="#f8f9fa" stroke="#212529" stroke-width="16"/>'
            + "".join(f'<line x1="{100 * math.cos(math.radians(i * 30)):.0f}" y1="{100 * math.sin(math.radians(i * 30)):.0f}" '
                      f'x2="{118 * math.cos(math.radians(i * 30)):.0f}" y2="{118 * math.sin(math.radians(i * 30)):.0f}" '
                      'stroke="#212529" stroke-width="8"/>' for i in range(12))
            + f'<line x1="0" y1="0" x2="{60 * math.cos(ah):.0f}" y2="{60 * math.sin(ah):.0f}" stroke="#212529" stroke-width="14" stroke-linecap="round"/>'
            f'<line x1="0" y1="0" x2="{95 * math.cos(am):.0f}" y2="{95 * math.sin(am):.0f}" stroke="{RED}" stroke-width="8" stroke-linecap="round"/>'
            '<circle r="10" fill="#212529"/></g>')


def board(x, y, s=1.0, rows=None, k=1.0, t=0.0):
    """Station departures board (amber dot-matrix). rows = [(time, destination, status)]."""
    rows = rows or []
    o = [f'<g transform="translate({x},{y}) scale({s})" opacity="{k:.2f}">',
         '<rect x="-470" y="-300" width="940" height="600" rx="20" fill="#0b0b0f" stroke="#495057" stroke-width="10"/>',
         f'<text x="0" y="-220" {FONT} font-size="54" fill="#adb5bd" text-anchor="middle">SALIDAS · VALDENIEVE</text>']
    for i, (hh, dest, st) in enumerate(rows):
        yy = -110 + i * 130
        col = RED if st == "?" else AMBER
        blink = st != "?" or int(t * 3) % 2 == 0
        o.append(f'<text x="-430" y="{yy}" font-family="DejaVu Sans Mono" font-weight="bold" font-size="60" fill="{AMBER}">{hh}</text>'
                 f'<text x="-220" y="{yy}" font-family="DejaVu Sans Mono" font-weight="bold" font-size="56" fill="{col}">{dest}</text>')
        if blink:
            o.append(f'<text x="430" y="{yy}" font-family="DejaVu Sans Mono" font-weight="bold" font-size="56" fill="{col}" '
                     f'text-anchor="end">{st}</text>')
    o.append('</g>')
    return "".join(o)


def phone(x, y, s=1.0, k=1.0, t=0.0):
    """Phone with an empty red battery."""
    on = int(t * 2.5) % 2 == 0
    return (f'<g transform="translate({x},{y}) rotate(-8) scale({s})" opacity="{k:.2f}">'
            '<rect x="-150" y="-280" width="300" height="560" rx="40" fill="#212529" stroke="#495057" stroke-width="10"/>'
            '<rect x="-125" y="-240" width="250" height="470" rx="14" fill="#0b0b0f"/>'
            '<rect x="-60" y="-60" width="120" height="70" rx="10" fill="none" stroke="#adb5bd" stroke-width="8"/>'
            '<rect x="60" y="-38" width="14" height="26" fill="#adb5bd"/>'
            + (f'<rect x="-50" y="-50" width="16" height="50" fill="{RED}"/>' if on else "")
            + f'<text x="0" y="120" {FONT} font-size="44" fill="{RED}" text-anchor="middle">1%</text></g>')


def pocket_watch(x, y, s=1.0, t=0.0, k=1.0):
    """Brass pocket watch on a chain, swinging; hands at 00:00."""
    sw = 10 * math.sin(t * 3)
    return (f'<g transform="translate({x},{y}) rotate({sw:.1f} 0 -260) scale({s})" opacity="{k:.2f}">'
            '<path d="M0 -260 Q-30 -200 0 -140" stroke="#b8860b" stroke-width="8" fill="none" stroke-dasharray="14 6"/>'
            '<circle cx="0" cy="-130" r="18" fill="none" stroke="#b8860b" stroke-width="8"/>'
            '<circle r="120" fill="#b8860b" stroke="#6b4f1d" stroke-width="10"/><circle r="96" fill="#fdf0d5"/>'
            '<line x1="0" y1="0" x2="0" y2="-70" stroke="#212529" stroke-width="10" stroke-linecap="round"/>'
            '<line x1="0" y1="0" x2="0" y2="-84" stroke="#212529" stroke-width="5"/>'
            f'<text x="0" y="60" {FONT} font-size="26" fill="#6b4f1d" text-anchor="middle">1975</text></g>')


# ---------------------------------------------------------------- backgrounds
def bg_station(fog=0.0, seed=2):
    """Valdenieve mountain station at night: snowy peaks, stars, little station house with a lamp, platform, tracks."""
    random.seed(seed)
    o = ['<defs><linearGradient id="nightV" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#03071e"/>'
         '<stop offset="1" stop-color="#274c77"/></linearGradient></defs>',
         '<rect width="1080" height="1920" fill="url(#nightV)"/>']
    for _ in range(60):
        o.append(f'<circle cx="{random.randint(0, 1080)}" cy="{random.randint(0, 800)}" r="{random.choice((2, 3))}" '
                 f'fill="#fff" opacity=".7"/>')
    o.append('<path d="M0 900 L220 560 L400 760 L620 480 L820 720 L1080 540 L1080 1100 L0 1100 Z" fill="#415a77"/>'
             '<path d="M220 560 L170 640 L270 640 Z M620 480 L560 580 L690 580 Z M1080 540 L1010 640 L1080 640 Z" fill="#f8f9fa"/>'
             # station house
             '<rect x="80" y="820" width="460" height="380" fill="#8d6e63" stroke="#5d4037" stroke-width="8"/>'
             '<path d="M50 830 L310 690 L570 830 Z" fill="#5d4037"/><path d="M70 820 L310 700 L550 820 Z" fill="#f8f9fa" opacity=".9"/>'
             '<rect x="140" y="920" width="110" height="130" fill="#fff3b0"/><rect x="370" y="920" width="110" height="130" fill="#fff3b0"/>'
             '<rect x="170" y="760" width="280" height="56" rx="8" fill="#1b4332"/>'
             f'<text x="310" y="802" {FONT} font-size="34" fill="#f8f9fa" text-anchor="middle">VALDENIEVE</text>'
             # lamp post
             '<rect x="770" y="760" width="16" height="460" fill="#343a40"/><circle cx="778" cy="760" r="30" fill="#fff3b0"/>'
             '<circle cx="778" cy="760" r="110" fill="#fff3b0" opacity=".15"/>'
             # platform + tracks
             '<rect x="0" y="1200" width="1080" height="160" fill="#adb5bd"/><rect x="0" y="1190" width="1080" height="20" fill="#f8f9fa"/>'
             '<rect x="0" y="1360" width="1080" height="560" fill="#2b2d42"/>')
    for i in range(12):
        o.append(f'<rect x="{i * 95}" y="1560" width="60" height="200" fill="#5d4037" opacity=".8"/>')
    o.append('<rect x="0" y="1600" width="1080" height="18" fill="#ced4da"/><rect x="0" y="1720" width="1080" height="18" fill="#ced4da"/>')
    if fog:
        o.append(f'<rect x="0" y="900" width="1080" height="1020" fill="#dee2e6" opacity="{0.35 * fog:.2f}"/>')
    return "".join(o)


def bg_platform_close():
    """Close shot on the empty snowy platform: bench, yellow safety line, falling snow."""
    return ('<rect width="1080" height="1920" fill="#1d2d44"/>'
            '<rect x="0" y="0" width="1080" height="900" fill="#0d1321"/>'
            '<path d="M0 900 L1080 900 L1080 1920 L0 1920 Z" fill="#8d99ae"/>'
            '<rect x="0" y="1700" width="1080" height="26" fill="#ffd60a"/>'
            '<path d="M0 1120 Q300 1080 540 1130 Q800 1180 1080 1110 L1080 1180 L0 1180 Z" fill="#f8f9fa" opacity=".8"/>'
            '<rect x="620" y="1240" width="360" height="40" rx="10" fill="#6f4e37"/>'
            '<rect x="620" y="1180" width="360" height="40" rx="10" fill="#6f4e37"/>'
            '<rect x="650" y="1280" width="20" height="120" fill="#343a40"/><rect x="930" y="1280" width="20" height="120" fill="#343a40"/>'
            '<path d="M620 1180 Q800 1150 980 1180" stroke="#f8f9fa" stroke-width="14" fill="none"/>')


def bg_fog():
    """Tracks disappearing into thick fog towards a tunnel, a light coming."""
    o = ['<rect width="1080" height="1920" fill="#495057"/>',
         '<path d="M0 760 L300 520 L540 600 L780 500 L1080 760 L1080 1000 L0 1000 Z" fill="#343a40"/>',
         '<path d="M420 1000 Q540 860 660 1000 Z" fill="#111"/>',
         '<path d="M500 1000 L120 1920 M580 1000 L960 1920" stroke="#ced4da" stroke-width="16"/>']
    for i in range(14):
        y = 1000 + i * i * 5 + i * 20
        w = 40 + i * 30
        o.append(f'<rect x="{540 - w}" y="{y}" width="{2 * w}" height="{10 + i * 2}" fill="#5d4037"/>')
    o.append('<rect x="0" y="600" width="1080" height="900" fill="#dee2e6" opacity=".45"/>')
    return "".join(o)


def bg_board_wall():
    """Station hall wall: tiles and a wooden bench, for the departures board close-up."""
    o = ['<rect width="1080" height="1920" fill="#344e41"/>']
    for r in range(30):
        for c in range(10):
            o.append(f'<rect x="{c * 110 + (55 if r % 2 else 0) - 20}" y="{r * 66}" width="104" height="60" fill="#3a5a40" opacity=".7"/>')
    o.append('<rect x="0" y="1560" width="1080" height="360" fill="#6f4e37"/>')
    return "".join(o)


def bg_door_light():
    """Close-up of the open train door: warm golden light pouring out onto the snow."""
    return ('<rect width="1080" height="1920" fill="#0d1321"/>'
            '<rect x="140" y="200" width="800" height="1400" fill="#2d6a4f" stroke="#1b4332" stroke-width="20"/>'
            '<rect x="300" y="300" width="480" height="1300" fill="#fff3b0"/>'
            '<path d="M300 1600 L780 1600 L1080 1920 L0 1920 Z" fill="#fff3b0" opacity=".35"/>'
            '<rect x="260" y="1600" width="560" height="40" fill="#6c757d"/>'
            '<rect x="230" y="1700" width="620" height="40" fill="#6c757d"/>')


# ---------------------------------------------------------------- new drawings (cap. 2)
SEVENTIES = [
    dict(skin="tan", hair="curly", haircol="#3d2b1f", shirt="#f77f00", pants="#6f4518", shoes="#111", glasses=True),
    dict(skin="light", hair="slick", haircol="#b08968", shirt="#8338ec", pants="#3a5a40", shoes="#111"),
    dict(skin="dark", hair="curly", haircol="#111", shirt="#ffbe0b", pants="#7f5539", shoes="#111", glasses=True),
]


def bell_bottoms(x, y, s=1.0, col="#6f4518"):
    """Wide 1970s flared trousers over a person's legs."""
    return (f'<g transform="translate({x},{y}) scale({s})">'
            f'<path d="M-70 170 L-120 330 L-15 330 L-5 170 Z M70 170 L120 330 L15 330 L5 170 Z" fill="{col}"/></g>')


def passenger70(x, y, s, i, face="smile", flip=False):
    p = SEVENTIES[i % len(SEVENTIES)]
    return person(x, y, s, flip=flip, face=face, **p) + bell_bottoms(x, y, s, p["pants"])


def marga(x, y, s=1.0, flip=False, face="sad"):
    """Marga (≈70): long red coat, curly grey hair, looking out of the window."""
    body = person(x, y, s, flip=flip, face=face, skin="light", hair="curly", haircol="#ced4da",
                  shirt="#ae2012", pants="#ae2012", shoes="#111")
    tr = f'translate({x},{y}) scale({-s if flip else s},{s})'
    coat = (f'<g transform="{tr}"><path d="M-112 20 L-150 330 L150 330 L112 20 Z" fill="#9b2226"/>'
            '<path d="M-20 20 L0 330 L20 20 Z" fill="#6a040f"/><circle cx="-40" cy="120" r="8" fill="#ffd166"/>'
            '<circle cx="-40" cy="200" r="8" fill="#ffd166"/></g>')
    return body + coat


def wall_clock(x, y, s=1.0, t=0.0, k=1.0):
    """Carriage wall clock whose hands spin BACKWARDS (counter-clockwise)."""
    am = math.radians(-t * 150 - 90)
    ah = math.radians(-t * 12 - 30)
    o = [f'<g transform="translate({x},{y}) scale({s})" opacity="{k:.2f}">',
         '<circle r="170" fill="#6f4e37"/><circle r="145" fill="#fdf0d5" stroke="#b8860b" stroke-width="10"/>']
    for i in range(12):
        a = math.radians(i * 30)
        o.append(f'<line x1="{115 * math.cos(a):.0f}" y1="{115 * math.sin(a):.0f}" x2="{135 * math.cos(a):.0f}" '
                 f'y2="{135 * math.sin(a):.0f}" stroke="#212529" stroke-width="8"/>')
    o.append(f'<line x1="0" y1="0" x2="{65 * math.cos(ah):.0f}" y2="{65 * math.sin(ah):.0f}" stroke="#212529" '
             'stroke-width="14" stroke-linecap="round"/>'
             f'<line x1="0" y1="0" x2="{110 * math.cos(am):.0f}" y2="{110 * math.sin(am):.0f}" stroke="{RED}" '
             'stroke-width="8" stroke-linecap="round"/><circle r="12" fill="#212529"/>'
             # backwards arrow
             f'<path d="M120 -190 A230 230 0 0 0 -120 -190" stroke="{CYAN}" stroke-width="14" fill="none"/>'
             f'<path d="M-120 -190 l10 -40 l30 34 z" fill="{CYAN}"/></g>')
    return "".join(o)


def seat(x, y, s=1.0, col="#7f4f24"):
    """Old wooden bench seat with a green cushion (front view)."""
    return (f'<g transform="translate({x},{y}) scale({s})">'
            f'<rect x="-170" y="-320" width="340" height="360" rx="30" fill="{col}"/>'
            '<rect x="-145" y="-290" width="290" height="250" rx="24" fill="#2d6a4f"/>'
            f'<rect x="-190" y="20" width="380" height="80" rx="20" fill="{col}"/>'
            '<rect x="-170" y="10" width="340" height="50" rx="16" fill="#40916c"/>'
            f'<rect x="-160" y="100" width="24" height="120" fill="#432818"/><rect x="136" y="100" width="24" height="120" fill="#432818"/></g>')


def scarf_on_seat(x, y, s=1.0, t=0.0):
    sw = 6 * math.sin(t * 2)
    return (f'<g transform="translate({x},{y}) rotate({sw:.1f}) scale({s})">'
            f'<path d="M-140 0 Q-40 -40 60 10 Q120 40 150 0 L160 40 Q110 80 50 50 Q-40 10 -140 40 Z" fill="{GOLD}"/>'
            '<path d="M120 20 L150 160 L190 150 L160 15 Z" fill="#f4a261"/>'
            '<g stroke="#f4a261" stroke-width="6"><line x1="150" y1="160" x2="145" y2="190"/>'
            '<line x1="170" y1="156" x2="168" y2="188"/><line x1="188" y1="150" x2="190" y2="182"/></g></g>')


def bg_carriage(seed=3, dark=0.0):
    """Interior of carriage 7: wood panels, brass lamps, snowy night windows, aisle carpet in perspective."""
    random.seed(seed)
    o = ['<rect width="1080" height="1920" fill="#5c3d2e"/>',
         '<rect x="0" y="0" width="1080" height="180" fill="#3d2618"/>',
         '<path d="M0 180 Q540 60 1080 180" stroke="#b8860b" stroke-width="10" fill="none"/>']
    for wx in (60, 600):
        o.append(f'<rect x="{wx}" y="330" width="420" height="420" rx="40" fill="#0d1b2a" stroke="#b8860b" stroke-width="14"/>')
        for _ in range(18):
            o.append(f'<circle cx="{wx + random.randint(20, 400)}" cy="{330 + random.randint(20, 400)}" r="5" fill="#fff" opacity=".8"/>')
        o.append(f'<path d="M{wx + 10} 700 L{wx + 120} 600 L{wx + 220} 680 L{wx + 330} 580 L{wx + 410} 700 Z" fill="#e9ecef"/>')
    for lx in (270, 810):
        o.append(f'<circle cx="{lx}" cy="250" r="36" fill="#fff3b0"/><circle cx="{lx}" cy="250" r="120" fill="#fff3b0" opacity=".14"/>')
    o.append('<path d="M380 1920 L470 900 L610 900 L700 1920 Z" fill="#9d0208"/>'
             '<path d="M0 900 L1080 900 L1080 1920 L0 1920 Z" fill="#432818" opacity=".35"/>')
    if dark:
        o.append(f'<rect width="1080" height="1920" fill="#000" opacity="{0.55 * dark:.2f}"/>')
    return "".join(o)


def bg_eyes():
    """Black screen with eyelids (for the 'just one second' blink)."""
    return '<rect width="1080" height="1920" fill="#000"/>'


# ---------------------------------------------------------------- scenes
def s0(t, a, W, D):  # hook: recap — impossible train + 1975
    ty = wt(W, "setenta", D * 0.6)
    o = [locomotive(620, 1380, 0.85, t) + steam(370, 1060, t) + snow(t),
         text_pop("NO EXISTE", 540, 620, ease(t / 0.25), size=130, fill=RED)]
    if t >= ty:
        o.append(text_pop("ESPERADOS DESDE 1975", 540, 790, ease((t - ty) / 0.25), size=74, fill=GOLD))
    return "".join(o)


def s1(t, a, W, D):  # they get on: coal, old wood, turrón
    k = ease(t / 0.8)
    return (seat(220, 1500, 0.9) + seat(860, 1500, 0.9)
            + lucia(420 + 60 * (1 - k), 1450, 0.45, face="shock") + hugo(660 - 60 * (1 - k), 1520, 0.36, face="smile", flip=True)
            + text_pop("¡DENTRO!", 540, 640, k, size=110, fill="#fff")
            + text_pop("CARBÓN · TURRÓN", 540, 790, ease((t - 1.4) / 0.3), size=70, fill=AMBER))


def s2(t, a, W, D):  # 1970s passengers
    tc = wt(W, "campana", D * 0.3)
    tg = wt(W, "gafas", D * 0.5)
    o = [seat(180, 1560, 0.8), seat(900, 1560, 0.8)]
    o.append(passenger70(180, 1380, 0.4, 0, face="smile"))
    if t >= tg:
        o.append(passenger70(900, 1380, 0.4, 2, face="smile", flip=True))
    if t >= tc:
        o.append(passenger70(540, 1250, 0.46, 1, face="smile"))
    o.append(text_pop("1975", 540, 680, ease(t / 0.3), size=150, fill=GOLD))
    o.append(text_pop("¿DISFRACES?", 540, 830, ease((t - 2.2) / 0.3), size=84, fill=PINK))
    return "".join(o)


def s3(t, a, W, D):  # lady in the long red coat by the window (Marga, unnamed yet)
    k = ease(t / 0.6)
    return (seat(760, 1600, 0.9) + marga(720, 1340, 0.55 * (0.9 + 0.1 * k), flip=True, face="smile")
            + text_pop("¿A QUIÉN ESPERA?", 540, 650, ease((t - 1.0) / 0.3), size=80, fill="#fff"))


def s4(t, a, W, D):  # the clock goes backwards
    ta = wt(W, "atrás", D * 0.7)
    o = [wall_clock(540, 700, 1.3, t if t >= ta else 0.0)]
    o.append(hugo(820, 1600, 0.42, face="shock", flip=True) + lucia(280, 1560, 0.44, face="shock"))
    if t >= ta:
        o.append(text_pop("¡HACIA ATRÁS!", 540, 1150, ease((t - ta) / 0.3), size=110, fill=CYAN))
    return "".join(o)


def s5(t, a, W, D):  # Lucía closes her eyes: screen goes dark from top and bottom
    p = ease((t - 0.8) / 1.2)
    lid = 860 * p
    return (lucia(540, 1080, 0.7, face="sad")
            + f'<rect x="0" y="0" width="1080" height="{lid:.0f}" fill="#000"/>'
            + f'<rect x="0" y="{1920 - lid:.0f}" width="1080" height="{lid:.0f}" fill="#000"/>'
            + text_pop("UN SEGUNDO…", 540, 650, ease(t / 0.3), size=90, fill="#fff"))


def s6(t, a, W, D):  # empty seat, only the yellow scarf
    tv = wt(W, "vacío", D * 0.4)
    o = [seat(540, 1500, 1.3)]
    if t >= tv:
        o.append(scarf_on_seat(520, 1520, 1.2, t))
        o.append(text_pop("HUGO", 540, 660, ease((t - tv) / 0.25), size=150, fill=GOLD))
        o.append(text_pop("NO ESTÁ", 540, 820, ease((t - tv - 0.3) / 0.25), size=150, fill=RED))
    else:
        o.append(hugo(540, 1300, 0.55, face="smile"))
    return "".join(o)


def s7(t, a, W, D):  # CTA + question
    k = ease(t / 0.5)
    return (seat(540, 1500, 1.1) + scarf_on_seat(520, 1500, 1.0, t)
            + text_pop("¿DÓNDE ESTÁ HUGO?", 540, 760, k, size=86, fill=AMBER)
            + text_pop("CONTINUARÁ...", 540, 900, ease((t - 0.6) / 0.3), size=96, fill=PINK)
            + text_pop("COMENTA", 540, 1000, ease((t - 1.2) / 0.3), size=70, fill="#fff"))


SCENES = [
    dict(bg=bg_station(fog=0.6), fn=s0, h="Capítulo anterior"),
    dict(bg=bg_carriage(), fn=s1, h="El Expreso 24-12"),
    dict(bg=bg_carriage(seed=4), fn=s2, h="Vagón 7"),
    dict(bg=bg_carriage(seed=5), fn=s3, h="La señora del abrigo rojo"),
    dict(bg=bg_carriage(seed=6, dark=0.3), fn=s4, h="El reloj"),
    dict(bg=bg_carriage(seed=7, dark=0.5), fn=s5, h="Un segundo"),
    dict(bg=bg_carriage(seed=8, dark=0.2), fn=s6, h="El asiento vacío"),
    dict(bg=bg_carriage(seed=9, dark=0.6), fn=s7, h="El último tren de Nochebuena", sub="Hoy mismo, capítulo 3"),
]

META = dict(
    title="El último tren de Nochebuena 2: el reloj va HACIA ATRÁS",
    thumb="HUGO NO ESTÁ",
    description="El último tren de Nochebuena, capítulo 2: Lucía y Hugo suben al Expreso 24-12. En el vagón 7 todos "
                "visten como en 1975, una señora de abrigo rojo espera a alguien… y el reloj va hacia atrás. Lucía cierra "
                "los ojos un segundo. Y Hugo desaparece. Historia original de misterio navideño por capítulos. "
                "#shorts #navidad #misterio #historias",
    tags=["el último tren de nochebuena", "nochebuena", "navidad", "misterio", "historias", "historia de misterio",
          "suspense", "serie", "capítulo 2", "tren fantasma", "tren de vapor", "historias de navidad",
          "historias cortas", "ficción", "shorts"],
    pinned="¿Dónde crees que está Hugo? ¿Y quién es la señora del abrigo rojo? Te leo en comentarios. Hoy mismo, "
           "capítulo 3: «El revisor». Sígueme para no perdértelo.",
    related="El último tren de Nochebuena 1: el tren IMPOSIBLE (capítulo 1)",
    made_for_kids=False,
)

facts = [
    ("Ficción original: personajes y lugares (estación de Valdenieve, Expreso 24-12) inventados; sin personas ni "
     "casos reales", "—", "no requiere verificación de datos"),
]
