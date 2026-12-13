"""PLANTA 13 · CAPÍTULO 4 — "Irene".

Serie original de ficción (ficha: studio/channels/historias/series/planta-13.md). Resumen del cap. 3 ("A mi hermana le
pasó lo mismo. En 1996."); Sole cuenta que su hermana Irene subió sola al ascensor la noche del 13/12/1996 y no volvió;
Hugo reconoce en la foto a la chica de la planta 13; en la reforma de 1997 la planta 13 desapareció de los planos; Vega
encuentra el plano original en el archivo municipal de Valdeniebla. Cliffhanger: junto al buzón del 13B, un nombre
escrito a mano: "Hugo". Misterio sin violencia.

Helpers (personajes, ascensor, espejo, fondos) copiados del cap. 3 para que el archivo sea autónomo; dibujos nuevos de
este capítulo: plano azul del edificio (con y sin planta 13), sello "REFORMA 1997", estanterías y cajas del archivo,
lupa, linterna, fila de buzones con el 13B y su etiqueta.
"""
import math
import random
from art import person
from core import ease, wt

TAG = "CAPÍTULO 4"

LINES = [
    "En el capítulo anterior, Hugo descubrió que no salía en ningún espejo... y Sole, la portera, susurró: a mi hermana le pasó lo mismo. En mil novecientos noventa y seis.",
    "Su hermana se llamaba Irene. La noche del trece de diciembre de mil novecientos noventa y seis, subió sola al ascensor... y nunca volvió a bajar.",
    "Sole le enseñó la foto. Pelo largo, cazadora vaquera, un coletero rojo. A Hugo se le heló la sangre: era la chica de la planta trece.",
    "Y Sole contó algo más: en la reforma de mil novecientos noventa y siete, la planta trece desapareció de todos los planos. Como si nunca hubiera existido.",
    "Vega no lo dudó. Esa misma tarde se metió en el archivo municipal de Valdeniebla y, en una caja polvorienta, encontró el plano original de mil novecientos noventa y seis.",
    "Allí estaba: trece plantas. Dos pisos en la última, el trece A y el trece B. Y en el dibujo de los buzones, junto al trece B, alguien había escrito un nombre a mano.",
    "Vega acercó la lupa... y se le cayó de las manos. El nombre era: Hugo.",
    "Continuará... ¡Sígueme para no perderte el capítulo cinco!",
]

TEAL, RED, GOLD, CYAN, PINK, AMBER = "#2a9d8f", "#e63946", "#ffd166", "#4cc9f0", "#f72585", "#ff9f1c"
FONT = 'font-family="DejaVu Sans" font-weight="bold"'
HUGO = dict(skin="tan", hair="short", haircol="#111", shirt=TEAL, pants="#22223b", shoes="#111")
IRENE_HAIR = "#3a3a3a"
IRENE = dict(skin="light", hair="short", haircol=IRENE_HAIR, shirt="#6c757d", pants="#495057", shoes="#212529")


# ---------------------------------------------------------------- characters
def hugo(x, y, s=1.0, **kw):
    return person(x, y, s, **{**HUGO, **kw})


def irene(x, y, s=1.0, flip=False, tilt=0, k=1.0, **kw):
    """Irene: grey (she lives in black and white), long hair, red scrunchie (the only colour on her)."""
    tr = f'translate({x},{y}) rotate({tilt}) scale({-s if flip else s},{s})'
    back = (f'<g transform="{tr}"><path d="M-128 -110 Q-150 60 -112 130 L112 130 Q150 60 128 -110 Z" fill="{IRENE_HAIR}"/>'
            f'<rect x="88" y="-150" width="46" height="28" rx="12" fill="{RED}"/></g>')
    body = person(x, y, s, flip=flip, tilt=tilt, **{**IRENE, **kw})
    return (f'<g opacity="{k:.2f}" style="filter:grayscale(1)">' + back + body + '</g>'
            + f'<g opacity="{k:.2f}" transform="{tr}"><rect x="88" y="-150" width="46" height="28" rx="12" fill="{RED}"/></g>')


# ---------------------------------------------------------------- props
def text_pop(txt, x, y, k, size=120, fill=PINK):
    return (f'<g transform="translate({x},{y}) scale({0.6 + 0.4 * k:.2f})" opacity="{k:.2f}">'
            f'<text x="0" y="0" {FONT} font-size="{size}" fill="{fill}" stroke="#111" stroke-width="9" '
            f'paint-order="stroke" text-anchor="middle">{txt}</text></g>')


def clock(x, y, txt, k=1.0, s=1.0, col=RED):
    """Digital clock (LED digits)."""
    return (f'<g transform="translate({x},{y}) scale({s})" opacity="{k:.2f}">'
            f'<rect x="-170" y="-70" width="340" height="140" rx="22" fill="#0b0b0f" stroke="#333" stroke-width="6"/>'
            f'<text x="0" y="38" font-family="DejaVu Sans Mono" font-weight="bold" font-size="96" fill="{col}" '
            f'text-anchor="middle">{txt}</text></g>')


def button(x, y, n, r=46, lit=False, ghost=1.0, glow=0.0):
    o = []
    if glow > 0:
        o.append(f'<circle cx="{x}" cy="{y}" r="{r * 2.2:.0f}" fill="{RED}" opacity="{0.25 * glow:.2f}"/>')
    o.append(f'<g opacity="{ghost:.2f}"><circle cx="{x}" cy="{y}" r="{r}" fill="{"#ffe1e1" if lit else "#c9ccd1"}" '
             f'stroke="{RED if lit else "#6c757d"}" stroke-width="{r * 0.14:.0f}"/>'
             f'<text x="{x}" y="{y + r * 0.36:.0f}" {FONT} font-size="{r * 0.95:.0f}" fill="{RED if lit else "#343a40"}" '
             f'text-anchor="middle">{n}</text></g>')
    return "".join(o)


