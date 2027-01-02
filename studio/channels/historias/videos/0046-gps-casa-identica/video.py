"""HISTORIA COMPLETA — "Pulsó «Ir a casa»… y llegó a otra casa idéntica". Ficción original de un solo Short
(CRECIMIENTO.md §12-17). Formato corto: 25-30 s, 6 frases, sin presentaciones, sin el Edificio en la voz.

Pablo arranca el coche viejo de su padre, pulsa «Ir a casa» y el GPS le lleva a otro pueblo, ante una casa igual
que la suya: misma puerta azul, mismo limonero. Abre una anciana: «Tu padre aparcaba aquí cada domingo… sin
bajarse». Giro: era la casa donde su padre nació, vendida cuando él tenía diez años; al construir la suya, la copió
entera para no echarla de menos.

Ganchos candidatos:
  1. "Pulsó «Ir a casa»… y llegó a otra casa idéntica."  <- elegido (imposible, personal, aparato)
  2. "El GPS le llevó a su casa… a cuarenta kilómetros de su casa."
  3. "Existe otra casa igual que la suya… hasta el limonero."
Bucle: acaba con el coche aparcado ante la casa gemela; empieza con el GPS marcando «CASA».
"""
import math
from art import person, toon
from core import ease, wt

SUBS = 27

TAG = "HISTORIA COMPLETA"

LINES = [
    "Pulsó «Ir a casa»… y llegó a otra casa idéntica.",
    "Es el coche viejo de su padre, y le lleva a otro pueblo: misma puerta azul, mismo limonero.",
    "Abre una anciana: «Tu padre aparcaba aquí cada domingo… sin bajarse».",
    "Era la casa donde su padre nació, vendida cuando él tenía diez años.",
    "Al construir la suya, la copió entera para no echarla nunca de menos.",
    "¿Qué casa echas tú de menos? Comenta. Sígueme: cada día una historia nueva.",
]

RED, GOLD, CYAN, PINK, GREEN = "#e63946", "#ffd166", "#4cc9f0", "#f72585", "#80ed99"
BLUE = "#1d4ed8"
FONT = 'font-family="DejaVu Sans" font-weight="bold"'
PABLO = dict(skin="tan", hair="short", haircol="#1b1b1b", shirt="#ffb703", pants="#1d3557", shoes="#111")


def pablo(x, y, s=1.0, **kw):
    return toon(person(x, y - 430 * s, s, **{**PABLO, **kw}))


def old_lady(x, y, s=1.0, face="smile", flip=False):
    return toon(person(x, y - 430 * s, s, skin="light", hair="curly", haircol="#e5e5e5", shirt="#2a9d8f",
                       pants="#3d405b", shoes="#222", face=face, flip=flip))


# ---------------------------------------------------------------- helpers
def text_pop(txt, x, y, k, size=120, fill=PINK):
    k = max(0.0, min(1.0, k))
    return (f'<g transform="translate({x},{y}) scale({0.6 + 0.4 * k:.2f})" opacity="{k:.2f}">'
            f'<text x="0" y="0" {FONT} font-size="{size}" fill="{fill}" stroke="#111" stroke-width="9" '
            f'paint-order="stroke" text-anchor="middle">{txt}</text></g>')


def banner(txt, y, size=150, fill=GOLD):
    return (f'<text x="540" y="{y}" {FONT} font-size="{size}" fill="{fill}" stroke="#111" stroke-width="12" '
            f'paint-order="stroke" text-anchor="middle">{txt}</text>')


def end_bar(t, D, subs=None, goal=50):
    subs = SUBS if subs is None else subs
    k = ease((t - (D - 2.2)) / 0.35)
    if k <= 0:
        return ""
    fw = 780 * subs / goal * min(1.0, k * 1.3)
    return (f'<g opacity="{k:.2f}"><rect x="0" y="0" width="1080" height="1920" fill="#0b0b1a" opacity=".84"/>'
            '<rect x="140" y="890" width="800" height="100" rx="50" fill="#0d0f16" stroke="#fff" stroke-width="8"/>'
            f'<rect x="150" y="900" width="{fw:.0f}" height="80" rx="40" fill="{PINK}"/>'
            f'<text x="540" y="962" {FONT} font-size="56" fill="#fff" stroke="#111" stroke-width="3" paint-order="stroke" '
            f'text-anchor="middle">{subs} / {goal}</text>'
            f'<text x="540" y="1160" {FONT} font-size="70" fill="{GOLD}" stroke="#111" stroke-width="8" paint-order="stroke" '
            'text-anchor="middle">Sígueme: cada día</text>'
            f'<text x="540" y="1260" {FONT} font-size="70" fill="{GOLD}" stroke="#111" stroke-width="8" paint-order="stroke" '
            'text-anchor="middle">una historia nueva</text></g>')


