"""EL ÚLTIMO TREN DE NOCHEBUENA · FINAL — historia completa en un solo Short (se entiende sin ver nada antes).

Ficha: studio/channels/historias/series/ultimo-tren-nochebuena.md. Cambio de formato (CRECIMIENTO.md §12): los capítulos
sueltos no reciben visitas, así que este Short resume los caps. 1-3 en dos frases y resuelve los caps. 4-7 del mapa
(la carta para Marga, el abuelo Ramón, el tren histórico de ferroviarios jubilados, el reencuentro en Nochebuena).

Ganchos candidatos (CRECIMIENTO.md §1/§11, situación imposible, primera frase = título en voz):
  1. "Perdieron el último tren de Nochebuena… y subieron a uno de 1975."  <- elegido (imposible + fecha, 15 palabras)
  2. "Un tren que no existe paró a medianoche. El revisor dijo: os esperábamos."
  3. "En su mochila apareció una carta de hace cincuenta años."
Bucle: acaba con el tren iluminado en la nieve y "¿Tú habrías esperado cincuenta años?"; empieza con el mismo tren.
Cartel desde el fotograma 0 (sin fundido): "PERDIERON EL ÚLTIMO… UN TREN DE 1975".

Dibujos nuevos: Marga (abrigo rojo largo, pelo gris), el abuelo Ramón (pelo blanco, gafas, abrigo marrón, bufanda),
carta abierta, andén del pueblo con guirnalda y farolas, corazones. El resto se reutiliza de los caps. 1-3.
"""
import math
import random
from art import person
from core import ease, wt

TAG = "EL ÚLTIMO TREN · FINAL"

