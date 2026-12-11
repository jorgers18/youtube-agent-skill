"""PLANTA 13 · CAPÍTULO 2 — "La planta 13".

Serie original de ficción (ficha: studio/channels/historias/series/planta-13.md). Resumen del cap. 1; la chica se llama
Irene, todo es gris menos su coletero rojo; relojes parados y calendario del 13/12/1996; Irene le avisa de que se vaya
antes de que se cierren las puertas; Hugo vuelve al ascensor y baja. Cliffhanger: en el espejo del ascensor su reflejo
no ha vuelto con él. Misterio sin violencia.

Helpers (personajes, ascensor, panel, pasillo en blanco y negro) copiados del cap. 1 para que el archivo sea autónomo;
dibujos nuevos de este capítulo: reloj de pared parado, calendario de 1996, espejo vacío, puertas cerrándose.
"""
import math
import random
from art import person
from core import ease, wt

TAG = "CAPÍTULO 2"

LINES = [
    "En el capítulo anterior, Hugo pulsó el botón trece, y una chica en blanco y negro le dijo: llevo treinta años esperándote.",
    "Se llamaba Irene. Todo a su alrededor era gris... menos el coletero rojo de su pelo.",
    "En el pasillo, todos los relojes estaban parados. Y en la pared, un calendario: trece de diciembre de mil novecientos noventa y seis.",
    "Irene miró hacia el ascensor y se asustó. Vete ya. Si las puertas se cierran, te quedarás aquí, como yo.",
    "Hugo corrió. Las puertas se cerraban... y se coló dentro en el último segundo.",
    "El ascensor bajó hasta su planta. Aliviado, Hugo se miró en el espejo... y el espejo estaba vacío. Su reflejo no había vuelto con él.",
    "Continuará... ¡Sígueme para no perderte el capítulo tres!",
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


# ---------------------------------------------------------------- scenes
def s0(t, a, W, D):  # recap: doors open on the grey corridor, the girl, "30 AÑOS"
    tt = wt(W, "treinta", D * 0.6)
    inner = bw_corridor() + irene(540, 1300, 0.6, k=ease(t / 0.6), face="smile", hands=((-140, 160), (150, 160)))
    o = [lift_doors(min(1.0, 0.4 + t / 1.0), inner)]
    if t >= tt:
        o.append(text_pop("30 AÑOS", 540, 1820, ease((t - tt) / 0.4), size=120, fill=RED))
    return "".join(o)


def s1(t, a, W, D):  # Irene introduces herself; everything grey except the red scrunchie
    tn, tr = wt(W, "Irene", D * 0.25), wt(W, "coletero", D * 0.7)
    o = [irene(640, 1250, 0.95, k=1.0, face="smile", hands=((-150, 150), (200, -60)))]
    o.append(hugo(230, 1480, 0.6, face="shock", hands=((-150, 140), (150, 140))))
    if t >= tn:
        o.append(text_pop("IRENE", 640, 560, ease((t - tn) / 0.4), size=150, fill="#fff"))
    if t >= tr:
        k = 0.5 + 0.5 * math.sin((t - tr) * 6)
        o.append(f'<circle cx="{640 + 111 * 0.95:.0f}" cy="{1250 - 136 * 0.95:.0f}" r="60" fill="none" stroke="{RED}" '
                 f'stroke-width="8" opacity="{k:.2f}"/>')
        o.append(text_pop("LO ÚNICO CON COLOR", 540, 1820, ease((t - tr) / 0.4), size=72, fill=RED))
    return "".join(o)


def s2(t, a, W, D):  # stopped clocks on the wall + calendar 13/12/1996
    tc, tk = wt(W, "relojes", D * 0.2), wt(W, "calendario", D * 0.45)
    o = []
    if t >= tc:
        k = ease((t - tc) / 0.4)
        o.append(wall_clock(200, 540, 110, 0, 13, k) + wall_clock(540, 540, 110, 0, 13, k)
                 + wall_clock(880, 540, 110, 0, 13, k))
        o.append(text_pop("PARADOS", 540, 800, k, size=100, fill="#fff"))
    if t >= tk:
        o.append(calendar(540, 1250, ease((t - tk) / 0.5), 1.25, ring=(t - tk - 1.2) / 0.8))
    return "".join(o)


def s3(t, a, W, D):  # Irene looks at the lift, scared: "go now"
    tv = wt(W, "Vete", D * 0.4)
    o = [irene(330, 1300, 0.8, flip=True, face="sad" if t < tv else "shock", k=1.0,
               hands=((-150, 150), (210, -80)) if t >= tv else ((-150, 150), (150, 150)))]
    o.append(hugo(800, 1450, 0.6, flip=True, face="shock", hands=((-150, 140), (150, 140))))
    if t >= tv:
        o.append(text_pop("¡VETE YA!", 540, 520, ease((t - tv) / 0.3), size=140, fill=RED))
        o.append(text_pop("O TE QUEDARÁS AQUÍ", 540, 1860, ease((t - tv - 0.8) / 0.4), size=66, fill="#fff"))
    return "".join(o)


def s4(t, a, W, D):  # the lift doors closing; Hugo slips in at the last second
    tl = wt(W, "último", D * 0.7)
    close = min(1.0, t / max(1.0, tl))
    w = 300 * ease(close)
    o = ['<rect x="230" y="510" width="620" height="1140" fill="#212529"/>',
         '<rect x="240" y="520" width="600" height="1120" fill="#fff3c4" opacity=".55"/>']
    hx = 980 - (980 - 540) * ease(min(1.0, t / max(0.8, tl)))
    if t < tl + 0.2:
        o.append(hugo(hx, 1400, 0.62, face="shock", tilt=-12, hands=((-200, -60), (200, 60))))
    o.append(f'<rect x="240" y="520" width="{w:.0f}" height="1120" fill="#adb5bd" stroke="#6c757d" stroke-width="4"/>'
             f'<rect x="{840 - w:.0f}" y="520" width="{w:.0f}" height="1120" fill="#adb5bd" stroke="#6c757d" stroke-width="4"/>')
    if t < tl:
        o.append(text_pop("¡CORRE!", 540, 1820, ease(t / 0.3), size=130, fill=GOLD))
    else:
        o.append(text_pop("¡DENTRO!", 540, 1820, ease((t - tl) / 0.3), size=110, fill=TEAL))
    return "".join(o)


def s5(t, a, W, D):  # back down: indicator 7, then the mirror... empty
    te, tv = wt(W, "espejo", D * 0.4), wt(W, "vacío", D * 0.6)
    o = []
    if t < te:
        o.append(indicator(540, 500, "7", 1.0, col=AMBER, arrow=False))
        o.append(hugo(540, 1400, 0.65, face="smile", hands=((-150, 140), (150, 140))))
    else:
        inner = "" if t >= tv else hugo(540, 1080, 0.5, flip=True, face="smile", hands=((-150, 140), (150, 140)))
        o.append(mirror(540, 900, 520, 980, inner=inner, fog=0.0))
        o.append(hugo(540, 1620, 0.7, face="shock" if t >= tv else "smile", hands=((-160, -40), (160, -40))))
        if t >= tv:
            o.append(flicker(t, 0.35))
            o.append(text_pop("¿Y SU REFLEJO?", 540, 300, ease((t - tv) / 0.4), size=100, fill=RED))
    return "".join(o)


def s6(t, a, W, D):  # CTA: the empty mirror and "CONTINUARÁ..."
    k = ease(t / 0.5)
    return (mirror(540, 900, 480, 900) + text_pop("PLANTA 13", 540, 1550, k, size=140, fill=RED)
            + text_pop("CONTINUARÁ...", 540, 1720, k, size=96, fill=PINK))


SCENES = [
    dict(bg=bg_lobby_bw(), fn=s0, h="En el capítulo 1..."),
    dict(bg=bg_bw_hall(), fn=s1, h="Se llamaba Irene"),
    dict(bg=bg_grey_wall(), fn=s2, h="El tiempo, parado"),
    dict(bg=bg_bw_hall(), fn=s3, h="Vete ya"),
    dict(bg=bg_steel(), fn=s4, h="Las puertas se cierran"),
    dict(bg=bg_lift(), fn=s5, h="El espejo"),
    dict(bg=bg_building_night(13), fn=s6, h="Planta 13", sub="Capítulo 3, muy pronto"),
]

META = dict(
    title="Planta 13 · Capítulo 2: Volvió de la planta 13… pero su reflejo no",
    thumb="SU REFLEJO NO VOLVIÓ",
    description="Hugo pulsó el botón 13 y llegó a una planta en blanco y negro. Allí le esperaba Irene: todo a su "
                "alrededor es gris menos su coletero rojo, los relojes están parados y el calendario marca el 13 de "
                "diciembre de 1996. «Vete ya, o te quedarás aquí como yo.» Hugo consigue volver… pero al mirarse en el "
                "espejo del ascensor, algo no ha vuelto con él. Capítulo 2 de «Planta 13», una historia original de "
                "misterio por entregas. ¡Sígueme para no perderte el capítulo 3! "
                "#shorts #misterio #historias #suspense #historiaporcapitulos",
    tags=["misterio", "historias", "historia de misterio", "suspense", "serie", "capítulo 2", "planta 13",
          "ascensor", "reflejo", "espejo", "1996", "historias cortas", "ficción", "shorts"],
    made_for_kids=False,
)

facts = [
    ("Ficción original: personajes, edificio y ciudad (Valdeniebla) inventados; sin personas ni casos reales", "—",
     "no requiere verificación de datos"),
]