def panel(x, y, s=1.0, show13=0.0, lit13=False, scratch=0.0, glow=0.0):
    """Brushed-steel lift panel: buttons 0..12 in two columns, 13 on top fading in; scratched warning beside it."""
    o = [f'<g transform="translate({x},{y}) scale({s})">',
         '<rect x="-150" y="-470" width="300" height="940" rx="24" fill="#adb5bd" stroke="#6c757d" stroke-width="8"/>',
         '<rect x="-130" y="-450" width="260" height="900" rx="18" fill="#ced4da"/>']
    for i in range(13):
        col, row = i % 2, i // 2
        o.append(button(-62 + col * 124, 380 - row * 112, i, r=44))
    if show13 > 0:
        o.append(button(62, -292, 13, r=46, lit=lit13, ghost=show13, glow=glow))
    if scratch > 0:
        txt = "NO LO PULSES SOLO"
        n = int(len(txt) * min(1.0, scratch))
        o.append(f'<text x="0" y="-395" font-family="DejaVu Sans" font-style="italic" font-size="27" fill="#212529" '
                 f'stroke="#f8f9fa" stroke-width="1" text-anchor="middle" transform="rotate(-5 0 -395)">{txt[:n]}</text>')
    o.append('</g>')
    return "".join(o)


def indicator(x, y, txt, s=1.0, col=AMBER, arrow=True, t=0.0):
    o = [f'<g transform="translate({x},{y}) scale({s})">',
         '<rect x="-200" y="-90" width="400" height="180" rx="20" fill="#0b0b0f" stroke="#495057" stroke-width="8"/>']
    if arrow:
        dy = (t * 120) % 40
        o.append(f'<path d="M-140 {30 - dy:.0f} l40 -50 l40 50 z" fill="{col}"/>')
    o.append(f'<text x="50" y="42" font-family="DejaVu Sans Mono" font-weight="bold" font-size="120" fill="{col}" '
             f'text-anchor="middle">{txt}</text></g>')
    return "".join(o)


def trash_bag(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-70 0 Q-90 -110 -20 -130 L-30 -160 L30 -160 '
            f'L20 -130 Q90 -110 70 0 Z" fill="#212529"/><path d="M-40 -100 Q0 -80 40 -100" stroke="#495057" '
            f'stroke-width="6" fill="none"/></g>')


def lift_doors(open_=0.0, inner=""):
    """The lift doors filling the frame (240..840 x 520..1640) sliding open over `inner` (svg drawn behind)."""
    k = ease(open_)
    w = 300 * (1 - k)
    o = ['<rect x="230" y="510" width="620" height="1140" fill="#212529"/>']
    if k > 0:
        o.append(f'<svg x="240" y="520" width="600" height="1120" viewBox="240 520 600 1120">{inner}</svg>')
    o.append(f'<rect x="240" y="520" width="{w:.0f}" height="1120" fill="#adb5bd" stroke="#6c757d" stroke-width="4"/>'
             f'<rect x="{840 - w:.0f}" y="520" width="{w:.0f}" height="1120" fill="#adb5bd" stroke="#6c757d" stroke-width="4"/>')
    return "".join(o)


def flicker(t, strength=1.0):
    on = math.sin(t * 23) + math.sin(t * 7.3) > 0.4
    return f'<rect width="1080" height="1920" fill="#000" opacity="{0.75 * strength if on else 0:.2f}"/>'


# ---------------------------------------------------------------- backgrounds
def bg_building_night(seed=4):
    """Edificio Alba at night: 12 floors of windows, sky with fog."""
    random.seed(seed)
    o = ['<defs><linearGradient id="sky13" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#03045e"/>'
         '<stop offset="1" stop-color="#240046"/></linearGradient></defs>',
         '<rect width="1080" height="1920" fill="url(#sky13)"/>']
    for _ in range(40):
        o.append(f'<circle cx="{random.randint(0, 1080)}" cy="{random.randint(0, 600)}" r="{random.choice((2, 3))}" '
                 f'fill="#fff" opacity=".6"/>')
    o.append('<rect x="260" y="560" width="560" height="1360" fill="#1b1b2f"/>'
             '<rect x="240" y="540" width="600" height="30" fill="#2b2d42"/>')
    for f in range(12):
        y = 1800 - (f + 1) * 100
        for c in range(4):
            lit = random.random() < 0.18
            o.append(f'<rect x="{300 + c * 130}" y="{y}" width="90" height="60" fill="{GOLD if lit else "#0d0d1a"}" '
                     f'opacity="{0.9 if lit else 1}"/>')
    o.append('<rect x="0" y="1830" width="1080" height="90" fill="#111"/>'
             '<rect x="0" y="1300" width="1080" height="620" fill="#7b2cbf" opacity=".08"/>')
    return "".join(o)


def floor13(k, t, blink=False):
    """A 13th floor of red windows growing on top of the building (y 500..560)."""
    if k <= 0:
        return ""
    on = (not blink) or math.sin(t * 4) > -0.2
    o = [f'<g opacity="{k:.2f}"><rect x="260" y="{560 - 100 * k:.0f}" width="560" height="{100 * k:.0f}" fill="#2b0a12"/>']
    for c in range(4):
        o.append(f'<rect x="{300 + c * 130}" y="{480 + 100 * (1 - k):.0f}" width="90" height="{60 * k:.0f}" '
                 f'fill="{RED if on else "#3a0d14"}"/>')
    if on:
        o.append(f'<ellipse cx="540" cy="510" rx="420" ry="120" fill="{RED}" opacity=".15"/>')
    o.append('</g>')
    return "".join(o)


def bg_lift(light="#fff3c4"):
    """Inside the lift: steel walls, a mirror on the back, a ceiling lamp, handrail."""
    return ('<rect width="1080" height="1920" fill="#495057"/>'
            '<path d="M0 0 L220 260 L860 260 L1080 0 Z" fill="#343a40"/>'
            f'<rect x="420" y="160" width="240" height="40" rx="20" fill="{light}"/>'
            f'<ellipse cx="540" cy="200" rx="380" ry="140" fill="{light}" opacity=".08"/>'
            '<rect x="220" y="260" width="640" height="1320" fill="#6c757d"/>'
            '<rect x="300" y="340" width="480" height="900" rx="10" fill="#8ecae6" opacity=".25" stroke="#adb5bd" stroke-width="10"/>'
            '<path d="M0 0 L220 260 L220 1580 L0 1920 Z" fill="#5c636a"/>'
            '<path d="M1080 0 L860 260 L860 1580 L1080 1920 Z" fill="#5c636a"/>'
            '<path d="M0 1920 L220 1580 L860 1580 L1080 1920 Z" fill="#2b2d42"/>'
            '<rect x="220" y="1250" width="640" height="18" rx="9" fill="#ced4da"/>')