LINES = [
    "Perdieron el último tren de Nochebuena… y subieron a uno de mil novecientos setenta y cinco.",
    "Lucía y Hugo, solos en la nieve. El revisor, un anciano, sonrió: os estábamos esperando.",
    "En la mochila de Lucía apareció una carta antigua que ella no había metido.",
    "Era para Marga, una pasajera. Al leer quién la enviaba, rompió a llorar: Ramón, el abuelo de Lucía.",
    "No era magia: era un tren histórico de ferroviarios jubilados. El abuelo les pidió que recogieran a sus nietos.",
    "Y la carta la escondió él en la mochila. Llevaba cincuenta años sin atreverse a entregarla.",
    "En el andén del pueblo esperaba Ramón. Marga bajó del tren… y se abrazaron. Feliz Navidad.",
    "¿Tú habrías esperado cincuenta años? Comenta. Sígueme: cada día una historia nueva.",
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


# ---------------------------------------------------------------- new drawings (cap. 3)
def bg_corridor(shake=0.0, t=0.0):
    """Train corridor in perspective: wooden walls, side windows, red carpet, a door at the far end."""
    dx = shake * 6 * math.sin(t * 20)
    o = [f'<g transform="translate({dx:.1f},0)">', '<rect width="1080" height="1920" fill="#3d2618"/>',
         '<path d="M0 0 L420 760 L420 1160 L0 1920 Z" fill="#6f4e37"/>',
         '<path d="M1080 0 L660 760 L660 1160 L1080 1920 Z" fill="#5c3d2e"/>',
         '<path d="M0 1920 L420 1160 L660 1160 L1080 1920 Z" fill="#9d0208"/>',
         '<path d="M0 0 L420 760 L660 760 L1080 0 Z" fill="#2b1a10"/>',
         '<rect x="420" y="760" width="240" height="400" fill="#1b4332" stroke="#b8860b" stroke-width="6"/>',
         '<rect x="470" y="800" width="140" height="90" fill="#fff3b0" opacity=".85"/>']
    for i, (y0, y1) in enumerate(((240, 560), (600, 820))):
        o.append(f'<path d="M{60 + i * 180} {y0 + i * 160} L{200 + i * 120} {y0 + 120 + i * 120} L{200 + i * 120} {y1 + i * 60} '
                 f'L{60 + i * 180} {y1 + 200 + i * 40} Z" fill="#0d1b2a" stroke="#b8860b" stroke-width="8"/>')
    for i in range(4):
        y = 300 + i * 160
        o.append(f'<circle cx="540" cy="{y}" r="{26 - i * 4}" fill="#fff3b0"/>')
    o.append('</g>')
    return "".join(o)


def cab_door(x, y, s=1.0, k=1.0, glow=0.0):
    """Close-up of the cab door with a brass sign and warm light under it."""
    return (f'<g transform="translate({x},{y}) scale({s})" opacity="{k:.2f}">'
            '<rect x="-300" y="-560" width="600" height="1120" rx="20" fill="#1b4332" stroke="#b8860b" stroke-width="16"/>'
            '<rect x="-230" y="-460" width="460" height="170" rx="14" fill="#b8860b"/>'
            f'<text x="0" y="-380" {FONT} font-size="64" fill="#3d2618" text-anchor="middle">CABINA</text>'
            f'<text x="0" y="-315" {FONT} font-size="36" fill="#3d2618" text-anchor="middle">PROHIBIDO EL PASO</text>'
            '<circle cx="210" cy="60" r="34" fill="#ffd166"/>'
            f'<rect x="-300" y="540" width="600" height="30" fill="#ff9f1c" opacity="{0.4 + 0.6 * glow:.2f}"/>'
            '</g>')


def bg_cab(t=0.0):
    """Locomotive cab: iron wall, gauges, levers, roaring firebox glow, a snowy night window."""
    fl = 0.5 + 0.5 * abs(math.sin(t * 7))
    o = ['<rect width="1080" height="1920" fill="#212529"/>',
         '<rect x="0" y="0" width="1080" height="700" fill="#343a40"/>',
         '<rect x="640" y="140" width="360" height="380" rx="30" fill="#0d1b2a" stroke="#6c757d" stroke-width="14"/>',
         '<path d="M650 500 L760 400 L860 470 L990 380 L990 510 L650 510 Z" fill="#e9ecef"/>']
    for gx, gy in ((160, 260), (380, 220)):
        o.append(f'<circle cx="{gx}" cy="{gy}" r="90" fill="#b8860b"/><circle cx="{gx}" cy="{gy}" r="72" fill="#fdf0d5"/>'
                 f'<line x1="{gx}" y1="{gy}" x2="{gx + 50 * math.cos(t * 2 + gx):.0f}" y2="{gy - 50 * abs(math.sin(t * 2 + gx)):.0f}" '
                 f'stroke="{RED}" stroke-width="8" stroke-linecap="round"/>')
    o.append('<rect x="200" y="900" width="680" height="560" rx="40" fill="#1b1b1b" stroke="#495057" stroke-width="14"/>'
             f'<rect x="300" y="1020" width="480" height="320" rx="30" fill="#ff6d00" opacity="{fl:.2f}"/>'
             f'<ellipse cx="540" cy="1260" rx="200" ry="70" fill="#ffd166" opacity="{fl:.2f}"/>'
             f'<rect x="0" y="0" width="1080" height="1920" fill="#ff9f1c" opacity="{0.08 * fl:.2f}"/>'
             '<rect x="0" y="1460" width="1080" height="460" fill="#2b2d42"/>')
    for lx, ang in ((120, -20), (960, 15)):
        o.append(f'<g transform="translate({lx},1100) rotate({ang + 4 * math.sin(t * 2):.1f})">'
                 '<rect x="-14" y="-380" width="28" height="400" fill="#adb5bd"/><circle cx="0" cy="-390" r="34" fill="#9d0208"/></g>')
    return "".join(o)


def backpack(x, y, s=1.0, open_=0.0):
    """Lucía's purple backpack; the flap opens upwards."""
    return (f'<g transform="translate({x},{y}) scale({s})">'
            '<rect x="-220" y="-200" width="440" height="460" rx="80" fill="#5a189a"/>'
            '<rect x="-150" y="60" width="300" height="160" rx="30" fill="#7b2cbf"/>'
            f'<g transform="translate(0,-200) rotate({-110 * open_:.0f} -220 0)">'
            '<path d="M-220 0 Q0 -140 220 0 L220 80 Q0 20 -220 80 Z" fill="#3c096c"/></g>'
            '<path d="M-180 -200 Q-260 -420 0 -430 Q260 -420 180 -200" stroke="#3c096c" stroke-width="30" fill="none"/></g>')


def envelope(x, y, s=1.0, k=1.0, t=0.0):
    """Yellowed 1975 envelope with an old stamp and wavy postmark; floats slightly."""
    fy = 14 * math.sin(t * 2)
    return (f'<g transform="translate({x},{y + fy:.0f}) rotate(-6) scale({s * (0.6 + 0.4 * k):.2f})" opacity="{k:.2f}">'
            '<rect x="-300" y="-190" width="600" height="380" rx="12" fill="#e9d8a6" stroke="#bc9c5b" stroke-width="8"/>'
            '<path d="M-300 -190 L0 40 L300 -190" stroke="#bc9c5b" stroke-width="8" fill="none"/>'
            '<rect x="170" y="-160" width="100" height="120" fill="#ae2012" stroke="#fff" stroke-width="8" stroke-dasharray="10 6"/>'
            '<circle cx="140" cy="-90" r="56" fill="none" stroke="#495057" stroke-width="5" opacity=".7"/>'
            f'<text x="140" y="-80" {FONT} font-size="26" fill="#495057" text-anchor="middle" opacity=".8">1975</text>'
            '<path d="M-240 80 Q-180 60 -120 80 T0 80 T120 80" stroke="#495057" stroke-width="6" fill="none" opacity=".6"/>'
            '<path d="M-240 130 Q-180 110 -120 130 T0 130" stroke="#495057" stroke-width="6" fill="none" opacity=".6"/></g>')


def glow(x, y, r, k):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff3b0" opacity="{0.35 * k:.2f}"/>'



# ---------------------------------------------------------------- new drawings (final)
MARGA = dict(skin="light", hair="curly", haircol="#ced4da", shirt="#ae2012", pants="#3d0000", shoes="#111")
RAMON = dict(skin="light", hair="short", haircol="#f8f9fa", shirt="#6f4e37", pants="#343a40", shoes="#111", glasses=True)


def marga(x, y, s=1.0, flip=False, **kw):
    """Marga (≈70): grey curly hair, long red coat down to the knees, small brooch."""
    tr = f'translate({x},{y}) scale({-s if flip else s},{s})'
    coat = (f'<g transform="{tr}"><path d="M-112 10 L-150 300 L150 300 L112 10 Z" fill="#9d0208" opacity=".8"/>'
            '<circle cx="-55" cy="60" r="14" fill="#ffd166"/></g>')
    return person(x, y, s, flip=flip, **{**MARGA, **kw}) + coat


def ramon(x, y, s=1.0, flip=False, **kw):
    """El abuelo Ramón (≈75): white hair, glasses, brown coat, green scarf, white moustache."""
    tr = f'translate({x},{y}) scale({-s if flip else s},{s})'
    extra = (f'<g transform="{tr}"><path d="M-95 20 Q0 70 95 20 L95 55 Q0 105 -95 55 Z" fill="#2d6a4f"/>'
             '<rect x="-80" y="50" width="38" height="150" rx="10" fill="#40916c"/>'
             '<path d="M-55 -60 Q0 -88 55 -60 Q28 -46 0 -56 Q-28 -46 -55 -60 Z" fill="#f8f9fa"/></g>')
    return person(x, y, s, flip=flip, **{**RAMON, **kw}) + extra


def heart(x, y, s=1.0, k=1.0, fill=RED):
    return (f'<g transform="translate({x},{y}) scale({s * (0.5 + 0.5 * k):.2f})" opacity="{k:.2f}">'
            f'<path d="M0 40 C-90 -20 -60 -100 0 -60 C60 -100 90 -20 0 40 Z" fill="{fill}" stroke="#111" stroke-width="6"/></g>')


def letter_open(x, y, s=1.0, k=1.0, t=0.0):
    """Open handwritten letter: yellowed paper, wavy lines, signature 'Ramón · 1975'."""
    fy = 10 * math.sin(t * 2)
    o = [f'<g transform="translate({x},{y + fy:.0f}) rotate(4) scale({s * (0.6 + 0.4 * k):.2f})" opacity="{k:.2f}">',
         '<rect x="-280" y="-360" width="560" height="720" rx="10" fill="#f1e3bc" stroke="#bc9c5b" stroke-width="8"/>',
         f'<text x="-220" y="-270" font-family="DejaVu Serif" font-style="italic" font-size="52" fill="#3d2618">Querida Marga:</text>']
    for i in range(7):
        yy = -180 + i * 62
        o.append(f'<path d="M-220 {yy} q40 -16 80 0 t80 0 t80 0 t80 0 t80 0" stroke="#5c3d2e" stroke-width="5" fill="none" opacity=".7"/>')
    o.append(f'<text x="200" y="300" font-family="DejaVu Serif" font-style="italic" font-size="46" fill="#3d2618" '
             'text-anchor="end">Ramón · 1975</text></g>')
    return "".join(o)


def bg_village(t=0.0):
    """Village platform on Christmas Eve: warm lamps, a garland with coloured bulbs, little houses, snow."""
    o = ['<rect width="1080" height="1920" fill="#0d1b2a"/>',
         '<path d="M0 760 L180 560 L360 700 L560 520 L760 690 L1080 540 L1080 1000 L0 1000 Z" fill="#1b263b"/>']
    for hx, hy in ((60, 860), (300, 900), (640, 880), (880, 850)):
        o.append(f'<rect x="{hx}" y="{hy}" width="160" height="140" fill="#5d4037"/>'
                 f'<path d="M{hx - 20} {hy} L{hx + 80} {hy - 80} L{hx + 180} {hy} Z" fill="#f8f9fa"/>'
                 f'<rect x="{hx + 55}" y="{hy + 40}" width="50" height="50" fill="#fff3b0"/>')
    o.append('<rect x="0" y="1000" width="1080" height="380" fill="#8d99ae"/>'
             '<rect x="0" y="1000" width="1080" height="24" fill="#f8f9fa"/>'
             '<rect x="0" y="1340" width="1080" height="24" fill="#ffd60a"/>'
             '<rect x="0" y="1380" width="1080" height="540" fill="#2b2d42"/>'
             '<path d="M0 420 Q270 520 540 420 Q810 520 1080 420" stroke="#2d6a4f" stroke-width="18" fill="none"/>')
    cols = (RED, GOLD, CYAN, "#80ed99")
    for i in range(13):
        bx = i * 90
        by = 420 + 100 * (1 - (((bx % 540) / 270) - 1) ** 2) * 0.95
        o.append(f'<circle cx="{bx}" cy="{by:.0f}" r="16" fill="{cols[i % 4]}"/>')
    for lx in (120, 960):
        o.append(f'<rect x="{lx - 8}" y="560" width="16" height="460" fill="#343a40"/>'
                 f'<circle cx="{lx}" cy="560" r="30" fill="#fff3b0"/><circle cx="{lx}" cy="560" r="120" fill="#fff3b0" opacity=".15"/>')
    return "".join(o)


def bg_carriage_inside():
    """Inside carriage 7: wood panels, warm lamps, a snowy night window."""
    return ('<rect width="1080" height="1920" fill="#5c3d2e"/>'
            '<rect x="0" y="0" width="1080" height="260" fill="#3d2618"/>'
            '<rect x="120" y="380" width="840" height="520" rx="40" fill="#0d1b2a" stroke="#b8860b" stroke-width="14"/>'
            '<path d="M130 820 L330 640 L520 760 L720 600 L950 780 L950 890 L130 890 Z" fill="#e9ecef"/>'
            '<circle cx="270" cy="200" r="40" fill="#fff3b0"/><circle cx="810" cy="200" r="40" fill="#fff3b0"/>'
            '<rect x="0" y="1300" width="1080" height="620" fill="#9d0208"/>'
            '<rect x="60" y="1150" width="420" height="220" rx="30" fill="#2d6a4f"/>'
            '<rect x="600" y="1150" width="420" height="220" rx="30" fill="#2d6a4f"/>')


def banner(txt, y, size=150, fill=GOLD):
    """Static big sign (no fade) so it is readable from frame 0."""
    return (f'<text x="540" y="{y}" {FONT} font-size="{size}" fill="{fill}" stroke="#111" stroke-width="12" '
            f'paint-order="stroke" text-anchor="middle">{txt}</text>')


# ---------------------------------------------------------------- scenes
def s0(t, a, W, D):  # hook: impossible 1975 train in the snow, big sign from frame 0
    return (locomotive(620, 1440, 0.62, t, 1.0) + steam(470, 1200, t, 1.0) + snow(t, 0.9)
            + banner("PERDIERON EL ÚLTIMO…", 440, 64, "#fff")
            + banner("UN TREN", 600, 150, GOLD)
            + banner("DE 1975", 790, 200, RED))


def s1(t, a, W, D):  # Lucía and Hugo alone; the old conductor smiles
    tv = wt(W, "revisor", D * 0.4)
    o = [lucia(260, 1480, 0.45, face="shock"), hugo(470, 1560, 0.38, face="shock"), snow(t, 0.8)]
    if t >= tv:
        o.append(aurelio(820, 1460, 0.55, flip=True, face="smile") + pocket_watch(830, 1080, 0.45, t))
        o.append(text_pop("OS ESPERÁBAMOS", 540, 680, ease((t - tv) / 0.3), size=96, fill=GOLD))
    return "".join(o)


def s2(t, a, W, D):  # a letter she never packed
    k = ease(t / 0.5)
    o = [backpack(540, 1550, 0.9, 1.0), glow(540, 1080, 360, k), envelope(540, 1060, 0.95, k, t)]
    tn = wt(W, "metido", D * 0.7)
    if t >= tn:
        o.append(text_pop("NO LA METIÓ ELLA", 540, 680, ease((t - tn) / 0.25), size=88, fill=RED))
    return "".join(o)


def s3(t, a, W, D):  # Marga reads the sender and cries: Ramón, the grandfather
    tr = wt(W, "Ramón", D * 0.7)
    o = [marga(330, 1500, 0.55, face="sad"), letter_open(780, 1180, 0.55, 1.0, t)]
    o.append(text_pop("MARGA", 540, 660, ease(t / 0.3), size=110, fill=PINK))
    if t >= tr:
        o.append(text_pop("ES DEL ABUELO", 540, 800, ease((t - tr) / 0.25), size=100, fill=GOLD))
    return "".join(o)


def s4(t, a, W, D):  # the truth: a heritage train run by retired railwaymen, friends of the grandfather
    ta = wt(W, "abuelo", D * 0.6)
    o = [aurelio(300, 1500, 0.5, face="joy"), aurelio(560, 1540, 0.42, flip=True, face="smile", haircol="#adb5bd"),
         text_pop("NO ERA MAGIA", 540, 660, ease(t / 0.3), size=110, fill=CYAN)]
    if t >= ta:
        o.append(ramon(860, 1500, 0.45, flip=True, face="smile"))
        o.append(text_pop("AMIGOS DEL ABUELO", 540, 800, ease((t - ta) / 0.3), size=78, fill="#fff"))
    return "".join(o)


def s5(t, a, W, D):  # the grandfather hid the letter: fifty years without daring
    tc = wt(W, "cincuenta", D * 0.6)
    o = [ramon(330, 1520, 0.55, face="sad"), envelope(780, 1250, 0.55, 1.0, t)]
    if t >= tc:
        o.append(banner("50 AÑOS", 720, 160, GOLD))
    return "".join(o)


def s6(t, a, W, D):  # reunion on the village platform: they hug. Merry Christmas
    th = wt(W, "abrazaron", D * 0.5)
    p = ease((t - th) / 0.6) if t >= th else 0.0
    o = [carriage(540, 1250, 0.7, "7", 1.0, 1.0), snow(t, 0.7),
         ramon(300 + 120 * p, 1500, 0.62, face="joy"), marga(780 - 120 * p, 1500, 0.62, flip=True, face="joy"),
         lucia(110, 1660, 0.36, face="joy"), hugo(980, 1700, 0.32, flip=True, face="joy")]
    if t >= th:
        o.append(heart(540, 1150, 1.4, p))
        o.append(text_pop("¡FELIZ NAVIDAD!", 540, 700, p, size=100, fill=RED))
    return "".join(o)


def s7(t, a, W, D):  # question + follow
    k = ease(t / 0.4)
    return (locomotive(620, 1500, 0.55, t, 1.0) + steam(480, 1290, t, 1.0) + snow(t, 0.9)
            + text_pop("¿50 AÑOS", 540, 520, k, size=130, fill=GOLD)
            + text_pop("ESPERANDO?", 540, 660, k, size=110, fill=GOLD)
            + text_pop("COMENTA", 540, 800, ease((t - 0.5) / 0.3), size=90, fill="#fff")
            + text_pop("CADA DÍA UNA HISTORIA", 540, 920, ease((t - 1.0) / 0.3), size=64, fill=PINK))


SCENES = [
    dict(bg=bg_station(fog=0.6), fn=s0),
    dict(bg=bg_platform_close(), fn=s1, h="Nochebuena, medianoche"),
    dict(bg=bg_corridor(), fn=s2, h="La mochila"),
    dict(bg=bg_carriage_inside(), fn=s3, h="Vagón 7"),
    dict(bg=bg_cab(1.0), fn=s4, h="La verdad"),
    dict(bg=bg_carriage_inside(), fn=s5, h="El abuelo"),
    dict(bg=bg_village(), fn=s6, h="El andén del pueblo"),
    dict(bg=bg_station(), fn=s7),
]

META = dict(
    title="Perdieron el tren… y subieron a uno de 1975",
    thumb="TREN DE 1975",
    description="Nochebuena. Lucía y Hugo pierden el último tren y, a medianoche, para en la estación un tren de vapor "
                "que no sale en ningún horario. El revisor les dice que los esperaban desde 1975, y en la mochila de "
                "Lucía aparece una carta antigua para una pasajera. Historia completa de misterio navideño con final "
                "feliz, en un solo vídeo. Ficción original. #shorts #navidad #nochebuena #misterio #historias",
    tags=["el último tren de nochebuena", "nochebuena", "navidad", "historia de navidad", "misterio", "historias",
          "historia completa", "final feliz", "tren de vapor", "tren de 1975", "carta de amor", "abuelo",
          "historias cortas", "ficción", "shorts"],
    pinned="¿Tú habrías esperado cincuenta años para entregar una carta? ¿A quién se la darías tú? Te leo en "
           "comentarios. Sígueme: cada día una historia nueva. ¡Feliz Navidad!",
    related="Radio Somonte completa: la radio sin pilas que dijo su nombre a medianoche (historia completa, vídeo largo)",
    made_for_kids=False,
)

facts = [
    ("Ficción original: personajes y lugares (estación de Valdenieve, Expreso 24-12) inventados; sin personas ni "
     "casos reales", "—", "no requiere verificación de datos"),
]