def dust(t, n=14, seed=3, col="#dfe7fd"):
    o = []
    for i in range(n):
        ph = (t * 0.08 + i * 0.137 + seed * 0.05) % 1.0
        x = (i * 173 + seed * 59) % 1080 + 30 * math.sin(t * 0.7 + i)
        y = 1700 - 1500 * ph
        o.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{3 + i % 3}" fill="{col}" opacity="{0.5 * math.sin(ph * math.pi):.2f}"/>')
    return "".join(o)


# ---------------------------------------------------------------- props
def house(x, y, s, t, door=BLUE, open_k=0.0, night=False):
    """The house: gradient walls, tiled roof, blue door with knocker, lemon tree, window with light, mailbox."""
    win = "#ffd58a" if night else "#a8dadc"
    sway = 3 * math.sin(t * 1.5)
    g = (f'<g transform="translate({x},{y}) scale({s})">'
         '<defs><linearGradient id="d46wl" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fefae0"/>'
         '<stop offset="1" stop-color="#d4c29a"/></linearGradient>'
         '<linearGradient id="d46rf" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#d1495b"/>'
         '<stop offset="1" stop-color="#8c2f39"/></linearGradient>'
         f'<linearGradient id="d46dr" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{door}"/>'
         '<stop offset="1" stop-color="#0b2a6f"/></linearGradient>'
         '<radialGradient id="d46tr" cx=".4" cy=".35" r=".7"><stop offset="0" stop-color="#6ab04c"/>'
         '<stop offset="1" stop-color="#2d6a4f"/></radialGradient></defs>'
         '<ellipse cx="0" cy="20" rx="460" ry="40" fill="rgba(0,0,0,.3)"/>'
         '<rect x="-330" y="-460" width="660" height="470" fill="url(#d46wl)"/>'
         '<path d="M-380 -440 L0 -700 L380 -440Z" fill="url(#d46rf)"/>'
         + "".join(f'<path d="M{-330 + i * 66} -455 q33 -20 66 0" stroke="#6d1f2a" stroke-width="5" fill="none"/>' for i in range(10))
         + '<rect x="180" y="-660" width="60" height="120" fill="#8c2f39"/>'
         f'<rect x="-250" y="-360" width="170" height="150" fill="{win}" stroke="#6b4f3a" stroke-width="12"/>'
         '<path d="M-165 -360 V-210 M-250 -285 H-80" stroke="#6b4f3a" stroke-width="8"/>'
         '<rect x="-270" y="-205" width="210" height="30" rx="6" fill="#e76f51"/>'
         + "".join(f'<circle cx="{-245 + i * 40}" cy="-210" r="16" fill="{["#ff006e", "#ffbe0b"][i % 2]}"/>' for i in range(5))
         + '<rect x="-10" y="-330" width="180" height="340" rx="14" fill="#2b2118"/>'
         f'<g transform="translate(-10,0) scale({1 - 0.8 * open_k:.2f},1)"><rect x="0" y="-330" width="180" height="340" rx="14" fill="url(#d46dr)"/>'
         '<rect x="25" y="-300" width="130" height="120" rx="8" fill="none" stroke="#93c5fd" stroke-width="6"/>'
         '<circle cx="150" cy="-150" r="12" fill="#ffd166"/><circle cx="90" cy="-230" r="20" fill="none" stroke="#ffd166" stroke-width="6"/></g>'
         # lemon tree
         f'<g transform="rotate({sway} 420 0)"><rect x="405" y="-260" width="30" height="270" fill="#6b4f3a"/>'
         '<circle cx="420" cy="-330" r="140" fill="url(#d46tr)"/>'
         + "".join(f'<ellipse cx="{420 + 90 * math.cos(i * 1.3)}" cy="{-330 + 80 * math.sin(i * 1.3)}" rx="20" ry="15" fill="#ffe14d" stroke="#c9a227" stroke-width="3"/>' for i in range(7))
         + '</g>'
         '<rect x="-400" y="-130" width="60" height="50" rx="10" fill="#6c757d"/><rect x="-375" y="-80" width="10" height="90" fill="#495057"/>'
         '</g>')
    return toon(g)