def bg_steel():
    return ('<rect width="1080" height="1920" fill="#343a40"/>'
            + "".join(f'<line x1="0" y1="{y}" x2="1080" y2="{y + 30}" stroke="#495057" stroke-width="3" opacity=".6"/>'
                      for y in range(0, 1920, 22)))


def bg_shaft():
    """The lift shaft seen from inside: cables and rails rushing down."""
    o = ['<rect width="1080" height="1920" fill="#0b0b12"/>']
    for x in (180, 900):
        o.append(f'<rect x="{x - 20}" y="0" width="40" height="1920" fill="#2b2d42"/>')
    for x in (470, 540, 610):
        o.append(f'<line x1="{x}" y1="0" x2="{x}" y2="1920" stroke="#6c757d" stroke-width="6"/>')
    return "".join(o)


def bw_corridor():
    """Hugo's own corridor, but black and white (the 13th floor). Drawn as an svg fragment for lift_doors()."""
    o = ['<rect x="0" y="0" width="1080" height="1920" fill="#5a5a5a"/>',
         '<path d="M240 520 L460 900 L620 900 L840 520 Z" fill="#3c3c3c"/>',
         '<path d="M240 1640 L460 1300 L620 1300 L840 1640 Z" fill="#2a2a2a"/>',
         '<path d="M240 520 L460 900 L460 1300 L240 1640 Z" fill="#6e6e6e"/>',
         '<path d="M840 520 L620 900 L620 1300 L840 1640 Z" fill="#4a4a4a"/>',
         '<rect x="490" y="980" width="100" height="320" fill="#1e1e1e"/>',
         '<text x="540" y="960" font-family="DejaVu Sans" font-weight="bold" font-size="40" fill="#ddd" text-anchor="middle">13</text>',
         '<circle cx="540" cy="820" r="16" fill="#eee"/><circle cx="540" cy="820" r="60" fill="#eee" opacity=".12"/>']
    return "".join(o)


def bg_lobby_bw():
    return ('<rect width="1080" height="1920" fill="#2a2a2a"/>'
            '<rect x="0" y="1660" width="1080" height="260" fill="#1a1a1a"/>'
            + "".join(f'<rect x="{x}" y="1660" width="120" height="260" fill="#333" opacity="{.6 if (x // 120) % 2 else 0}"/>'
                      for x in range(0, 1080, 120))
            + '<rect x="200" y="470" width="680" height="1210" fill="#3a3a3a" stroke="#555" stroke-width="12"/>')



def wall_clock(x, y, r=110, h=3.2, m=0.0, k=1.0):
    """Grey analogue wall clock, stopped (hands fixed)."""
    ah, am = math.radians(h * 30 + m * 0.5 - 90), math.radians(m * 6 - 90)
    o = [f'<g opacity="{k:.2f}"><circle cx="{x}" cy="{y}" r="{r}" fill="#d9d9d9" stroke="#222" stroke-width="{r * 0.1:.0f}"/>']
    for i in range(12):
        a_ = math.radians(i * 30)
        o.append(f'<line x1="{x + math.cos(a_) * r * 0.78:.0f}" y1="{y + math.sin(a_) * r * 0.78:.0f}" '
                 f'x2="{x + math.cos(a_) * r * 0.9:.0f}" y2="{y + math.sin(a_) * r * 0.9:.0f}" stroke="#222" stroke-width="6"/>')
    o.append(f'<line x1="{x}" y1="{y}" x2="{x + math.cos(ah) * r * 0.5:.0f}" y2="{y + math.sin(ah) * r * 0.5:.0f}" '
             f'stroke="#111" stroke-width="{r * 0.09:.0f}" stroke-linecap="round"/>'
             f'<line x1="{x}" y1="{y}" x2="{x + math.cos(am) * r * 0.75:.0f}" y2="{y + math.sin(am) * r * 0.75:.0f}" '
             f'stroke="#111" stroke-width="{r * 0.05:.0f}" stroke-linecap="round"/>'
             f'<circle cx="{x}" cy="{y}" r="{r * 0.07:.0f}" fill="#111"/></g>')
    return "".join(o)


def calendar(x, y, k=1.0, s=1.0, ring=0.0):
    """Tear-off wall calendar: 13 DICIEMBRE 1996, the 13 circled in red as `ring` grows."""
    o = [f'<g transform="translate({x},{y}) scale({s * (0.7 + 0.3 * k):.2f})" opacity="{k:.2f}">',
         '<rect x="-190" y="-250" width="380" height="500" rx="14" fill="#efefef" stroke="#222" stroke-width="8"/>',
         '<rect x="-190" y="-250" width="380" height="110" rx="14" fill="#444"/>',
         '<circle cx="-90" cy="-250" r="14" fill="#222"/><circle cx="90" cy="-250" r="14" fill="#222"/>',
         f'<text x="0" y="-175" {FONT} font-size="54" fill="#eee" text-anchor="middle">DICIEMBRE</text>',
         f'<text x="0" y="90" {FONT} font-size="240" fill="#222" text-anchor="middle">13</text>',
         f'<text x="0" y="200" {FONT} font-size="80" fill="#444" text-anchor="middle">1996</text>']
    if ring > 0:
        L = 900
        o.append(f'<ellipse cx="0" cy="10" rx="160" ry="120" fill="none" stroke="{RED}" stroke-width="14" '
                 f'stroke-dasharray="{L}" stroke-dashoffset="{L * (1 - min(1.0, ring)):.0f}" transform="rotate(-8)"/>')
    o.append('</g>')
    return "".join(o)


