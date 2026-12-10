"""PLANTA 13 · CAPÍTULO 1 — "El botón 13".

Serie original de ficción (ficha: studio/channels/historias/series/planta-13.md). El edificio de Hugo tiene doce
plantas, pero a las 00:13 aparece en el ascensor un botón 13 con un aviso rayado: "No lo pulses solo". Hugo está solo y
lo pulsa. Las puertas se abren a su pasillo... en blanco y negro, y una chica le dice: "Llevo treinta años
esperándote." Misterio sin violencia.

Own art only: Hugo (person()), Irene (grey person() + long hair drawn here), the lift, the button panel, the floor
indicator, the building and the black-and-white corridor, all defined in this file (reuse them in later chapters).
"""
import math
import random
from art import person
from core import ease, wt

TAG = "CAPÍTULO 1"

LINES = [
    "El edificio de Hugo tiene doce plantas. Pero esa noche, el ascensor marcó la trece.",
    "Eran las doce y trece. Hugo bajaba la basura cuando, encima del doce, apareció un botón nuevo.",
    "Al lado, alguien había rayado con una llave: no lo pulses solo.",
    "Hugo estaba solo. Miró a los lados... y lo pulsó.",
    "El ascensor subió, y subió, mucho más de lo que debía. Las luces parpadearon.",
    "Las puertas se abrieron a su pasillo, pero en blanco y negro. Una chica le esperaba: por fin. Llevo treinta años esperándote.",
    "Continuará... ¡Sígueme para no perderte el capítulo dos!",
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


# ---------------------------------------------------------------- scenes
def s0(t, a, W, D):  # the building: 12 floors... then a 13th grows on top on "trece"
    tt = wt(W, "trece", D * 0.7)
    o = [floor13(ease((t - tt) / 0.6) if t >= tt else 0, t)]
    o.append(text_pop("12", 540, 1150, ease(t / 0.4) * (0 if t >= tt else 1), size=260, fill="#fff"))
    if t >= tt:
        o.append(text_pop("13", 540, 1150, ease((t - tt) / 0.4), size=300, fill=RED))
    return "".join(o)


def s1(t, a, W, D):  # inside the lift, 00:13; a button 13 fades in above 12
    tb = wt(W, "botón", D * 0.6)
    show = min(1.0, (t - tb) / 0.8) if t >= tb else 0.0
    o = [clock(540, 640, "00:13", ease(t / 0.4), 0.9),
         panel(800, 1050, 0.75, show13=show, glow=show)]
    o.append(hugo(330, 1420, 0.62, face="shock" if t >= tb else "smile", hands=((-150, 140), (160, 150))))
    o.append(trash_bag(560, 1720, 1.1))
    return "".join(o)


def s2(t, a, W, D):  # close-up of the panel: the scratched warning writes itself
    tr = wt(W, "rayado", D * 0.3)
    sc = (t - tr) / 1.6 if t >= tr else 0.0
    o = [panel(540, 1140, 1.3, show13=1.0, glow=0.5 + 0.5 * math.sin(t * 4), scratch=sc)]
    if sc >= 1:
        o.append(text_pop("¿SOLO?", 540, 1860, ease((sc - 1) * 2), size=90, fill=RED))
    return "".join(o)


def s3(t, a, W, D):  # Hugo alone looks around... and presses it
    tm, tp = wt(W, "Miró", D * 0.35), wt(W, "pulsó", D * 0.8)
    pressed = t >= tp
    look = math.sin(t * 5) * 12 if tm <= t < tp else 0
    o = [panel(830, 1000, 0.7, show13=1.0, lit13=pressed, glow=1.0 if pressed else 0.4)]
    o.append(hugo(400, 1400, 0.65, face="shock" if pressed else "sad", tilt=look,
                  hands=((-150, 140), (230, -170) if pressed else (160, 150))))
    o.append(text_pop("SOLO", 330, 640, ease(t / 0.4), size=120, fill="#fff"))
    if pressed:
        o.append(text_pop("CLIC", 830, 600, ease((t - tp) / 0.3), size=110, fill=RED))
    return "".join(o)


def s4(t, a, W, D):  # the indicator climbs past 12: 13... ?? ; lights flicker
    tl = wt(W, "parpadearon", D * 0.75)
    seq = ["10", "11", "12", "13", "13", "??"]
    n = min(len(seq) - 1, int(t / max(0.4, D * 0.12)))
    txt = seq[n]
    o = []
    for i in range(6):  # rushing shaft lines
        y = (t * 1600 + i * 330) % 1920
        o.append(f'<rect x="300" y="{y:.0f}" width="480" height="10" fill="#adb5bd" opacity=".35"/>')
    o.append(indicator(540, 660, txt, 1.3, col=RED if txt in ("13", "??") else AMBER, t=t))
    o.append(hugo(540, 1420, 0.65, face="shock", hands=((-160, -40), (160, -40))))
    if t >= tl:
        o.append(flicker(t, 0.9))
    return "".join(o)


def s5(t, a, W, D):  # doors open onto the black-and-white corridor; the grey girl; "30 AÑOS"
    tb, tc, tt = wt(W, "blanco", D * 0.2), wt(W, "chica", D * 0.45), wt(W, "treinta", D * 0.8)
    op = min(1.0, t / 1.2)
    inner = bw_corridor()
    if t >= tc:
        inner += f'<ellipse cx="540" cy="1250" rx="200" ry="260" fill="#fff" opacity="{0.25 * ease((t - tc) / 0.8):.2f}"/>'
        inner += irene(540, 1300, 0.6, k=ease((t - tc) / 0.8), face="smile", hands=((-140, 160), (150, 160)))
    o = [lift_doors(op, inner)]
    if tb <= t < tt:
        o.append(text_pop("BLANCO Y NEGRO", 540, 1790, ease((t - tb) / 0.4), size=78, fill="#fff"))
    if t >= tt:
        k = ease((t - tt) / 0.4)
        o.append(text_pop("LLEVO 30 AÑOS", 540, 1760, k, size=92, fill=RED)
                 + text_pop("ESPERÁNDOTE", 540, 1860, k, size=92, fill=RED))
    return "".join(o)


def s6(t, a, W, D):  # CTA: the building with the 13th floor blinking red, "CONTINUARÁ..."
    k = ease(t / 0.5)
    return (floor13(1.0, t, blink=True) + text_pop("PLANTA 13", 540, 1150, k, size=150, fill=RED)
            + text_pop("CONTINUARÁ...", 540, 1700, k, size=96, fill=PINK))


SCENES = [
    dict(bg=bg_building_night(), fn=s0, h="Doce plantas", sub="...y una más"),
    dict(bg=bg_lift(), fn=s1, h="00:13"),
    dict(bg=bg_steel(), fn=s2, h="Un aviso rayado"),
    dict(bg=bg_lift("#ffd6a5"), fn=s3, h="Estaba solo"),
    dict(bg=bg_shaft(), fn=s4, h="Sube... y sube"),
    dict(bg=bg_lobby_bw(), fn=s5, h="La planta 13"),
    dict(bg=bg_building_night(9), fn=s6, h="Planta 13", sub="Capítulo 2, muy pronto"),
]

META = dict(
    title="Planta 13 · Capítulo 1: Su edificio tiene 12 plantas… y el ascensor marcó la 13",
    thumb="NO LO PULSES SOLO",
    description="El edificio de Hugo tiene doce plantas. Pero a las 00:13, en el ascensor aparece un botón nuevo: el 13. "
                "Al lado, alguien ha rayado un aviso: «No lo pulses solo». Hugo está solo… y lo pulsa. Cuando las puertas "
                "se abren, todo está en blanco y negro, y una chica le estaba esperando. Capítulo 1 de «Planta 13», una "
                "historia original de misterio por entregas. ¡Sígueme para no perderte el capítulo 2! "
                "#shorts #misterio #historias #suspense #historiaporcapitulos",
    tags=["misterio", "historias", "historia de misterio", "suspense", "serie", "capítulo 1", "planta 13",
          "ascensor", "botón 13", "edificio", "historias cortas", "ficción", "creepy", "shorts"],
    made_for_kids=False,
)

facts = [
    ("Ficción original: personajes, edificio y ciudad (Valdeniebla) inventados; sin personas ni casos reales", "—",
     "no requiere verificación de datos"),
]
