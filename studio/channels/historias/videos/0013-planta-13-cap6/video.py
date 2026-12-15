"""PLANTA 13 · CAPÍTULO 6 — "Dos a la vez".

Serie original de ficción (ficha: studio/channels/historias/series/planta-13.md). Resumen del cap. 5 (a las cinco de
la tarde el botón 13 se encendió solo y algo empezó a bajar); el ascensor llega vacío y en el espejo empañado alguien
ha escrito con el dedo "DOS A LA VEZ"; Vega entiende la regla (uno dentro de la planta 13 y otro en el ascensor real,
pulsando el 13 a la vez); Sole revela que la noche del 13/12/1996 el abuelo Hugo había prometido subir con Irene y no
llegó: por eso Irene esperaba "a un Hugo". Sole decide subir con Hugo esa noche y Vega debe quedarse en casa.
Cliffhanger: a las 00:13, en el rellano de la 7ª, el ascensor pasa de largo subiendo… y por el cristal de la puerta
ven a Vega, sola, con el cuaderno de Irene, pulsando el 13. Sin violencia.

Helpers copiados del cap. 5 para que el archivo sea autónomo; dibujos nuevos de este capítulo: letras escritas con el
dedo en el vaho del espejo (con gotas), esquema "uno a cada lado" (panel gris de la planta 13 + panel real), lágrimas
de Sole, rellano de la 7ª de noche con puerta de ascensor con mirilla de cristal y cabina iluminada que pasa subiendo,
primer plano de la mirilla con Vega dentro.
"""
import math
import random
from art import person
from core import ease, wt

TAG = "CAPÍTULO 6"