def mirror(x, y, w=480, h=900, inner="", fog=0.0):
    """Lift mirror (steel frame) with optional reflection drawn inside."""
    return (f'<rect x="{x - w / 2 - 14}" y="{y - h / 2 - 14}" width="{w + 28}" height="{h + 28}" rx="16" fill="#adb5bd"/>'
            f'<svg x="{x - w / 2}" y="{y - h / 2}" width="{w}" height="{h}" viewBox="{x - w / 2} {y - h / 2} {w} {h}">'
            f'<rect x="{x - w / 2}" y="{y - h / 2}" width="{w}" height="{h}" fill="#5e7f93"/>'
            f'<path d="M{x - w / 2} {y + h / 2} L{x - w / 2 + 120} {y + h / 2 - 180} L{x + w / 2 - 120} {y + h / 2 - 180} '
            f'L{x + w / 2} {y + h / 2} Z" fill="#40576a"/>{inner}'
            f'<path d="M{x - w / 2 + 40} {y - h / 2} L{x - w / 2 + 140} {y - h / 2} L{x - w / 2 + 20} {y + h / 2} '
            f'L{x - w / 2 - 80} {y + h / 2} Z" fill="#fff" opacity=".12"/>'
            f'<rect x="{x - w / 2}" y="{y - h / 2}" width="{w}" height="{h}" fill="#fff" opacity="{0.5 * fog:.2f}"/></svg>')


def bg_bw_hall():
    """The 13th-floor corridor, full screen, black and white: doors 13A / 13B, stopped clocks on the wall."""
    o = ['<rect width="1080" height="1920" fill="#4a4a4a"/>',
         '<path d="M0 0 L380 620 L700 620 L1080 0 Z" fill="#2e2e2e"/>',
         '<path d="M0 1920 L380 1300 L700 1300 L1080 1920 Z" fill="#262626"/>',
         '<path d="M0 0 L380 620 L380 1300 L0 1920 Z" fill="#5c5c5c"/>',
         '<path d="M1080 0 L700 620 L700 1300 L1080 1920 Z" fill="#3c3c3c"/>',
         '<rect x="380" y="620" width="320" height="680" fill="#3a3a3a"/>',
         '<path d="M110 700 L250 760 L250 1360 L110 1480 Z" fill="#2a2a2a"/>',
         '<path d="M970 700 L830 760 L830 1360 L970 1480 Z" fill="#202020"/>',
         f'<text x="180" y="690" {FONT} font-size="44" fill="#ccc" text-anchor="middle">13A</text>',
         f'<text x="900" y="690" {FONT} font-size="44" fill="#ccc" text-anchor="middle">13B</text>',
         '<circle cx="540" cy="700" r="14" fill="#eee"/><circle cx="540" cy="700" r="70" fill="#eee" opacity=".1"/>']
    for i in range(14):  # dust in the air
        o.append(f'<circle cx="{(i * 173) % 1080}" cy="{300 + (i * 311) % 1300}" r="3" fill="#ddd" opacity=".35"/>')
    return "".join(o)


def bg_grey_wall():
    return ('<rect width="1080" height="1920" fill="#5a5a5a"/>'
            + "".join(f'<rect x="0" y="{y}" width="1080" height="4" fill="#4c4c4c"/>' for y in range(0, 1920, 90))
            + '<rect x="0" y="1640" width="1080" height="280" fill="#3a3a3a"/>')



# ---------------------------------------------------------------- new characters (cap. 3)
VEGA = dict(skin="light", hair="curly", haircol="#5a3825", shirt=GOLD, pants="#3d405b", shoes="#222", glasses=True)
SOLE = dict(skin="light", hair="buzz", haircol="#6b5b4b", shirt="#1d3557", pants="#2b2d42", shoes="#111")
SCARF = "#2d6a4f"


def vega(x, y, s=1.0, **kw):
    return person(x, y, s, **{**VEGA, **kw})


def sole(x, y, s=1.0, flip=False, tilt=0, pale=0.0, **kw):
    """Sole, the porter: green headscarf knotted at the side. `pale` drains her colour (she goes white)."""
    tr = f'translate({x},{y}) rotate({tilt}) scale({-s if flip else s},{s})'
    body = person(x, y, s, flip=flip, tilt=tilt, **{**SOLE, **kw})
    scarf = (f'<g transform="{tr}"><path d="M-130 -92 Q-136 -240 0 -234 Q136 -240 130 -92 Q104 -168 0 -172 '
             f'Q-104 -168 -130 -92z" fill="{SCARF}"/><circle cx="128" cy="-96" r="22" fill="{SCARF}"/>'
             f'<path d="M135 -90 l30 60 l-34 -8 z" fill="{SCARF}"/></g>')
    g = body + scarf
    if pale > 0:
        g = f'<g style="filter:grayscale({min(1.0, pale):.2f}) brightness({1 + 0.35 * pale:.2f})">{g}</g>'
    return g


# ---------------------------------------------------------------- new props (cap. 3)
def cross(x, y, r=70, k=1.0):
    return (f'<g opacity="{k:.2f}" stroke="{RED}" stroke-width="22" stroke-linecap="round">'
            f'<line x1="{x - r}" y1="{y - r}" x2="{x + r}" y2="{y + r}"/>'
            f'<line x1="{x + r}" y1="{y - r}" x2="{x - r}" y2="{y + r}"/></g>')


def bath_mirror(x, y, k=1.0):
    """Round bathroom mirror over a sink, empty."""
    return (f'<g opacity="{k:.2f}"><circle cx="{x}" cy="{y}" r="150" fill="#dee2e6"/>'
            f'<circle cx="{x}" cy="{y}" r="132" fill="#a9c7d8"/>'
            f'<path d="M{x - 80} {y - 90} L{x - 30} {y - 110} L{x - 110} {y + 40} Z" fill="#fff" opacity=".35"/>'
            f'<rect x="{x - 130}" y="{y + 175}" width="260" height="60" rx="26" fill="#f8f9fa"/>'
            f'<rect x="{x - 8}" y="{y + 150}" width="16" height="34" fill="#adb5bd"/></g>')


def shop_window(x, y, k=1.0):
    """Bakery window: awning, loaves behind the glass, no Hugo."""
    o = [f'<g opacity="{k:.2f}"><rect x="{x - 160}" y="{y - 150}" width="320" height="300" fill="#ffe8cc" stroke="#7f5539" stroke-width="10"/>']
    for i in range(5):
        o.append(f'<path d="M{x - 160 + i * 64} {y - 150} h64 l-10 -50 h-44 z" fill="{RED if i % 2 else "#fff"}"/>')
    for i in range(3):
        o.append(f'<ellipse cx="{x - 90 + i * 90}" cy="{y + 90}" rx="40" ry="22" fill="#d4a373"/>')
    o.append(f'<path d="M{x - 130} {y - 130} L{x - 70} {y - 130} L{x - 140} {y + 120} Z" fill="#fff" opacity=".4"/>'
             f'<text x="{x}" y="{y - 20}" {FONT} font-size="36" fill="#7f5539" text-anchor="middle">PANADERÍA</text></g>')
    return "".join(o)


