"""RADIO SOMONTE · CAPÍTULO 1 — "La radio sin pilas".

Serie original de ficción (ficha: studio/channels/historias/series/radio-somonte.md). Sequía: el embalse baja y asoma
la torre del pueblo sumergido de Somonte. Nora encuentra en el barro una radio vieja sin pilas que, a medianoche, se
enciende sola: "Aquí Radio Somonte"... y dice su nombre. Misterio sin violencia.

Own art only: Nora (person() + long hair drawn here), the reservoir, the drowned bell tower, the old radio, the sound
waves and the night bedroom, all defined in this file (reuse them in later chapters).
"""
import math
import random
from art import person
from core import ease, wt

TAG = "CAPÍTULO 1"

LINES = [
    "La radio no tenía pilas. Pero a medianoche se encendió sola... y dijo su nombre.",
    "Ese verano no llovió. El embalse bajó tanto que asomó la torre de Somonte, el pueblo que cubrió el agua.",
    "Nora bajó a la orilla. Entre el barro, algo brillaba: una radio antigua, sin pilas.",
    "Se la llevó a casa de su abuelo, y se olvidó de ella.",
    "A las doce en punto, la radio crujió. Una voz lejana dijo: aquí Radio Somonte.",
    "Y luego, muy despacio: Nora, ven mañana a la torre. Y no se lo digas a tu abuelo.",
    "Continuará... ¡Sígueme para no perderte el capítulo dos!",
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


# ---------------------------------------------------------------- scenes
def s0(t, a, W, D):  # hook: radio in the dark, battery slot EMPTY, then it lights up and says "NORA"
    te, tn = wt(W, "encendió", D * 0.5), wt(W, "nombre", D * 0.85)
    on = ease((t - te) / 0.4) if t >= te else 0.0
    o = [radio(540, 1050, 1.6, on=on, open_back=t < te, t=t)]
    if on > 0:
        o.append(f'<ellipse cx="540" cy="1050" rx="460" ry="300" fill="{AMBER}" opacity="{0.12 * on:.2f}"/>')
        o.append(waves(540, 1050, t, on))
    if t < te:
        o.append(text_pop("SIN PILAS", 540, 640, ease(t / 0.3), size=120, fill="#fff"))
    if t >= tn:
        o.append(text_pop("«NORA»", 540, 1620, ease((t - tn) / 0.3), size=150, fill=AMBER))
    return "".join(o)


def s1(t, a, W, D):  # drought: water level drops and the tower emerges
    tt = wt(W, "torre", D * 0.5)
    drop = ease(t / max(1.0, D * 0.7))
    wy = 900 + 340 * drop
    o = [tower(540, 1260, 1.15, water=max(0.0, 0.95 - 0.7 * drop))]
    o.append(water_line(wy, t))
    o.append(text_pop("SEQUÍA", 540, 640, ease(t / 0.4), size=130, fill="#fff"))
    if t >= tt:
        o.append(text_pop("SOMONTE", 540, 1700, ease((t - tt) / 0.4), size=130, fill=AMBER))
        o.append(text_pop("bajo el agua desde 1969", 540, 1800, ease((t - tt - 0.3) / 0.4), size=48, fill="#fff"))
    return "".join(o)


def s2(t, a, W, D):  # Nora on the mud bank finds the shining radio
    tb, tr = wt(W, "brillaba", D * 0.45), wt(W, "radio", D * 0.7)
    o = [tower(860, 1060, 0.45), water_line(1060, t, amp=6, depth=140)]
    o.append(radio(700, 1650, 0.55, muddy=True, t=t))
    if t >= tb:
        o.append(sparkle(760, 1580, t, ease((t - tb) / 0.3)))
    o.append(nora(330, 1450, 0.62, face="shock" if t >= tb else "smile",
                  hands=((-150, 150), (200, 120)) if t < tr else ((-150, 150), (240, 230))))
    if t >= tr:
        o.append(text_pop("¿SIN PILAS?", 540, 640, ease((t - tr) / 0.4), size=100, fill=AMBER))
    return "".join(o)


def s3(t, a, W, D):  # grandpa's house: the radio left on the bedside table, Nora asleep / forgets
    to = wt(W, "olvidó", D * 0.6)
    o = [radio(810, 1080, 0.55, t=t)]
    o.append(nora(330, 1440, 0.6, face="smile", hands=((-140, 160), (150, 160))))
    o.append(text_pop("CASA DEL ABUELO", 540, 880, ease(t / 0.4), size=70, fill="#fff"))
    if t >= to:
        o.append(text_pop("Z z z", 420, 1060, ease((t - to) / 0.4), size=80, fill=CYAN))
    return "".join(o)


def s4(t, a, W, D):  # 00:00: static, the radio crackles, dial lights up: RADIO SOMONTE
    tc, tv = wt(W, "crujió", D * 0.3), wt(W, "Somonte", D * 0.75)
    on = ease((t - tc) / 0.5) if t >= tc else 0.0
    shake = math.sin(t * 40) * 6 * on if t < tv else 0
    o = [clock(540, 600, "00:00", ease(t / 0.3), 1.0)]
    o.append(radio(540 + shake, 1100, 1.4, on=on, t=t))
    if on > 0:
        o.append(waves(540, 1100, t, on))
    if tc <= t < tv:
        o.append(text_pop("KRSSHH...", 540, 1600, ease((t - tc) / 0.3), size=100, fill="#fff"))
    if t >= tv:
        k = ease((t - tv) / 0.4)
        o.append(text_pop("AQUÍ", 540, 1580, k, size=90, fill="#fff")
                 + text_pop("RADIO SOMONTE", 540, 1710, k, size=110, fill=AMBER))
    return "".join(o)


def s5(t, a, W, D):  # Nora wakes in shock; the message; the tower at night
    tm, tb = wt(W, "torre", D * 0.45), wt(W, "abuelo", D * 0.85)
    o = [tower(860, 1060, 0.45, col="#4a4e69")]
    o.append(water_line(1060, t, col="#1d3557", amp=6, depth=140))
    o.append(radio(780, 1640, 0.5, on=1.0, t=t) + waves(780, 1640, t, 0.8))
    o.append(nora(320, 1450, 0.62, face="shock", hands=((-160, -40), (160, -40))))
    if t >= tm:
        o.append(text_pop("VEN A LA TORRE", 540, 640, ease((t - tm) / 0.4), size=100, fill=AMBER))
    if t >= tb:
        o.append(text_pop("NO SE LO DIGAS", 540, 790, ease((t - tb) / 0.3), size=92, fill=RED)
                 + text_pop("A TU ABUELO", 540, 900, ease((t - tb) / 0.3), size=92, fill=RED))
    return "".join(o)


def s6(t, a, W, D):  # CTA: tower at night, dial glowing, "CONTINUARÁ..."
    k = ease(t / 0.5)
    return (tower(540, 1260, 1.0, col="#4a4e69") + water_line(1290, t, col="#1d3557")
            + text_pop("RADIO SOMONTE", 540, 680, k, size=96, fill=AMBER)
            + text_pop("CONTINUARÁ...", 540, 1700, k, size=96, fill=PINK))


SCENES = [
    dict(bg=bg_static(), fn=s0, h="Sin pilas"),
    dict(bg=bg_reservoir(), fn=s1, h="Bajo el agua"),
    dict(bg=bg_reservoir(seed=5), fn=s2, h="Algo brillaba"),
    dict(bg=bg_bedroom(), fn=s3, h="En casa del abuelo"),
    dict(bg=bg_dial(), fn=s4, h="Medianoche"),
    dict(bg=bg_reservoir(night=True), fn=s5, h="Su nombre"),
    dict(bg=bg_reservoir(night=True, seed=9), fn=s6, h="Radio Somonte", sub="Capítulo 2, muy pronto"),
]

META = dict(
    title="Radio Somonte · Capítulo 1: La radio no tenía pilas… y a medianoche dijo su nombre",
    thumb="NO TENÍA PILAS",
    description="Ese verano no llovió, y el embalse dejó asomar la torre de Somonte, el pueblo que cubrió el agua. "
                "En el barro, Nora encuentra una radio antigua sin pilas. A medianoche se enciende sola: «Aquí Radio "
                "Somonte»… y la voz dice su nombre. Capítulo 1 de «Radio Somonte», una historia original de misterio "
                "por entregas. ¡Sígueme para no perderte el capítulo 2! "
                "#shorts #misterio #historias #suspense #historiaporcapitulos",
    tags=["misterio", "historias", "historia de misterio", "suspense", "serie", "capítulo 1", "radio somonte",
          "pueblo sumergido", "embalse", "radio antigua", "historias cortas", "ficción", "creepy", "shorts"],
    made_for_kids=False,
)

facts = [
    ("Ficción original: personajes, pueblos (Somonte, Peñavera) y embalse inventados; sin personas ni casos reales", "—",
     "no requiere verificación de datos"),
]
