"""RADIO SOMONTE · CAPÍTULO 2 — "La torre".

Serie original de ficción (ficha: studio/channels/historias/series/radio-somonte.md). Resumen del cap. 1; Nora se lo
cuenta a su primo Dani; cruzan el barro hasta la torre de Somonte; dentro, una llave oxidada y en la pared, con tiza
reciente: "Julián, toca la campana" (Julián es el abuelo). Cliffhanger: la torre no tiene campana... y aun así, suena.
Misterio sin violencia.

Helpers del cap. 1 copiados para que el archivo sea autónomo; dibujos nuevos: Dani, interior de la torre, llave
oxidada, pared con tiza, hueco de campana vacío y ondas de campanada.
"""
import math
import random
from art import person
from core import ease, wt

TAG = "CAPÍTULO 2"

LINES = [
    "En el capítulo anterior, una radio sin pilas le habló a Nora a medianoche: ven mañana a la torre, y no se lo digas a tu abuelo.",
    "Al amanecer, Nora despertó a su primo Dani. Dani lo sabía todo de radios... y no pensaba quedarse en casa.",
    "Cruzaron el barro seco del embalse hasta la torre de Somonte. Dentro olía a agua vieja.",
    "En el suelo, entre piedras mojadas, brillaba una llave oxidada.",
    "Y en la pared, con tiza reciente, alguien había escrito: Julián, toca la campana. Julián... era su abuelo.",
    "Dani miró hacia arriba. La torre no tenía campana desde hacía cincuenta años. Y aun así... sonó.",
    "Continuará... ¡Sígueme para no perderte el capítulo tres!",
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


# ---------------------------------------------------------------- scenes
def s0(t, a, W, D):  # recap: radio glowing at night with the message
    tm, tb = wt(W, "torre", D * 0.55), wt(W, "abuelo", D * 0.85)
    o = [text_pop("EN EL CAPÍTULO ANTERIOR", 540, 700, ease(t / 0.3), size=60, fill="#fff"),
         clock(540, 860, "00:00", ease(t / 0.3), 0.8),
         radio(540, 1240, 1.2, on=1.0, t=t), waves(540, 1240, t, 0.9)]
    if t >= tm:
        o.append(text_pop("VEN A LA TORRE", 540, 1620, ease((t - tm) / 0.3), size=100, fill=AMBER))
    if t >= tb:
        o.append(text_pop("NO SE LO DIGAS A TU ABUELO", 540, 1750, ease((t - tb) / 0.3), size=58, fill=RED))
    return "".join(o)


def s1(t, a, W, D):  # dawn: Nora wakes Dani, radio in her hands
    td, tc = wt(W, "Dani", D * 0.3), wt(W, "casa", D * 0.8)
    o = [tower(880, 1060, 0.4), water_line(1060, t, amp=6, depth=140)]
    o.append(nora(330, 1450, 0.62, face="smile", hands=((-150, 120), (170, 140))))
    o.append(radio(440, 1500, 0.3, t=t))
    if t >= td:
        o.append(dani(760, 1500, 0.55, face="joy" if t >= tc else "shock", hands=((-160, -60), (160, -60)) if t >= tc else None))
        o.append(text_pop("DANI", 760, 1020, ease((t - td) / 0.3), size=80, fill="#52b788"))
    o.append(text_pop("AMANECER", 540, 600, ease(t / 0.4), size=110, fill="#fff"))
    return "".join(o)


def s2(t, a, W, D):  # crossing the cracked mud to the tower
    p = ease(t / max(1.0, D * 0.9))
    o = [tower(560, 1180, 0.95, water=0.05), water_line(1240, t, amp=6, depth=60)]
    for i in range(int(p * 8)):
        o.append(f'<ellipse cx="{180 + i * 45 + (12 if i % 2 else -12)}" cy="{1820 - i * 40}" rx="16" ry="9" fill="#7f5539"/>')
    x = 200 + 200 * p
    o.append(nora(x, 1600 - 120 * p, 0.42 - 0.1 * p, face="smile"))
    o.append(dani(x + 150, 1620 - 120 * p, 0.38 - 0.09 * p, face="smile"))
    return "".join(o)


def s3(t, a, W, D):  # inside: a rusty key on the wet floor
    tl = wt(W, "llave", D * 0.6)
    o = [nora(300, 1350, 0.55, face="shock" if t >= tl else "smile", hands=((-150, 150), (200, 200)))]
    o.append(dani(780, 1380, 0.5, face="shock" if t >= tl else "smile"))
    o.append(key(560, 1700, 0.9, rot=-12))
    if t >= tl:
        o.append(sparkle(600, 1660, t, ease((t - tl) / 0.3)))
        o.append(text_pop("UNA LLAVE", 540, 600, ease((t - tl) / 0.4), size=120, fill=GOLD))
    return "".join(o)


def s4(t, a, W, D):  # chalk message on the wall
    tj, ta = wt(W, "Julián", D * 0.45), wt(W, "abuelo", D * 0.85)
    k = ease((t - tj + 0.6) / 1.0)
    o = ['<rect x="90" y="600" width="900" height="520" rx="20" fill="#2b2622" opacity=".7"/>',
         chalk("Julián,", 540, 780, k, size=110), chalk("toca la", 540, 920, ease((k - 0.3) / 0.7), size=110),
         chalk("campana", 540, 1060, ease((k - 0.6) / 0.4), size=110)]
    o.append(nora(330, 1580, 0.46, face="shock", hands=((-150, -40), (150, -40))))
    o.append(dani(770, 1600, 0.42, face="shock"))
    o.append(text_pop("TIZA RECIENTE", 540, 1190, ease(t / 0.3), size=70, fill=CYAN))
    if t >= ta:
        o.append(text_pop("JULIÁN = EL ABUELO", 540, 1300, ease((t - ta) / 0.3), size=80, fill=RED))
    return "".join(o)


def s5(t, a, W, D):  # looking up: no bell... and it rings
    tn, ts = wt(W, "campana", D * 0.4), wt(W, "sonó", D * 0.88)
    o = []
    if t >= tn:
        o.append(text_pop("SIN CAMPANA", 540, 900, ease((t - tn) / 0.3), size=110, fill="#fff"))
        o.append(text_pop("desde 1969", 540, 1000, ease((t - tn - 0.2) / 0.3), size=60, fill=AMBER))
    if t >= ts:
        k = ease((t - ts) / 0.25)
        o.append(bell_rings(540, 380, t, k))
        o.append(text_pop("¡DONG!", 540, 1300, k, size=200, fill=GOLD))
    o.append(dani(540, 1700, 0.4, face="shock" if t >= ts else "smile"))
    return "".join(o)


def s6(t, a, W, D):  # CTA
    k = ease(t / 0.5)
    return (tower(540, 1260, 1.0, col="#4a4e69") + bell_rings(540, 800, t, 0.6)
            + water_line(1290, t, col="#1d3557")
            + text_pop("RADIO SOMONTE", 540, 720, k, size=96, fill=AMBER)
            + text_pop("CONTINUARÁ...", 540, 1700, k, size=96, fill=PINK))


SCENES = [
    dict(bg=bg_bedroom(), fn=s0, h="Capítulo anterior"),
    dict(bg=bg_reservoir(seed=11), fn=s1, h="Dani"),
    dict(bg=bg_reservoir(seed=13), fn=s2, h="Hacia la torre"),
    dict(bg=bg_inside(), fn=s3, h="Una llave"),
    dict(bg=bg_inside(seed=6), fn=s4, h="Tiza reciente"),
    dict(bg=bg_up(), fn=s5, h="Sin campana"),
    dict(bg=bg_reservoir(night=True, seed=9), fn=s6, h="Radio Somonte", sub="Capítulo 3, muy pronto"),
]

META = dict(
    title="Radio Somonte · Capítulo 2: La torre no tenía campana… y aun así, sonó",
    thumb="NO HAY CAMPANA",
    description="Nora y su primo Dani cruzan el barro del embalse hasta la torre de Somonte, el pueblo que cubrió el "
                "agua. Dentro: una llave oxidada y un mensaje en tiza reciente: «Julián, toca la campana». Julián es su "
                "abuelo. La torre no tiene campana desde hace cincuenta años… y aun así, suena. Capítulo 2 de «Radio "
                "Somonte», una historia original de misterio por entregas. ¡Sígueme para no perderte el capítulo 3! "
                "#shorts #misterio #historias #suspense #historiaporcapitulos",
    tags=["misterio", "historias", "historia de misterio", "suspense", "serie", "capítulo 2", "radio somonte",
          "pueblo sumergido", "embalse", "campana", "torre", "historias cortas", "ficción", "shorts"],
    made_for_kids=False,
)

facts = [
    ("Ficción original: personajes, pueblos (Somonte, Peñavera) y embalse inventados; sin personas ni casos reales", "—",
     "no requiere verificación de datos"),
]