def selfie_phone(x, y, k=1.0, t=0.0):
    """Phone in selfie mode: the room behind is shown, nobody in it."""
    blink = 1.0 if math.sin(t * 6) > 0 else 0.3
    return (f'<g opacity="{k:.2f}"><rect x="{x - 120}" y="{y - 220}" width="240" height="440" rx="34" fill="#111"/>'
            f'<rect x="{x - 104}" y="{y - 190}" width="208" height="370" rx="10" fill="#9bb1c4"/>'
            f'<rect x="{x - 104}" y="{y + 60}" width="208" height="120" fill="#6d7f91"/>'
            f'<rect x="{x - 60}" y="{y - 120}" width="70" height="110" fill="#c0ced9"/>'
            f'<circle cx="{x}" cy="{y + 150}" r="22" fill="#fff" stroke="#adb5bd" stroke-width="5"/>'
            f'<circle cx="{x + 80}" cy="{y - 172}" r="8" fill="{RED}" opacity="{blink:.2f}"/></g>')


def bg_morning():
    """Morning light: soft blue wall with a window."""
    return ('<rect width="1080" height="1920" fill="#cfe3f0"/>'
            '<rect x="0" y="1500" width="1080" height="420" fill="#9fb8c8"/>'
            '<rect x="760" y="160" width="240" height="300" fill="#fff8e1" stroke="#fff" stroke-width="14"/>'
            '<line x1="880" y1="160" x2="880" y2="460" stroke="#fff" stroke-width="10"/>'
            '<ellipse cx="880" cy="320" rx="360" ry="260" fill="#fff8e1" opacity=".25"/>')


def bg_room():
    """Hugo's room: posters, bed edge, desk lamp."""
    return ('<rect width="1080" height="1920" fill="#3d5a80"/>'
            '<rect x="0" y="1560" width="1080" height="360" fill="#293241"/>'
            f'<rect x="90" y="300" width="220" height="300" fill="{TEAL}" transform="rotate(-4 200 450)"/>'
            f'<text x="200" y="470" {FONT} font-size="90" fill="#fff" text-anchor="middle" transform="rotate(-4 200 450)">7ºA</text>'
            '<rect x="770" y="260" width="200" height="260" fill="#ee6c4d" transform="rotate(5 870 390)"/>'
            '<ellipse cx="540" cy="200" rx="420" ry="160" fill="#fff" opacity=".06"/>')


def portal_mirror(x=540, y=860, w=620, h=1000, inner="", k=1.0):
    """Big gilt-framed mirror of the lobby."""
    return (f'<g opacity="{k:.2f}"><rect x="{x - w / 2 - 34}" y="{y - h / 2 - 34}" width="{w + 68}" height="{h + 68}" rx="30" '
            f'fill="#b08d57" stroke="#7f5539" stroke-width="10"/>'
            f'<svg x="{x - w / 2}" y="{y - h / 2}" width="{w}" height="{h}" viewBox="{x - w / 2} {y - h / 2} {w} {h}">'
            f'<rect x="{x - w / 2}" y="{y - h / 2}" width="{w}" height="{h}" fill="#7d9aa8"/>'
            f'<rect x="{x - w / 2}" y="{y + h / 2 - 220}" width="{w}" height="220" fill="#5d7480"/>'
            f'{inner}<path d="M{x - w / 2 + 50} {y - h / 2} L{x - w / 2 + 170} {y - h / 2} L{x - w / 2 + 20} {y + h / 2} '
            f'L{x - w / 2 - 100} {y + h / 2} Z" fill="#fff" opacity=".14"/></svg></g>')


def bg_portal():
    """Lobby of Edificio Alba: tiled floor, mailboxes on the left wall, warm light."""
    o = ['<rect width="1080" height="1920" fill="#6b4f3a"/>',
         '<rect x="0" y="1560" width="1080" height="360" fill="#2b2118"/>']
    for i in range(9):
        for j in range(3):
            if (i + j) % 2:
                o.append(f'<rect x="{i * 120}" y="{1560 + j * 120}" width="120" height="120" fill="#e9e1d4" opacity=".25"/>')
    o.append('<ellipse cx="540" cy="400" rx="460" ry="120" fill="#ffd166" opacity=".12"/>')
    return "".join(o)


def broom(x, y, tilt=0, k=1.0):
    return (f'<g opacity="{k:.2f}" transform="translate({x},{y}) rotate({tilt})">'
            f'<rect x="-9" y="-520" width="18" height="520" rx="9" fill="#9c6644"/>'
            f'<path d="M-70 0 L70 0 L95 120 L-95 120 Z" fill="#e9c46a"/>'
            + "".join(f'<line x1="{-80 + i * 20}" y1="30" x2="{-90 + i * 22}" y2="118" stroke="#b08d57" stroke-width="5"/>'
                      for i in range(9)) + '</g>')


def old_photo(x, y, k=1.0, s=1.0, tilt=-6):
    """Old black-and-white photo: a girl (Irene, unnamed here) with a red scrunchie; date written underneath."""
    inner = irene(0, 40, 0.55, k=1.0, face="smile", hands=((-150, 150), (150, 150)))
    return (f'<g opacity="{k:.2f}" transform="translate({x},{y}) rotate({tilt}) scale({s * (0.8 + 0.2 * k):.2f})">'
            f'<rect x="-210" y="-260" width="420" height="520" fill="#f1ece0" stroke="#999" stroke-width="4"/>'
            f'<rect x="-180" y="-230" width="360" height="380" fill="#777"/>'
            f'<svg x="-180" y="-230" width="360" height="380" viewBox="-180 -230 360 380">{inner}</svg>'
            f'<text x="0" y="220" font-family="DejaVu Sans" font-style="italic" font-size="40" fill="#333" '
            f'text-anchor="middle">diciembre 1996</text></g>')



# ---------------------------------------------------------------- new props (cap. 4)
BLUE, BLUE2, INK = "#1d4e89", "#2f6fb3", "#dbe9f6"


