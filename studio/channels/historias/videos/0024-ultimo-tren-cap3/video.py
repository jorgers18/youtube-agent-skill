"""EL ÚLTIMO TREN DE NOCHEBUENA · CAPÍTULO 3 — "El revisor".

Serie 4 del canal, ficción original (ficha: studio/channels/historias/series/ultimo-tren-nochebuena.md).
Lucía busca a Hugo por el tren y lo encuentra en la cabina con el revisor, que se presenta: Aurelio. Dice que el tren
no parará hasta que alguien devuelva lo que se llevó. Cliffhanger: en la mochila de Lucía hay una carta que ella no metió.

Ganchos candidatos (CRECIMIENTO.md §1, gancho = resumen rapidísimo del cliffhanger anterior):
  1. "Cerró los ojos un segundo. Y su hermano desapareció del tren."  <- elegido (resumen + pérdida, 11 palabras)
  2. "Hugo no estaba en su asiento. Solo su bufanda."
  3. "El revisor dijo que el tren no pararía nunca."
Bucle: acaba con "¿Quién metió esa carta?" sobre el sobre; el vídeo empieza con el asiento vacío y la bufanda.

Dibujos nuevos: pasillo del tren en perspectiva, puerta de la cabina ("CABINA · PROHIBIDO EL PASO"), cabina de la
locomotora (palancas, manómetros, fogón encendido), mochila de Lucía y sobre amarillento de 1975 con sello.
"""
import math
import random
from art import person
from core import ease, wt

TAG = "CAPÍTULO 3"