def gps(x, y, s, t, label="CASA", km=None):
    """Old car sat-nav: gradient bezel, map with route line, pin, label."""
    pul = 0.5 + 0.5 * math.sin(t * 5)
    k = (t * 0.25) % 1
    g = (f'<g transform="translate({x},{y}) scale({s})">'
         '<defs><linearGradient id="d46gp" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#495057"/>'
         '<stop offset="1" stop-color="#111"/></linearGradient>'
         '<linearGradient id="d46mp" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#cfe8d5"/>'
         '<stop offset="1" stop-color="#95d5b2"/></linearGradient></defs>'
         '<rect x="-330" y="-230" width="660" height="460" rx="40" fill="rgba(0,0,0,.35)" transform="translate(14,18)"/>'
         '<rect x="-330" y="-230" width="660" height="460" rx="40" fill="url(#d46gp)"/>'
         '<rect x="-290" y="-190" width="580" height="340" rx="16" fill="url(#d46mp)"/>'
         '<path d="M-290 60 Q-100 0 60 40 T290 -20" stroke="#fff" stroke-width="26" fill="none"/>'
         '<path d="M-150 150 L-120 -190 M120 150 Q160 0 240 -190" stroke="#fff" stroke-width="16" fill="none"/>'
         '<path d="M-200 120 Q-100 20 40 30 T220 -110" stroke="#3a86ff" stroke-width="16" fill="none" stroke-linecap="round" '
         f'stroke-dasharray="40 24" stroke-dashoffset="{-200 * k:.0f}"/>'
         f'<g transform="translate(220,-110)"><path d="M0 0 C-40 -50 -40 -100 0 -100 C40 -100 40 -50 0 0Z" fill="{RED}"/>'
         '<circle cx="0" cy="-68" r="14" fill="#fff"/></g>'
         f'<circle cx="220" cy="-110" r="{40 + 20 * pul:.0f}" fill="{RED}" opacity=".2"/>'
         f'<rect x="-290" y="150" width="580" height="60" rx="10" fill="#1b263b"/>'
         f'<text x="0" y="195" {FONT} font-size="46" fill="#fff" text-anchor="middle">⌂ {label}{"  ·  " + km if km else ""}</text>'
         '<circle cx="-310" cy="0" r="10" fill="#80ed99"/></g>')
    return toon(g)


def car(x, y, s, t, flip=False):
    bob = 4 * math.sin(t * 8)
    g = (f'<g transform="translate({x},{y + bob:.0f}) scale({-s if flip else s},{s})">'
         '<defs><linearGradient id="d46cr" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#90be6d"/>'
         '<stop offset="1" stop-color="#43703a"/></linearGradient></defs>'
         '<ellipse cx="0" cy="100" rx="300" ry="26" fill="rgba(0,0,0,.35)"/>'
         '<path d="M-280 60 L-280 -20 Q-270 -50 -200 -60 L-130 -140 Q-100 -160 60 -160 Q120 -160 160 -70 L260 -50 Q290 -40 290 0 L290 60Z" fill="url(#d46cr)"/>'
         '<path d="M-110 -70 L-70 -130 L20 -130 L20 -70Z M40 -70 L40 -130 L110 -130 L140 -70Z" fill="#cde8f6"/>'
         '<rect x="250" y="-30" width="40" height="24" rx="6" fill="#ffd166"/><rect x="-290" y="-20" width="24" height="26" fill="#e63946"/>'
         '<circle cx="-170" cy="70" r="54" fill="#222"/><circle cx="-170" cy="70" r="22" fill="#adb5bd"/>'
         '<circle cx="170" cy="70" r="54" fill="#222"/><circle cx="170" cy="70" r="22" fill="#adb5bd"/></g>')
    return toon(g)