def blueprint(x, y, s=1.0, floors=13, erase13=0.0, k=1.0, hi13=0.0):
    """Blueprint of Edificio Alba (side elevation). Floor 13 fades with `erase13`; `hi13` rings it in red."""
    o = [f'<g opacity="{k:.2f}" transform="translate({x},{y}) scale({s})">',
         '<rect x="-400" y="-640" width="800" height="1280" fill="#1d4e89" stroke="#0b2545" stroke-width="10"/>']
    for gx in range(-400, 401, 80):
        o.append(f'<line x1="{gx}" y1="-640" x2="{gx}" y2="640" stroke="{BLUE2}" stroke-width="2"/>')
    for gy in range(-640, 641, 80):
        o.append(f'<line x1="-400" y1="{gy}" x2="400" y2="{gy}" stroke="{BLUE2}" stroke-width="2"/>')
    o.append(f'<text x="0" y="-580" font-family="DejaVu Sans Mono" font-weight="bold" font-size="40" fill="{INK}" '
             f'text-anchor="middle">EDIFICIO ALBA · ALZADO</text>')
    base, fh = 540, 78
    for f in range(min(floors, 12)):
        yy = base - (f + 1) * fh
        o.append(f'<rect x="-240" y="{yy}" width="480" height="{fh}" fill="none" stroke="{INK}" stroke-width="4"/>'
                 f'<text x="-270" y="{yy + 52}" font-family="DejaVu Sans Mono" font-size="30" fill="{INK}" '
                 f'text-anchor="end">{f + 1}</text>')
    if floors >= 13:
        yy = base - 13 * fh
        op = max(0.0, 1 - erase13)
        o.append(f'<g opacity="{op:.2f}"><rect x="-240" y="{yy}" width="480" height="{fh}" fill="none" stroke="{INK}" '
                 f'stroke-width="4"/><line x1="0" y1="{yy}" x2="0" y2="{yy + fh}" stroke="{INK}" stroke-width="3"/>'
                 f'<text x="-120" y="{yy + 52}" font-family="DejaVu Sans Mono" font-size="34" fill="{INK}" text-anchor="middle">13A</text>'
                 f'<text x="120" y="{yy + 52}" font-family="DejaVu Sans Mono" font-size="34" fill="{INK}" text-anchor="middle">13B</text>'
                 f'<text x="-270" y="{yy + 52}" font-family="DejaVu Sans Mono" font-size="30" fill="{INK}" text-anchor="end">13</text></g>')
        if hi13 > 0:
            L = 1500
            o.append(f'<ellipse cx="0" cy="{yy + fh / 2}" rx="300" ry="80" fill="none" stroke="{RED}" stroke-width="12" '
                     f'stroke-dasharray="{L}" stroke-dashoffset="{L * (1 - min(1.0, hi13)):.0f}"/>')
    o.append(f'<rect x="-260" y="{base}" width="520" height="14" fill="{INK}"/>'
             f'<text x="0" y="610" font-family="DejaVu Sans Mono" font-size="32" fill="{INK}" text-anchor="middle">'
             f'C/ DEL RELOJERO 13 · VALDENIEBLA</text></g>')
    return "".join(o)


def stamp(x, y, txt, k=1.0, col=RED, tilt=-12):
    sc = 1.6 - 0.6 * k
    return (f'<g opacity="{k:.2f}" transform="translate({x},{y}) rotate({tilt}) scale({sc:.2f})">'
            f'<rect x="-250" y="-70" width="500" height="140" rx="16" fill="none" stroke="{col}" stroke-width="12"/>'
            f'<text x="0" y="28" {FONT} font-size="76" fill="{col}" text-anchor="middle">{txt}</text></g>')


def bg_archive():
    """Municipal archive: dark shelves full of boxes, a hanging lamp."""
    o = ['<rect width="1080" height="1920" fill="#2b2118"/>',
         '<rect x="0" y="1620" width="1080" height="300" fill="#1a140e"/>']
    random.seed(7)
    for row in range(5):
        y = 260 + row * 280
        o.append(f'<rect x="40" y="{y + 210}" width="1000" height="22" fill="#5c4033"/>')
        x = 60
        while x < 1000:
            w = random.randint(110, 170)
            c = random.choice(("#a68a64", "#8b6f47", "#c2a878", "#7f5539"))
            o.append(f'<rect x="{x}" y="{y + 70}" width="{w - 12}" height="140" fill="{c}"/>'
                     f'<rect x="{x + 20}" y="{y + 110}" width="{w - 52}" height="36" fill="#efe6d0" opacity=".7"/>')
            x += w
    o.append('<line x1="540" y1="0" x2="540" y2="120" stroke="#111" stroke-width="6"/>'
             '<path d="M470 120 L610 120 L580 170 L500 170 Z" fill="#333"/>'
             '<ellipse cx="540" cy="300" rx="460" ry="300" fill="#ffd166" opacity=".08"/>')
    return "".join(o)


def file_box(x, y, k=1.0, lid=0.0):
    """Dusty archive box labelled 1996; the lid lifts with `lid`."""
    return (f'<g opacity="{k:.2f}" transform="translate({x},{y})">'
            f'<rect x="-200" y="-120" width="400" height="240" fill="#a68a64" stroke="#5c4033" stroke-width="8"/>'
            f'<rect x="-120" y="-60" width="240" height="80" fill="#efe6d0"/>'
            f'<text x="0" y="0" font-family="DejaVu Sans Mono" font-weight="bold" font-size="44" fill="#333" '
            f'text-anchor="middle">ALBA 1996</text>'
            f'<g transform="translate(0,{-120 - 160 * lid:.0f}) rotate({-25 * lid:.1f})">'
            f'<rect x="-215" y="-30" width="430" height="40" fill="#8b6f47" stroke="#5c4033" stroke-width="6"/></g>'
            + "".join(f'<circle cx="{-170 + i * 47}" cy="{-140 - (i % 3) * 30 - 60 * lid:.0f}" r="5" fill="#ddd" '
                      f'opacity="{0.4 * lid:.2f}"/>' for i in range(8))
            + '</g>')


def flashlight_beam(x, y, k=1.0):
    return (f'<g opacity="{k:.2f}"><path d="M{x} {y} L{x - 380} {y - 700} L{x + 120} {y - 760} Z" fill="#fff8d6" '
            f'opacity=".22"/><rect x="{x - 30}" y="{y - 20}" width="60" height="120" rx="12" fill="#222" '
            f'transform="rotate(20 {x} {y})"/></g>')