LINES = [
    "En el capítulo anterior, a las cinco de la tarde, el botón trece se encendió solo... y algo empezó a bajar desde la planta trece.",
    "Las puertas se abrieron. El ascensor estaba vacío. Pero el espejo estaba empañado... y alguien había escrito con el dedo: dos a la vez.",
    "Vega lo entendió la primera. Para sacar a alguien de allí, hay que pulsar el trece a la vez: uno dentro de la planta, y otro aquí abajo.",
    "Sole leyó el espejo y se echó a llorar. Aquella noche, tu abuelo iba a subir con Irene. Se lo había prometido. Pero no llegó.",
    "Por eso Irene esperaba a un Hugo. Esta noche subo yo contigo, dijo Sole. Y tú, Vega, te quedas en casa.",
    "A las doce y trece, Hugo y Sole esperaban en el rellano del séptimo. Pero el ascensor no se paró. Pasó de largo, subiendo.",
    "Por el cristal de la puerta, Hugo lo vio. Dentro iba Vega. Sola. Con el cuaderno de Irene... pulsando el trece.",
    "Continuará... ¡Sígueme para no perderte el capítulo siete, el gran final!",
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



# ---------------------------------------------------------------- new props (cap. 5)
GRANDPA = dict(skin="tan", hair="buzz", haircol="#d9d9d9", shirt="#7f5539", pants="#3d405b", shoes="#222", glasses=True)
NOTE_BLUE = "#264b8c"


def phone_call(x, y, k=1.0, t=0.0, label="MAMÁ"):
    """Phone held up, calling; sound rings pulse beside it."""
    o = [f'<g opacity="{k:.2f}" transform="translate({x},{y})">',
         '<rect x="-80" y="-150" width="160" height="300" rx="26" fill="#111"/>',
         '<rect x="-66" y="-130" width="132" height="250" rx="12" fill="#2b2d42"/>',
         f'<text x="0" y="-60" {FONT} font-size="30" fill="#fff" text-anchor="middle">{label}</text>',
         '<circle cx="0" cy="20" r="34" fill="#2a9d8f"/>',
         '<path d="M-14 8 q14 -14 28 0 l-6 10 q-8 -6 -16 0 z" fill="#fff"/>']
    for i in range(3):
        r = 120 + ((t * 90 + i * 50) % 150)
        o.append(f'<path d="M{r * 0.7:.0f} {-r * 0.7:.0f} A{r:.0f} {r:.0f} 0 0 1 {r * 0.7:.0f} {r * 0.7:.0f}" fill="none" '
                 f'stroke="#fff" stroke-width="6" opacity="{max(0.0, 0.5 - (r - 120) / 300):.2f}"/>')
    o.append('</g>')
    return "".join(o)


def speech(x, y, txt, k=1.0, w=720, size=54, fill="#fff", ink="#111"):
    return (f'<g opacity="{k:.2f}" transform="translate({x},{y}) scale({0.7 + 0.3 * k:.2f})">'
            f'<rect x="{-w / 2}" y="-70" width="{w}" height="140" rx="40" fill="{fill}" stroke="#111" stroke-width="6"/>'
            f'<path d="M-40 66 L-90 130 L10 66 Z" fill="{fill}" stroke="#111" stroke-width="6"/>'
            f'<rect x="-48" y="58" width="60" height="14" fill="{fill}"/>'
            f'<text x="0" y="{size * 0.36:.0f}" {FONT} font-size="{size}" fill="{ink}" text-anchor="middle">{txt}</text></g>')


def grandpa_portrait(x, y, k=1.0, s=1.0, tilt=4, fade=0.0):
    """Framed portrait of grandpa Hugo (grey hair, glasses, brown jumper); plaque '13B'."""
    inner = person(0, 60, 0.62, face="smile", hands=((-150, 150), (150, 150)), **GRANDPA)
    flt = f' style="filter:sepia({fade:.2f})"' if fade else ""
    return (f'<g opacity="{k:.2f}" transform="translate({x},{y}) rotate({tilt}) scale({s * (0.85 + 0.15 * k):.2f})">'
            f'<rect x="-230" y="-280" width="460" height="540" rx="10" fill="#7f5539" stroke="#5c4033" stroke-width="10"/>'
            f'<rect x="-195" y="-245" width="390" height="410" fill="#e9d8a6"/>'
            f'<g{flt}><svg x="-195" y="-245" width="390" height="410" viewBox="-195 -245 390 410">{inner}</svg></g>'
            f'<rect x="-110" y="185" width="220" height="56" rx="8" fill="#d4a373"/>'
            f'<text x="0" y="228" {FONT} font-size="40" fill="#3a2a1a" text-anchor="middle">HUGO · 13B</text></g>')


def moving_box(x, y, w=240, h=170, txt="", k=1.0):
    return (f'<g opacity="{k:.2f}"><rect x="{x - w / 2}" y="{y - h}" width="{w}" height="{h}" fill="#c69c6d" '
            f'stroke="#8b6f47" stroke-width="6"/><rect x="{x - 14}" y="{y - h}" width="28" height="{h}" fill="#e9c46a" opacity=".6"/>'
            + (f'<text x="{x}" y="{y - h / 2 + 14}" font-family="DejaVu Sans Mono" font-weight="bold" font-size="34" '
               f'fill="#3a2a1a" text-anchor="middle">{txt}</text>' if txt else "") + '</g>')


def bg_storage(swing=0.0):
    """Storage room (trastero): bare bulb, cardboard boxes stacked, old bicycle wheel, concrete floor."""
    bx = 540 + 40 * math.sin(swing)
    o = ['<rect width="1080" height="1920" fill="#3a3a40"/>',
         '<rect x="0" y="1560" width="1080" height="360" fill="#25252a"/>',
         f'<line x1="540" y1="0" x2="{bx:.0f}" y2="240" stroke="#111" stroke-width="5"/>',
         f'<circle cx="{bx:.0f}" cy="270" r="34" fill="#fff3c4"/>',
         f'<ellipse cx="{bx:.0f}" cy="600" rx="520" ry="520" fill="#fff3c4" opacity=".07"/>',
         '<circle cx="900" cy="1180" r="130" fill="none" stroke="#6c757d" stroke-width="12"/>',
         '<line x1="900" y1="1050" x2="900" y2="1310" stroke="#6c757d" stroke-width="4"/>',
         '<line x1="770" y1="1180" x2="1030" y2="1180" stroke="#6c757d" stroke-width="4"/>']
    random.seed(21)
    for i in range(6):
        x, y = 60 + i * 170, 1560 - (i % 2) * 40
        o.append(f'<rect x="{x}" y="{y - 160}" width="150" height="160" fill="{random.choice(("#8b6f47", "#a68a64"))}" opacity=".7"/>')
    return "".join(o)


def grandpa_box(x, y, k=1.0, lid=0.0):
    """Cardboard box labelled ABUELO; lid opens; inside: old photos and a stopped pocket watch."""
    o = [f'<g opacity="{k:.2f}" transform="translate({x},{y})">']
    if lid > 0:
        o.append('<rect x="-150" y="-200" width="150" height="110" fill="#f1ece0" transform="rotate(-12 -75 -145)"/>'
                 '<rect x="-135" y="-185" width="120" height="70" fill="#888" transform="rotate(-12 -75 -145)"/>'
                 '<circle cx="90" cy="-160" r="56" fill="#d4a373" stroke="#8b6f47" stroke-width="8"/>'
                 '<circle cx="90" cy="-160" r="42" fill="#fdf6e3"/>'
                 '<line x1="90" y1="-160" x2="90" y2="-192" stroke="#222" stroke-width="5"/>'
                 '<line x1="90" y1="-160" x2="112" y2="-150" stroke="#222" stroke-width="4"/>'
                 '<circle cx="90" cy="-224" r="10" fill="none" stroke="#8b6f47" stroke-width="5"/>')
    o.append('<rect x="-230" y="-130" width="460" height="260" fill="#b08d57" stroke="#7f5539" stroke-width="8"/>'
             '<rect x="-130" y="-60" width="260" height="80" fill="#efe6d0"/>'
             '<text x="0" y="0" font-family="DejaVu Sans" font-style="italic" font-weight="bold" font-size="48" '
             'fill="#333" text-anchor="middle">Abuelo</text>')
    o.append(f'<g transform="translate(-230,-130) rotate({-70 * lid:.1f})"><rect x="0" y="-26" width="230" height="30" '
             f'fill="#8b6f47"/></g><g transform="translate(230,-130) rotate({70 * lid:.1f})"><rect x="-230" y="-26" '
             f'width="230" height="30" fill="#8b6f47"/></g></g>')
    return "".join(o)


def notebook_closed(x, y, k=1.0, s=1.0, tilt=-6, glow=0.0):
    o = [f'<g opacity="{k:.2f}" transform="translate({x},{y}) rotate({tilt}) scale({s})">']
    if glow:
        o.append(f'<ellipse cx="0" cy="0" rx="300" ry="360" fill="{GOLD}" opacity="{0.18 * glow:.2f}"/>')
    o.append(f'<rect x="-190" y="-250" width="380" height="500" rx="16" fill="{NOTE_BLUE}" stroke="#14284d" stroke-width="8"/>'
             '<rect x="-190" y="-250" width="40" height="500" fill="#14284d"/>'
             '<rect x="-100" y="-160" width="240" height="90" rx="8" fill="#efe6d0"/>'
             '<text x="20" y="-100" font-family="DejaVu Sans" font-style="italic" font-size="44" fill="#333" '
             'text-anchor="middle">1996</text>'
             f'<rect x="120" y="140" width="46" height="26" rx="12" fill="{RED}"/></g>')
    return "".join(o)


def notebook_open(x, y, k=1.0, s=1.0, left="", right="", rev=1.0, shake=0.0):
    """Open notebook: two lined pages; `left`/`right` are svg fragments (page coords: -400..0 / 0..400, -270..270)."""
    o = [f'<g opacity="{k:.2f}" transform="translate({x},{y}) scale({s})">',
         f'<rect x="-430" y="-300" width="860" height="600" rx="18" fill="{NOTE_BLUE}"/>',
         '<rect x="-410" y="-280" width="405" height="560" fill="#fbf7ea"/>',
         '<rect x="5" y="-280" width="405" height="560" fill="#fbf7ea"/>',
         '<line x1="0" y1="-290" x2="0" y2="290" stroke="#14284d" stroke-width="10"/>']
    for i in range(10):
        yy = -220 + i * 52
        o.append(f'<line x1="-390" y1="{yy}" x2="-25" y2="{yy}" stroke="#a8c5e0" stroke-width="2"/>'
                 f'<line x1="25" y1="{yy}" x2="390" y2="{yy}" stroke="#a8c5e0" stroke-width="2"/>')
    o.append(left)
    if shake:
        o.append(f'<g transform="translate({2 * math.sin(shake * 40):.1f},0)">{right}</g>')
    else:
        o.append(right)
    o.append('</g>')
    return "".join(o)


def hand(txt, x, y, size=40, n=None, col="#1d3557", rot=-2, anchor="middle"):
    s = txt if n is None else txt[:max(0, n)]
    return (f'<text x="{x}" y="{y}" font-family="DejaVu Sans" font-style="italic" font-size="{size}" fill="{col}" '
            f'text-anchor="{anchor}" transform="rotate({rot} {x} {y})">{s}</text>')


def sketch_lift():
    """Pencil sketch of the lift panel with the 13 circled (left page)."""
    return ('<g stroke="#495057" stroke-width="4" fill="none">'
            '<rect x="-330" y="-230" width="140" height="300" rx="10"/>'
            + "".join(f'<circle cx="{-290 + (i % 2) * 60}" cy="{40 - (i // 2) * 50}" r="16"/>' for i in range(6))
            + '</g><text x="-230" y="-155" font-family="DejaVu Sans" font-weight="bold" font-size="34" fill="#e63946" '
              'text-anchor="middle">13</text>'
              '<circle cx="-230" cy="-167" r="34" fill="none" stroke="#e63946" stroke-width="5"/>'
              '<path d="M-160 -170 q60 -40 120 10" stroke="#495057" stroke-width="4" fill="none"/>'
            + hand("00:13", -110, -180, 40, col="#495057", rot=-6)
            + '<g stroke="#495057" stroke-width="4" fill="none"><rect x="-160" y="-40" width="120" height="200"/>'
              '<line x1="-100" y1="-40" x2="-100" y2="160"/></g>'
            + hand("¿por qué solo yo?", -200, 230, 32, col="#495057", rot=-3))


def bg_lobby_day():
    """The lobby in daylight: sunlight slanting through the glass door, lift doors at the back."""
    o = [bg_portal(),
         '<path d="M0 300 L420 300 L1080 1560 L380 1560 Z" fill="#fff3c4" opacity=".18"/>',
         '<rect x="60" y="260" width="300" height="420" fill="#cfe3f0" stroke="#7f5539" stroke-width="14"/>',
         '<line x1="210" y1="260" x2="210" y2="680" stroke="#7f5539" stroke-width="10"/>',
         '<circle cx="290" cy="340" r="44" fill="#ffd166"/>',
         '<rect x="560" y="620" width="420" height="940" fill="#495057"/>',
         '<rect x="580" y="640" width="185" height="920" fill="#adb5bd"/><rect x="775" y="640" width="185" height="920" fill="#adb5bd"/>']
    return "".join(o)



# ---------------------------------------------------------------- new props (cap. 6)
def fog_write(x, y, txt, n=None, size=120, rot=-4, drips=0.0):
    """Letters written with a finger on a fogged mirror (clear strokes), with little drips running down."""
    s = txt if n is None else txt[:max(0, n)]
    o = [f'<text x="{x}" y="{y}" font-family="DejaVu Sans" font-weight="bold" font-style="italic" font-size="{size}" '
         f'fill="#3f5d70" stroke="#fff" stroke-width="3" stroke-opacity=".5" text-anchor="middle" '
         f'transform="rotate({rot} {x} {y})">{s}</text>']
    if drips > 0 and s:
        w = size * 0.6 * len(s)
        for i in range(min(len(s), 7)):
            dx = x - w / 2 + (i + 0.5) * w / max(1, min(len(s), 7))
            L = (30 + (i * 37) % 70) * drips
            o.append(f'<path d="M{dx:.0f} {y + 12} l0 {L:.0f}" stroke="#3f5d70" stroke-width="7" stroke-linecap="round" opacity=".7"/>'
                     f'<circle cx="{dx:.0f}" cy="{y + 14 + L:.0f}" r="7" fill="#3f5d70" opacity=".7"/>')
    return "".join(o)


def lift_inside_fogged():
    """Empty cabin (for behind the opening doors) with the back mirror fogged up."""
    return bg_lift() + '<rect x="300" y="340" width="480" height="900" rx="10" fill="#e9ecef" opacity=".75"/>'


def finger(x, y, k=1.0, s=1.0):
    return (f'<g opacity="{k:.2f}" transform="translate({x},{y}) scale({s}) translate({-x},{-y})"><rect x="{x - 22}" y="{y}" width="44" height="150" rx="22" fill="#c68642" '
            f'stroke="#111" stroke-width="5"/><ellipse cx="{x}" cy="{y + 18}" rx="14" ry="10" fill="#f1c27d"/></g>')


def tears(x, y, t, k=1.0):
    o = []
    for i, dx in enumerate((-60, 60)):
        p = ((t * 0.9 + i * 0.5) % 1.0)
        o.append(f'<path d="M{x + dx} {y + 160 * p:.0f} q-14 26 0 34 q14 -8 0 -34z" fill="{CYAN}" opacity="{k * (1 - p):.2f}"/>')
    return "".join(o)


def bg_landing(t=0.0):
    """7th-floor landing at night: dim timer light, floor sign 7, lift doors with a small glass window."""
    o = ['<rect width="1080" height="1920" fill="#1f2430"/>',
         '<rect x="0" y="1560" width="1080" height="360" fill="#14171f"/>',
         '<rect x="320" y="420" width="440" height="1160" fill="#343a40"/>',
         f'<text x="160" y="520" {FONT} font-size="120" fill="#6c757d" text-anchor="middle">7</text>',
         '<circle cx="920" cy="900" r="26" fill="#ff9f1c" opacity=".55"/>',
         '<ellipse cx="540" cy="300" rx="420" ry="110" fill="#fff3c4" opacity=".05"/>']
    return "".join(o)


def landing_doors(cab_y, inner_cab, k=1.0):
    """Closed landing doors (330..750 x 440..1560) with a narrow glass window; the lit cabin shows through it."""
    o = [f'<g opacity="{k:.2f}">',
         '<rect x="340" y="440" width="200" height="1120" fill="#868e96" stroke="#495057" stroke-width="5"/>',
         '<rect x="540" y="440" width="200" height="1120" fill="#868e96" stroke="#495057" stroke-width="5"/>',
         '<rect x="500" y="620" width="80" height="560" rx="10" fill="#0b0b12" stroke="#495057" stroke-width="8"/>',
         f'<svg x="504" y="624" width="72" height="552" viewBox="504 624 72 552">'
         f'<g transform="translate(0,{cab_y:.0f})">{inner_cab}</g></svg>',
         '<path d="M508 630 L540 630 L512 1170 L508 1170 Z" fill="#fff" opacity=".12"/></g>']
    return "".join(o)


def cabin(x0, x1, h=700):
    """A lit cabin seen through glass: warm box from y=-h/2..h/2 (relative), steel edges."""
    return (f'<rect x="{x0}" y="{-h / 2}" width="{x1 - x0}" height="{h}" fill="#fff3c4"/>'
            f'<rect x="{x0}" y="{-h / 2 - 30}" width="{x1 - x0}" height="30" fill="#343a40"/>'
            f'<rect x="{x0}" y="{h / 2}" width="{x1 - x0}" height="30" fill="#343a40"/>')


# ---------------------------------------------------------------- scenes
def s0(t, a, W, D):  # recap: 5 p.m., the 13 lit by itself, something comes down
    tb = wt(W, "bajar", D * 0.7)
    g = 0.6 + 0.4 * math.sin(t * 6)
    o = [panel(540, 1060, 0.85, show13=1.0, lit13=True, glow=g),
         hugo(170, 1700, 0.5, face="shock", hands=((-160, -60), (160, -60))),
         vega(910, 1700, 0.5, flip=True, face="shock", hands=((-160, -60), (160, -60)))]
    if t >= tb:
        floors = ("13", "12", "11", "10", "9", "8", "7")
        fl = floors[min(len(floors) - 1, int((t - tb) / 0.35))]
        o.append(indicator(540, 560, fl, 0.7, col=RED, arrow=False))
        o.append(flicker(t, 0.2))
        o.append(text_pop("ALGO BAJA…", 540, 1530, ease((t - tb) / 0.3), size=120, fill=RED))
    return "".join(o)


def s1(t, a, W, D):  # empty lift; fogged mirror: "DOS A LA VEZ"
    tv, te, tw = wt(W, "vacío", D * 0.15), wt(W, "empañado", D * 0.4), wt(W, "escrito", D * 0.6)
    o = []
    if t < te:
        o.append(lift_doors(min(1.0, t / 1.0), lift_inside_fogged()))
        o.append(hugo(150, 1720, 0.45, face="shock", hands=((-160, -60), (160, -60))))
        o.append(vega(930, 1720, 0.45, flip=True, face="shock", hands=((-160, -60), (160, -60))))
        if t >= tv:
            o.append(text_pop("VACÍO", 540, 1760, ease((t - tv) / 0.3), size=110, fill="#fff"))
    else:
        o.append(mirror(540, 960, 820, 1100, fog=1.6))
        if t >= tw:
            msg1, msg2 = "DOS A", "LA VEZ"
            n = int(11 * ease((t - tw) / max(0.6, D - tw - 0.8)))
            dr = ease((t - tw - 1.0) / 1.5) if t > tw + 1.0 else 0.0
            o.append(fog_write(540, 880, msg1, n=n, size=170, drips=dr))
            o.append(fog_write(540, 1110, msg2, n=n - 5, size=170, drips=dr))
            if n < 11:
                fx = 360 + 360 * ((n % 6) / 5)
                o.append(finger(fx, 920 if n < 5 else 1150, 0.9))
        o.append(hugo(540, 1740, 0.45, face="shock", hands=((-160, -60), (160, -60))))
    return "".join(o)


def s2(t, a, W, D):  # Vega gets the rule: one on each side, pressing 13 at the same time
    tv, td, ta = wt(W, "Vega", 0.0), wt(W, "dentro", D * 0.6), wt(W, "abajo", D * 0.85)
    s = 0.55
    o = [vega(540, 1660, 0.6, face="joy" if t < td else "shock", hands=((-160, -80), (190, -170)))]
    kl = ease((t - D * 0.25) / 0.5) if t > D * 0.25 else 0.0
    o.append(f'<g style="filter:grayscale(1)" opacity="{kl:.2f}">{panel(280, 820, s, show13=1.0, lit13=t >= td, glow=0.8 if t >= ta else 0)}</g>')
    o.append(f'<g opacity="{kl:.2f}">{panel(800, 820, s, show13=1.0, lit13=t >= td, glow=0.8 if t >= ta else 0)}</g>')
    o.append(text_pop("PLANTA 13", 280, 500, kl, size=52, fill="#ddd"))
    o.append(text_pop("ASCENSOR", 800, 500, kl, size=52, fill=GOLD))
    o.append(f'<line x1="540" y1="560" x2="540" y2="1090" stroke="#fff" stroke-width="6" stroke-dasharray="20 18" opacity="{kl:.2f}"/>')
    if t >= td:
        bx, by = 62 * s, -292 * s + 820
        o.append(f'<g style="filter:grayscale(1)">{finger(280 + bx, by - 4, 1.0, 0.45)}</g>')
        o.append(finger(800 + bx, by - 4, 1.0, 0.45))
        o.append(text_pop("UNO A CADA LADO", 540, 1230, ease((t - td) / 0.3), size=86, fill=GOLD))
    if t >= ta:
        o.append(text_pop("¡A LA VEZ!", 540, 1390, ease((t - ta) / 0.3), size=110, fill=RED))
    return "".join(o)


def s3(t, a, W, D):  # Sole cries: grandpa had promised to go up with Irene that night, and never came
    ta, tl = wt(W, "abuelo", D * 0.35), wt(W, "llegó", D * 0.85)
    o = []
    if t < ta:
        o.append(portal_mirror(540, 760, 560, 760, inner=fog_write(540, 760, "DOS A LA VEZ", size=64), k=1.0))
        o.append(sole(540, 1640, 0.7, face="sad", hands=((-120, -150), (120, -150))))
        o.append(tears(540 - 0, 1640 - 0.7 * 100, t, 1.0))
    else:
        k = ease((t - ta) / 0.5)
        o.append(grandpa_portrait(290, 820, k, 0.62, tilt=-4))
        o.append(old_photo(790, 820, k, 0.7, tilt=5))
        o.append(text_pop("LA NOCHE DEL 13/12/1996", 540, 1440, k, size=52, fill="#fff"))
        o.append(sole(540, 1680, 0.55, face="sad", hands=((-120, -150), (120, -150))))
        o.append(tears(540, 1680 - 55, t, 1.0))
        o.append(speech(540, 1200, "IBA A SUBIR CON ELLA", k, w=760, size=56))
        if t >= tl:
            o.append(f'<rect width="1080" height="1920" fill="#000" opacity="{0.4 * ease((t - tl) / 0.3):.2f}"/>')
            o.append(text_pop("NO LLEGÓ", 540, 1000, ease((t - tl) / 0.3), size=170, fill=RED))
    return "".join(o)


def s4(t, a, W, D):  # Irene waited for "a Hugo"; tonight Sole goes up with Hugo; Vega stays at home
    tn, tv = wt(W, "noche", D * 0.4), wt(W, "Vega", D * 0.75)
    o = []
    if t < tn:
        o.append(portal_mirror(540, 860, 620, 1000, inner=irene(540, 900, 0.8, face="sad", hands=((-150, 140), (150, 140))),
                               k=ease(t / 0.4)))
        o.append(text_pop("ESPERABA A «SU» HUGO", 540, 1560, ease((t - 0.6) / 0.4) if t > 0.6 else 0.0, size=74, fill=RED))
    else:
        o.append(clock(540, 640, "00:13", ease((t - tn) / 0.4), 0.9, col=RED))
        o.append(sole(380, 1600, 0.62, face="smile", hands=((-150, 140), (180, -40))))
        o.append(hugo(720, 1640, 0.58, flip=True, face="shock", hands=((-150, 140), (150, 140))))
        o.append(speech(420, 900, "ESTA NOCHE SUBO CONTIGO", ease((t - tn) / 0.4), w=880, size=50))
        if t >= tv:
            k = ease((t - tv) / 0.4)
            o.append(vega(950, 1700, 0.42, flip=True, face="sad", hands=((-150, 140), (150, 140))))
            o.append(text_pop("TÚ TE QUEDAS EN CASA", 540, 1180, k, size=70, fill=GOLD))
    return "".join(o)


def s5(t, a, W, D):  # 00:13 on the 7th floor landing: the lift goes past without stopping, going up
    tp, tl = wt(W, "paró", D * 0.6), wt(W, "largo", D * 0.8)
    floors = ("3", "4", "5", "6", "7", "8", "9")
    i = min(len(floors) - 1, int(t / (D / len(floors))))
    cab_y = 1800 - 2600 * max(0.0, min(1.0, (t - tp + 0.6) / 1.4)) if t >= tp - 0.6 else 2400
    o = [landing_doors(cab_y, cabin(500, 580, 560)
                       + f'<circle cx="548" cy="-120" r="30" fill="#5a3825"/><rect x="522" y="-90" width="52" height="150" rx="16" fill="{GOLD}"/>'
                       + f'<rect x="512" y="-40" width="26" height="34" fill="{NOTE_BLUE}"/>'),
         indicator(870, 560, floors[i], 0.45, col=AMBER, arrow=True, t=t),
         hugo(170, 1720, 0.5, face="shock" if t >= tp else "sad", hands=((-150, 140), (150, 140))),
         sole(910, 1720, 0.5, flip=True, face="shock" if t >= tp else "sad", hands=((-150, 140), (150, 140)))]
    if t >= tl:
        o.append(text_pop("¡PASÓ DE LARGO!", 540, 1380, ease((t - tl) / 0.3), size=100, fill=RED))
    elif t >= tp:
        o.append(text_pop("NO SE PARA", 540, 1380, ease((t - tp) / 0.3), size=100, fill="#fff"))
    return "".join(o)


def s6(t, a, W, D):  # close-up of the door window: Vega inside, alone, with Irene's notebook, pressing 13
    tv, ts, tp = wt(W, "Vega", D * 0.3), wt(W, "Sola", D * 0.45), wt(W, "pulsando", D * 0.85)
    cy = 960 + 900 * (1 - ease(t / 1.2)) - 30 * t
    o = ['<rect width="1080" height="1920" fill="#5c636a"/>',
         '<rect x="210" y="200" width="660" height="1520" rx="30" fill="#0b0b12" stroke="#343a40" stroke-width="24"/>',
         '<svg x="230" y="220" width="620" height="1480" viewBox="230 220 620 1480">',
         f'<g transform="translate(0,{cy:.0f})">',
         cabin(230, 850, 1300),
         '<rect x="740" y="-420" width="90" height="360" rx="10" fill="#adb5bd"/>']
    for j in range(5):
        o.append(f'<circle cx="785" cy="{-110 - j * 60}" r="20" fill="#ced4da" stroke="#6c757d" stroke-width="4"/>')
    o.append(button(785, -380, 13, r=26, lit=t >= tp, glow=(0.6 + 0.4 * math.sin(t * 8)) if t >= tp else 0.0))
    reach = t >= tp
    o.append(vega(520, 60, 0.95, face="sad" if not reach else "shock",
                  hands=((-170, 40), (250, -440)) if reach else ((-170, 40), (170, 40))))
    o.append(notebook_closed(520 - 170 * 0.95, 60 + 40 * 0.95, 1.0, 0.35, tilt=-8, glow=0.6))
    o.append('</g></svg>')
    o.append('<path d="M250 230 L420 230 L270 1690 L250 1690 Z" fill="#fff" opacity=".08"/>')
    if t >= ts:
        o.append(text_pop("SOLA", 540, 1830, ease((t - ts) / 0.3), size=110, fill=GOLD))
    elif t >= tv:
        o.append(text_pop("VEGA", 540, 1830, ease((t - tv) / 0.3), size=110, fill=GOLD))
    if t >= tp:
        o.append(flicker(t, 0.2))
        o.append(indicator(540, 120, "13", 0.5, col=RED, arrow=False))
    return "".join(o)


def s7(t, a, W, D):  # CTA
    k = ease(t / 0.5)
    return (floor13(1.0, t, blink=True)
            + notebook_closed(540, 1060, k, 0.6, tilt=-6, glow=1.0)
            + text_pop("PLANTA 13", 540, 1560, k, size=140, fill=RED)
            + text_pop("CAPÍTULO 7: EL FINAL", 540, 1700, k, size=72, fill=GOLD)
            + text_pop("CONTINUARÁ...", 540, 1820, k, size=80, fill=PINK))


SCENES = [
    dict(bg=bg_lobby_day(), fn=s0, h="En el capítulo 5..."),
    dict(bg=bg_portal(), fn=s1, h="El espejo empañado"),
    dict(bg=bg_steel(), fn=s2, h="Uno a cada lado"),
    dict(bg=bg_lobby_day(), fn=s3, h="La promesa"),
    dict(bg=bg_room(), fn=s4, h="Esta noche"),
    dict(bg=bg_landing(), fn=s5, h="00:13"),
    dict(bg=bg_shaft(), fn=s6, h="Dentro del ascensor"),
    dict(bg=bg_building_night(13), fn=s7, h="Planta 13", sub="Capítulo 7, el final"),
]

META = dict(
    title="Planta 13 · Capítulo 6: «Dos a la vez»… y su amiga subió sola a la planta 13",
    thumb="«DOS A LA VEZ»",
    description="El ascensor bajó vacío desde la planta 13… pero en el espejo empañado alguien había escrito «DOS A LA "
                "VEZ». Para sacar a Irene hay que pulsar el 13 a la vez, uno a cada lado. Sole confiesa que el abuelo de "
                "Hugo prometió subir con Irene aquella noche de 1996… y no llegó. Esa noche, a las 00:13, el ascensor "
                "pasa de largo: dentro va Vega, sola. Capítulo 6 de «Planta 13», una historia original de misterio por "
                "entregas. ¡Sígueme para no perderte el capítulo 7, el gran final! "
                "#shorts #misterio #historias #suspense #historiaporcapitulos",
    tags=["misterio", "historias", "historia de misterio", "suspense", "serie", "capítulo 6", "planta 13",
          "irene", "vega", "dos a la vez", "ascensor", "espejo", "historias cortas", "ficción", "shorts"],
    made_for_kids=False,
)

facts = [
    ("Ficción original: personajes, edificio y ciudad (Valdeniebla) inventados; sin personas ni casos reales", "—",
     "no requiere verificación de datos"),
]