# ---------------------------------------------------------------- backgrounds
def bg_street(dusk=False):
    sky = ("#ff9e7a", "#ffd6a5") if dusk else ("#8ecae6", "#e0fbfc")
    return (f'<defs><linearGradient id="d46sk{int(dusk)}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{sky[0]}"/>'
            f'<stop offset="1" stop-color="{sky[1]}"/></linearGradient>'
            '<linearGradient id="d46rd" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6c757d"/>'
            '<stop offset="1" stop-color="#343a40"/></linearGradient></defs>'
            f'<rect width="1080" height="1920" fill="url(#d46sk{int(dusk)})"/>'
            '<circle cx="860" cy="330" r="90" fill="#fff3b0" opacity=".9"/>'
            # far: hills + cypresses
            '<path d="M0 900 Q250 700 520 860 T1080 780 L1080 1200 L0 1200Z" fill="#a7c957" opacity=".7"/>'
            '<path d="M0 1000 Q300 860 640 980 T1080 930 L1080 1250 L0 1250Z" fill="#6a994e" opacity=".8"/>'
            + "".join(f'<path d="M{80 + i * 230} 1000 q24 -160 48 0Z" fill="#386641"/>' for i in range(5))
            # mid: pavement + road
            + '<rect x="0" y="1200" width="1080" height="420" fill="#d6ccc2"/>'
            '<rect x="0" y="1620" width="1080" height="300" fill="url(#d46rd)"/>'
            + "".join(f'<rect x="{i * 240 + 40}" y="1760" width="120" height="16" fill="#fff"/>' for i in range(5))
            # near: curb
            + '<rect x="0" y="1605" width="1080" height="22" fill="#adb5bd"/>')


def bg_car():
    return ('<defs><linearGradient id="d46in" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8ecae6"/>'
            '<stop offset="1" stop-color="#cfe8d5"/></linearGradient>'
            '<linearGradient id="d46da" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3a3a3a"/>'
            '<stop offset="1" stop-color="#121212"/></linearGradient></defs>'
            '<rect width="1080" height="1920" fill="url(#d46in)"/>'
            '<path d="M0 820 Q300 700 600 800 T1080 760 L1080 1100 L0 1100Z" fill="#6a994e"/>'
            '<path d="M380 1100 L500 820 L580 820 L700 1100Z" fill="#6c757d"/>'
            '<path d="M-40 0 L1120 0 L1120 200 Q540 120 -40 200Z" fill="#1b1b1b"/>'
            '<rect x="0" y="1080" width="1080" height="840" fill="url(#d46da)"/>'
            '<circle cx="240" cy="1700" r="230" fill="none" stroke="#2b2b2b" stroke-width="50"/>'
            '<rect x="860" y="1200" width="40" height="300" rx="16" fill="#2b2b2b"/>'
            '<path d="M520 200 L520 300" stroke="#222" stroke-width="12"/><rect x="420" y="300" width="200" height="60" rx="14" fill="#222"/>')


# ---------------------------------------------------------------- scenes
def s0(t, a, W, D):  # hook: big sign from frame 0 + sat-nav "CASA"
    return (gps(540, 1350, 1.0 + 0.01 * math.sin(t * 2), t, "CASA", "40 km")
            + banner("¿ESTA ES", 470, 150, GOLD) + banner("SU CASA?", 640, 150, GOLD))


def s1(t, a, W, D):  # his father's old car drives to another village: same blue door, same lemon tree
    tp = wt(W, "puerta", D * 0.6)
    if t < tp:
        o = [gps(620, 1100, 0.85, t, "IR A CASA"), pablo(300, 1920, 1.35, face="smile")]
        o.append(text_pop("EL COCHE DE SU PADRE", 540, 420, ease(t / 0.3), size=78, fill=GOLD))
    else:
        o = [house(560, 1560, 1.15, t), pablo(230, 1880, 1.3, face="shock")]
        o.append(text_pop("MISMA PUERTA AZUL", 540, 420, ease((t - tp) / 0.3), size=84, fill=CYAN))
        o.append(text_pop("MISMO LIMONERO", 540, 540, ease((t - tp - 0.6) / 0.3), size=84, fill=GREEN))
    return "".join(o)