def mailboxes(x, y, s=1.0, k=1.0, name="", reveal=0.0, glow=0.0):
    """Row of mailboxes drawn on the 1996 plan (blueprint ink); 13B has a hand-written label."""
    o = [f'<g opacity="{k:.2f}" transform="translate({x},{y}) scale({s})">',
         '<rect x="-430" y="-260" width="860" height="520" fill="#1d4e89" stroke="#0b2545" stroke-width="10"/>',
         f'<text x="0" y="-200" font-family="DejaVu Sans Mono" font-weight="bold" font-size="38" fill="{INK}" '
         f'text-anchor="middle">BUZONES · PORTAL</text>']
    labels = ("11A", "11B", "12A", "12B", "13A", "13B")
    for i, lb in enumerate(labels):
        bx = -390 + i * 132
        hot = lb == "13B"
        o.append(f'<rect x="{bx}" y="-140" width="116" height="200" fill="none" stroke="{GOLD if hot and glow else INK}" '
                 f'stroke-width="{8 if hot and glow else 4}"/>'
                 f'<rect x="{bx + 20}" y="-110" width="76" height="14" fill="{INK}"/>'
                 f'<text x="{bx + 58}" y="20" font-family="DejaVu Sans Mono" font-size="32" fill="{INK}" '
                 f'text-anchor="middle">{lb}</text>')
    if name:
        n = int(len(name) * min(1.0, reveal))
        o.append(f'<rect x="200" y="90" width="230" height="110" fill="#efe6d0" transform="rotate(-4 315 145)"/>'
                 f'<text x="315" y="168" font-family="DejaVu Sans" font-style="italic" font-weight="bold" font-size="66" '
                 f'fill="#222" text-anchor="middle" transform="rotate(-4 315 145)">{name[:n]}</text>'
                 f'<path d="M335 70 L320 30" stroke="{INK}" stroke-width="4"/>')
    o.append('</g>')
    return "".join(o)


def magnifier(x, y, r=170, k=1.0, inner="", tilt=0):
    """Magnifying glass; `inner` is drawn clipped inside the lens (already in screen coordinates)."""
    return (f'<g opacity="{k:.2f}"><defs><clipPath id="lens{int(x)}{int(y)}"><circle cx="{x}" cy="{y}" r="{r}"/></clipPath></defs>'
            f'<g clip-path="url(#lens{int(x)}{int(y)})"><rect x="{x - r}" y="{y - r}" width="{2 * r}" height="{2 * r}" '
            f'fill="#efe6d0"/>{inner}</g>'
            f'<circle cx="{x}" cy="{y}" r="{r}" fill="#bde0fe" opacity=".12"/>'
            f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="#222" stroke-width="22"/>'
            f'<g transform="rotate({45 + tilt} {x} {y})"><rect x="{x + r}" y="{y - 22}" width="230" height="44" rx="20" '
            f'fill="#7f5539"/></g></g>')


# ---------------------------------------------------------------- scenes
def s0(t, a, W, D):  # recap: Sole pale before the lobby mirror, "1996"
    th = wt(W, "hermana", D * 0.6)
    inner = sole(380, 1100, 0.5, pale=1.0, face="shock", hands=((-150, 140), (150, 140)))
    o = [portal_mirror(540, 860, 600, 820, inner=inner),
         sole(300, 1640, 0.62, pale=1.0, face="shock", hands=((-150, 140), (210, 40))),
         hugo(780, 1640, 0.6, flip=True, face="sad", hands=((-150, 140), (150, 140)))]
    if t >= th:
        o.append(flicker(t, 0.25))
        o.append(text_pop("«MI HERMANA… 1996»", 540, 1870, ease((t - th) / 0.4), size=78, fill="#fff"))
    return "".join(o)


def s1(t, a, W, D):  # Irene, 13/12/1996, alone in the lift, never came down
    ti, tf, tn = wt(W, "Irene", D * 0.15), wt(W, "trece", D * 0.3), wt(W, "nunca", D * 0.75)
    o = [floor13(1.0, t, blink=True)]
    if t >= ti:
        k = 1.0 if t < tn else max(0.0, 1 - (t - tn) / 1.2)
        o.append(irene(540, 1320, 0.7, k=k * ease((t - ti) / 0.5), face="smile", hands=((-150, 140), (150, 140))))
        o.append(text_pop("IRENE", 540, 760, ease((t - ti) / 0.4), size=150, fill=RED))
    if t >= tf:
        o.append(clock(540, 1820, "13·12·96", ease((t - tf) / 0.4), 0.9))
    if t >= tn:
        o.append(flicker(t, 0.3))
        o.append(text_pop("NUNCA VOLVIÓ", 540, 1660, ease((t - tn) / 0.4), size=100, fill="#fff"))
    return "".join(o)


def s2(t, a, W, D):  # the photo: red scrunchie -> it's the girl from floor 13
    tc, th = wt(W, "coletero", D * 0.4), wt(W, "heló", D * 0.65)
    o = [old_photo(540, 760, ease(t / 0.5), 1.25, tilt=-3)]
    if t >= tc:
        L = 700
        o.append(f'<circle cx="615" cy="705" r="75" fill="none" stroke="{RED}" stroke-width="12" '
                 f'stroke-dasharray="{L}" stroke-dashoffset="{L * (1 - ease((t - tc) / 0.6)):.0f}"/>')
    o.append(hugo(540, 1640, 0.62, face="shock" if t >= th else "sad", hands=((-160, -60), (160, -60))
                  if t >= th else ((-150, 140), (150, 140))))
    if t >= th:
        o.append(flicker(t, 0.2))
        o.append(text_pop("¡ES ELLA!", 540, 1300, ease((t - th) / 0.3), size=130, fill=RED))
    return "".join(o)


def s3(t, a, W, D):  # 1997 reform: floor 13 vanishes from the plans
    tr, td = wt(W, "reforma", D * 0.2), wt(W, "desapareció", D * 0.45)
    er = ease(max(0.0, (t - td) / 1.2)) if t >= td else 0.0
    o = [blueprint(540, 1000, 0.9, erase13=er)]
    if t >= tr:
        o.append(stamp(560, 1700, "REFORMA 1997", ease((t - tr) / 0.35)))
    if t >= td + 1.2:
        o.append(text_pop("¿PLANTA 13?", 540, 1840, ease((t - td - 1.2) / 0.4), size=110, fill=GOLD))
    return "".join(o)