LINES = [
    "Cerró los ojos un segundo. Y su hermano desapareció del tren.",
    "Lucía corrió por el pasillo gritando su nombre. Ningún pasajero levantó la vista.",
    "Al fondo, una puerta: cabina, prohibido el paso. Detrás se oía una risa. La de Hugo.",
    "Hugo estaba allí, tan tranquilo, junto al fogón. Y a su lado, el revisor anciano.",
    "Me llamo Aurelio. Este tren no parará hasta que alguien devuelva lo que se llevó.",
    "¿Devolver qué? Ellos no se habían llevado nada. Lucía abrió su mochila para demostrarlo.",
    "Dentro había un sobre amarillento, con un sello antiguo. Ella no lo había metido.",
    "Continuará… ¡Sígueme para el capítulo cuatro! ¿Quién crees que metió esa carta? Comenta.",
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


# ---------------------------------------------------------------- scenes
def s0(t, a, W, D):  # hook: recap — empty seat, yellow scarf, Hugo gone
    td = wt(W, "desapareció", D * 0.5)
    o = [lucia(300, 1500, 0.5, face="shock"),
         text_pop("UN SEGUNDO", 540, 650, ease(t / 0.25), size=110, fill="#fff")]
    if t >= td:
        o.append(text_pop("HUGO NO ESTÁ", 540, 810, ease((t - td) / 0.25), size=110, fill=RED))
    return "".join(o)


def s1(t, a, W, D):  # Lucía runs down the corridor, passengers don't react
    run = (t * 3) % 1.0
    return (lucia(540, 1500 - 40 * abs(math.sin(t * 8)), 0.55 - 0.04 * run, face="shock")
            + text_pop("¡HUGO!", 540, 660, ease(t / 0.25), size=150, fill=GOLD)
            + text_pop("NADIE MIRA", 540, 1080, ease((t - 1.8) / 0.3), size=90, fill=CYAN))


def s2(t, a, W, D):  # door at the end: CABINA, a laugh behind it
    tr = wt(W, "risa", D * 0.6)
    o = [cab_door(540, 960, 1.0, ease(t / 0.4), 1.0 if t >= tr else 0.3)]
    if t >= tr:
        o.append(text_pop("JA, JA, JA", 540, 1680, ease((t - tr) / 0.25), size=110, fill=AMBER))
    return "".join(o)


def s3(t, a, W, D):  # Hugo calm by the firebox, the conductor beside him
    tv = wt(W, "revisor", D * 0.6)
    o = [hugo(380, 1580, 0.5, face="joy")]
    if t >= tv:
        k = ease((t - tv) / 0.4)
        o.append(f'<g opacity="{k:.2f}">' + aurelio(780, 1520, 0.6, flip=True, face="smile") + '</g>')
    return "".join(o)


def s4(t, a, W, D):  # "I'm Aurelio. This train won't stop until someone returns what they took"
    tp = wt(W, "parará", D * 0.4)
    o = [aurelio(540, 1450, 0.75, face="smile"), pocket_watch(880, 1100, 0.6, t)]
    o.append(text_pop("AURELIO", 540, 650, ease(t / 0.3), size=120, fill=GOLD))
    if t >= tp:
        o.append(text_pop("NO PARARÁ", 540, 800, ease((t - tp) / 0.3), size=110, fill=RED))
    return "".join(o)


def s5(t, a, W, D):  # "return what?" — Lucía opens her backpack
    ta = wt(W, "abrió", D * 0.6)
    p = ease((t - ta) / 0.8) if t >= ta else 0.0
    return (backpack(540, 1250, 1.1, p) + lucia(200, 1620, 0.38, face="sad")
            + text_pop("¿DEVOLVER QUÉ?", 540, 650, ease(t / 0.3), size=90, fill="#fff"))


def s6(t, a, W, D):  # inside: a yellowed envelope she didn't put there
    k = ease(t / 0.6)
    tn = wt(W, "metido", D * 0.75)
    o = [backpack(540, 1500, 1.0, 1.0), glow(540, 1050, 380, k), envelope(540, 1000, 1.0, k, t)]
    if t >= tn:
        o.append(text_pop("NO ES SUYA", 540, 690, ease((t - tn) / 0.25), size=130, fill=RED))
    return "".join(o)


def s7(t, a, W, D):  # CTA + question
    k = ease(t / 0.5)
    return (glow(540, 1400, 380, 1.0) + envelope(540, 1400, 1.0, 1.0, t)
            + text_pop("¿QUIÉN LA METIÓ?", 540, 760, k, size=90, fill=AMBER)
            + text_pop("CONTINUARÁ...", 540, 900, ease((t - 0.6) / 0.3), size=96, fill=PINK)
            + text_pop("COMENTA", 540, 1000, ease((t - 1.2) / 0.3), size=70, fill="#fff"))


SCENES = [
    dict(bg=bg_platform_close(), fn=s0, h="Capítulo anterior"),
    dict(bg=bg_corridor(), fn=s1, h="El pasillo"),
    dict(bg=bg_corridor(), fn=s2, h="La cabina"),
    dict(bg=bg_cab(), fn=s3, h="Hugo"),
    dict(bg=bg_cab(1.0), fn=s4, h="El revisor"),
    dict(bg=bg_corridor(), fn=s5, h="La mochila"),
    dict(bg=bg_board_wall(), fn=s6, h="El sobre"),
    dict(bg=bg_cab(2.0), fn=s7, h="El último tren de Nochebuena", sub="Mañana, capítulo 4"),
]

META = dict(
    title="El último tren de Nochebuena 3: el tren NO PARARÁ",
    thumb="NO ES SUYA",
    description="El último tren de Nochebuena, capítulo 3: Lucía busca a Hugo por todo el tren y lo encuentra en la "
                "cabina, junto al revisor Aurelio. Él lo deja claro: el tren no parará hasta que alguien devuelva lo que "
                "se llevó. Y en la mochila de Lucía aparece una carta antigua que ella nunca metió. Historia original de "
                "misterio navideño por capítulos. #shorts #navidad #misterio #historias",
    tags=["el último tren de nochebuena", "nochebuena", "navidad", "misterio", "historias", "historia de misterio",
          "suspense", "serie", "capítulo 3", "tren fantasma", "tren de vapor", "historias de navidad",
          "historias cortas", "ficción", "shorts"],
    pinned="¿Quién crees que metió esa carta en la mochila? ¿Y para quién será? Te leo en comentarios. Mañana, "
           "capítulo 4: «La carta». Sígueme para no perdértelo.",
    related="El último tren de Nochebuena 2: el reloj va HACIA ATRÁS (capítulo 2)",
    made_for_kids=False,
)

facts = [
    ("Ficción original: personajes y lugares (estación de Valdenieve, Expreso 24-12) inventados; sin personas ni "
     "casos reales", "—", "no requiere verificación de datos"),
]