def s2(t, a, W, D):  # an old lady opens
    o = [house(620, 1560, 1.0, t, open_k=ease(t / 0.8)), old_lady(600, 1590, 0.7, face="smile"),
         pablo(230, 1880, 1.35, face="shock", tilt=1.5 * math.sin(t * 2))]
    o.append(text_pop("«CADA DOMINGO…", 540, 400, ease(t / 0.3), size=88, fill=GOLD))
    o.append(text_pop("SIN BAJARSE»", 540, 520, ease((t - 0.8) / 0.3), size=88, fill=GOLD))
    return "".join(o)


def s3(t, a, W, D):  # it was the house where his father was born
    tv = wt(W, "vendida", D * 0.5)
    o = [house(540, 1600, 1.15, t), car(540, 1790, 0.9, 0)]
    o.append(text_pop("AQUÍ NACIÓ SU PADRE", 540, 420, ease(t / 0.3), size=82, fill=GOLD))
    if t >= tv:
        o.append(text_pop("VENDIDA A LOS 10", 540, 540, ease((t - tv) / 0.3), size=80, fill="#fff"))
    return "".join(o)


def s4(t, a, W, D):  # twist: he copied it entirely; two houses side by side
    tc = wt(W, "copió", 0.4)
    o = [house(290, 1500, 0.72, t), house(800, 1500, 0.72, t),
         text_pop("=", 545, 1150, 1, size=200, fill="#fff")]
    if t >= tc:
        o.append(text_pop("¡LA COPIÓ!", 540, 420, ease((t - tc) / 0.3), size=140, fill=GOLD))
        o.append(text_pop("PARA NO ECHARLA DE MENOS", 540, 540, ease((t - tc - 0.5) / 0.3), size=60, fill=CYAN))
    o.append(pablo(540, 2000, 0.95, face="sad"))
    return "".join(o)


def s5(t, a, W, D):  # loop: the car parked in front of the twin house + question + follow
    o = [house(540, 1560, 0.95, t, night=True), car(540, 1790, 0.75, t),
         text_pop("¿QUÉ CASA", 540, 360, ease(t / 0.3), size=100, fill=GOLD),
         text_pop("ECHAS DE MENOS?", 540, 480, ease(t / 0.3), size=92, fill=GOLD),
         text_pop("COMENTA", 540, 700, ease((t - 0.4) / 0.3), size=110, fill="#fff")]
    o.append(end_bar(t, D))
    return "".join(o)


SCENES = [
    dict(bg=bg_car(), fn=s0),
    dict(bg=bg_street(), fn=s1),
    dict(bg=bg_street(), fn=s2),
    dict(bg=bg_street(), fn=s3),
    dict(bg=bg_street(True), fn=s4),
    dict(bg=bg_street(True), fn=s5),
]

META = dict(
    title="Pulsó «Ir a casa»… y llegó a otra casa idéntica",
    thumb="SU CASA, DUPLICADA",
    description="Pablo arranca el coche viejo de su padre y pulsa «Ir a casa». El GPS le lleva a otro pueblo, ante una "
                "casa igual que la suya: misma puerta azul, mismo limonero. Y abre una anciana que sabe quién es… "
                "Historia completa con giro final, en un solo vídeo. Ficción original. #shorts #misterio #historias #giroinesperado",
    tags=["historia completa", "misterio", "historias", "historia con giro final", "giro inesperado",
          "gps", "casa idéntica", "padre", "historia emotiva", "historia de misterio", "historias cortas",
          "ficción", "shorts"],
    pinned="¿Qué casa echas tú de menos? Te leo. Mañana, otra. Comenta y tienes buzón",
    related="Compró una foto antigua… y sale él en ella",
    made_for_kids=False,
)

facts = [
    ("Ficción original: personajes inventados (Pablo, su padre y la anciana); sin personas ni casos reales", "—",
     "no requiere verificación"),
]