def s4(t, a, W, D):  # Vega in the municipal archive, dusty box, original plan
    ta, tc, tp = wt(W, "archivo", D * 0.25), wt(W, "caja", D * 0.55), wt(W, "plano", D * 0.75)
    lid = ease((t - tc) / 0.8) if t >= tc else 0.0
    o = [flashlight_beam(820, 1500, 1.0),
         file_box(540, 1500, 1.0, lid=lid),
         vega(230, 1560, 0.6, face="shock" if t >= tp else "smile", hands=((-150, 140), (200, -20)))]
    if t >= ta:
        o.append(text_pop("ARCHIVO MUNICIPAL", 540, 560, ease((t - ta) / 0.4), size=78, fill=GOLD))
    if t >= tp:
        k = ease((t - tp) / 0.6)
        o.append(f'<g transform="translate(560,{1180 - 180 * k:.0f}) rotate(-6) scale({0.4 + 0.25 * k:.2f})">'
                 + blueprint(0, 0, 1.0, k=k) + '</g>')
        o.append(text_pop("PLANO ORIGINAL · 1996", 540, 1860, k, size=72, fill=INK))
    return "".join(o)


def s5(t, a, W, D):  # thirteen floors, 13A/13B, mailboxes, a hand-written name
    t13, tb, tn = wt(W, "trece", D * 0.1), wt(W, "buzones", D * 0.55), wt(W, "nombre", D * 0.85)
    o = []
    if t < tb:
        o.append(blueprint(540, 1000, 0.9, hi13=ease((t - t13) / 0.8) if t >= t13 else 0.0))
        if t >= t13:
            o.append(text_pop("13 PLANTAS", 540, 1800, ease((t - t13) / 0.4), size=110, fill=RED))
    else:
        o.append(mailboxes(540, 860, 1.1, ease((t - tb) / 0.4), name="?????" if t >= tn else "",
                           reveal=1.0, glow=1.0 if t >= tn else 0.0))
        o.append(vega(540, 1640, 0.55, face="sad", hands=((-150, 140), (150, 140))))
        if t >= tn:
            o.append(text_pop("UN NOMBRE…", 540, 1860, ease((t - tn) / 0.4), size=100, fill=GOLD))
    return "".join(o)


def s6(t, a, W, D):  # the magnifier: "Hugo"
    tc, th = wt(W, "cayó", D * 0.45), wt(W, "Hugo", D * 0.8)
    rev = ease((t - th + 0.6) / 0.6) if t >= th - 0.6 else 0.0
    o = [mailboxes(540, 760, 1.1, 1.0, name="Hugo", reveal=rev if rev > 0 else 0.0, glow=1.0)]
    if t < tc:
        lens = (f'<text x="886" y="905" font-family="DejaVu Sans" font-style="italic" font-weight="bold" font-size="120" '
                f'fill="#222" text-anchor="middle" opacity=".25">H…</text>')
        o.append(magnifier(886, 880, 150, 1.0, inner=lens))
    else:
        fall = ease(min(1.0, (t - tc) / 0.6))
        o.append(f'<g transform="translate(0,{700 * fall:.0f}) rotate({60 * fall:.0f} 886 880)">'
                 + magnifier(886, 880, 150, 1 - 0.5 * fall) + '</g>')
    o.append(vega(330, 1640, 0.6, face="shock" if t >= tc else "sad", hands=((-160, -60), (160, -60))))
    o.append(hugo(760, 1640, 0.6, flip=True, face="shock" if t >= th else "sad", hands=((-150, 140), (150, 140))))
    if t >= th:
        o.append(flicker(t, 0.3))
        o.append(text_pop("«HUGO»", 540, 1260, ease((t - th) / 0.3), size=170, fill=RED))
    return "".join(o)


def s7(t, a, W, D):  # CTA
    k = ease(t / 0.5)
    return (floor13(1.0, t, blink=True)
            + mailboxes(540, 1260, 0.7, k, name="Hugo", reveal=1.0, glow=1.0)
            + text_pop("PLANTA 13", 540, 1600, k, size=140, fill=RED)
            + text_pop("CONTINUARÁ...", 540, 1760, k, size=96, fill=PINK))


SCENES = [
    dict(bg=bg_portal(), fn=s0, h="En el capítulo 3..."),
    dict(bg=bg_building_night(13), fn=s1, h="Irene"),
    dict(bg=bg_lobby_bw(), fn=s2, h="La foto"),
    dict(bg=bg_steel(), fn=s3, h="La reforma de 1997"),
    dict(bg=bg_archive(), fn=s4, h="El archivo"),
    dict(bg=bg_archive(), fn=s5, h="El plano de 1996"),
    dict(bg=bg_archive(), fn=s6, h="Un nombre"),
    dict(bg=bg_building_night(13), fn=s7, h="Planta 13", sub="Capítulo 5, muy pronto"),
]

META = dict(
    title="Planta 13 · Capítulo 4: Encontraron el plano prohibido… y en el buzón del 13B ponía su nombre",
    thumb="EL BUZÓN LLEVA SU NOMBRE",
    description="Sole, la portera, cuenta por fin la verdad: su hermana Irene subió sola al ascensor la noche del 13 de "
                "diciembre de 1996 y nunca volvió. Hugo la reconoce en la foto: es la chica de la planta 13. En la "
                "reforma de 1997 la planta desapareció de todos los planos… pero Vega encuentra el original en el "
                "archivo municipal. Y junto al buzón del 13B, escrito a mano, hay un nombre: Hugo. Capítulo 4 de "
                "«Planta 13», una historia original de misterio por entregas. ¡Sígueme para no perderte el capítulo 5! "
                "#shorts #misterio #historias #suspense #historiaporcapitulos",
    tags=["misterio", "historias", "historia de misterio", "suspense", "serie", "capítulo 4", "planta 13",
          "irene", "plano", "archivo", "1996", "historias cortas", "ficción", "shorts"],
    made_for_kids=False,
)

facts = [
    ("Ficción original: personajes, edificio y ciudad (Valdeniebla) inventados; sin personas ni casos reales", "—",
     "no requiere verificación de datos"),
]
