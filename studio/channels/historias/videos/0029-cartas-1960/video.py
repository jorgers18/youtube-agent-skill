"""HISTORIA COMPLETA — "Cartas para un hombre que murió en 1960" (Navidad). Ficción original de un solo Short, con giro
final y sin continuación (CRECIMIENTO.md §12, idea H10 de ideas.md). Pasa en "el piso 1" del Edificio de los Misterios
(serie de comunidad, channels/historias/EDIFICIO.md).

Clara vive en el piso 1. Cada Navidad llega a su buzón un sobre sin sello ni remite: «Para Tomás, piso 1». Tomás murió
en 1960. Este año espera tras la puerta: a medianoche baja Remedios, la vecina del 3º (90 años). Giro: Tomás le pidió
matrimonio por carta en la Navidad de 1960 y murió antes de que ella contestara; desde entonces, cada Navidad, le
contesta «sí». Clara añade el nombre de Tomás a su buzón, junto al suyo. Humano, sin nada sobrenatural ni violento.

Ganchos candidatos:
  1. "Su buzón recibe cartas para un hombre que murió en 1960."   <- elegido (imposible, 11 palabras, encaja con los
     buzones de la serie del edificio)
  2. "Cada Navidad llega una carta para alguien que ya no existe."
  3. "Abrió su buzón y encontró una carta para un muerto."   (demasiado oscuro)
Bucle: acaba con el buzón con los dos nombres; empieza con el mismo buzón y el sobre.
Cartel desde el fotograma 0 (sin fundido): "MURIÓ EN 1960" + "¿QUIÉN LE ESCRIBE?".
Cierre: barra del edificio 23/50 + "¡Comenta y tu nombre sale en un buzón!" en los últimos ~2 s.
"""
import math
import random
from art import person
from core import ease, wt

TAG = "HISTORIA COMPLETA"

LINES = [
    "Su buzón recibe cartas para un hombre que murió en mil novecientos sesenta.",
    "Clara vive en el piso uno del Edificio de los Misterios. Cada Navidad llega un sobre: para Tomás, piso uno.",
    "Sin sello. Sin remite. Siempre la misma letra temblorosa.",
    "Este año esperó tras la puerta. A medianoche bajó la vecina del tercero, Remedios, de noventa años.",
    "Tomás me pidió matrimonio por carta en la Navidad del sesenta. Murió antes de que le contestara.",
    "Desde entonces, cada Navidad, le contesto: sí.",
    "Clara puso el nombre de Tomás en su buzón, junto al suyo.",
    "¿Tú la habrías abierto? Comenta. Sígueme: cada día una historia nueva.",
]

RED, GOLD, CYAN, PINK, GREEN = "#e63946", "#ffd166", "#4cc9f0", "#f72585", "#80ed99"
FONT = 'font-family="DejaVu Sans" font-weight="bold"'
HAND = 'font-family="DejaVu Serif" font-style="italic"'
CLARA = dict(skin="tan", hair="short", haircol="#6f1d1b", shirt="#2a9d8f", pants="#22223b", shoes="#111")
REME = dict(skin="light", hair="curly", haircol="#e9ecef", shirt="#9d4edd", pants="#3d405b", shoes="#111")


# ---------------------------------------------------------------- characters
def clara(x, y, s=1.0, flip=False, **kw):
    """Clara (≈30): red-brown hair, teal jumper, red Christmas scarf."""
    tr = f'translate({x},{y}) scale({-s if flip else s},{s})'
    scarf = (f'<g transform="{tr}"><path d="M-75 10 Q0 50 75 10 L75 40 Q0 80 -75 40 Z" fill="{RED}" stroke="#111" '
             'stroke-width="5"/><rect x="30" y="35" width="34" height="110" rx="10" fill="#c1121f" stroke="#111" '
             'stroke-width="5"/></g>')
    return person(x, y, s, flip=flip, **{**CLARA, **kw}) + scarf


def remedios(x, y, s=1.0, flip=False, **kw):
    """Remedios (90): white curly hair, glasses, lilac cardigan, shawl."""
    tr = f'translate({x},{y}) scale({-s if flip else s},{s})'
    shawl = (f'<g transform="{tr}"><path d="M-95 0 L95 0 L60 120 L0 160 L-60 120 Z" fill="#ffafcc" stroke="#111" '
             'stroke-width="5" opacity=".95"/></g>')
    return person(x, y, s, flip=flip, glasses=True, **{**REME, **kw}) + shawl


# ---------------------------------------------------------------- props
def text_pop(txt, x, y, k, size=120, fill=PINK):
    k = max(0.0, min(1.0, k))
    return (f'<g transform="translate({x},{y}) scale({0.6 + 0.4 * k:.2f})" opacity="{k:.2f}">'
            f'<text x="0" y="0" {FONT} font-size="{size}" fill="{fill}" stroke="#111" stroke-width="9" '
            f'paint-order="stroke" text-anchor="middle">{txt}</text></g>')


def banner(txt, y, size=150, fill=GOLD):
    """Static big sign (no fade): readable from frame 0."""
    return (f'<text x="540" y="{y}" {FONT} font-size="{size}" fill="{fill}" stroke="#111" stroke-width="12" '
            f'paint-order="stroke" text-anchor="middle">{txt}</text>')


def mailbox(x, y, s=1.0, names=("CLARA",), open_=0.0, glow=0.0):
    """Brass mailbox of the building's portal, door ajar with `open_`, name plates stacked."""
    o = [f'<g transform="translate({x},{y}) scale({s})">']
    if glow:
        o.append(f'<circle r="330" fill="{GOLD}" opacity="{0.18 * glow:.2f}"/>')
    o.append('<rect x="-230" y="-200" width="460" height="400" rx="20" fill="#b08968" stroke="#5e3023" stroke-width="12"/>'
             '<rect x="-170" y="-150" width="340" height="40" rx="8" fill="#3a2010"/>'
             '<text x="0" y="-180" ' + FONT + ' font-size="34" fill="#3a2010" text-anchor="middle">PISO 1</text>')
    for i, n in enumerate(names):
        o.append(f'<rect x="-150" y="{-60 + i * 80}" width="300" height="62" rx="8" fill="#fefae0" stroke="#5e3023" '
                 f'stroke-width="6"/><text x="0" y="{-17 + i * 80}" {FONT} font-size="38" fill="#3a2010" '
                 f'text-anchor="middle">{n}</text>')
    o.append('<circle cx="180" cy="150" r="16" fill="#ffd166" stroke="#5e3023" stroke-width="5"/>')
    if open_:
        o.append(f'<rect x="-230" y="-200" width="{460 * (1 - 0.8 * open_):.0f}" height="400" rx="20" fill="#7f5539" '
                 f'stroke="#5e3023" stroke-width="12" opacity=".9"/>')
    o.append('</g>')
    return "".join(o)


def envelope(x, y, s=1.0, k=1.0, rot=-6, to="Para Tomás", sub="piso 1"):
    k = max(0.0, min(1.0, k))
    return (f'<g transform="translate({x},{y}) rotate({rot}) scale({s * (0.6 + 0.4 * k):.2f})" opacity="{k:.2f}">'
            '<rect x="-300" y="-180" width="600" height="360" rx="14" fill="#fdf0d5" stroke="#111" stroke-width="8"/>'
            '<path d="M-300 -180 L0 30 L300 -180" fill="none" stroke="#c9ada7" stroke-width="8"/>'
            f'<text x="0" y="80" {HAND} font-size="62" fill="#3a2010" text-anchor="middle">{to}</text>'
            f'<text x="0" y="145" {HAND} font-size="44" fill="#6c584c" text-anchor="middle">{sub}</text>'
            '<path d="M200 -150 l50 0 l0 60 l-50 0 Z" fill="none" stroke="#adb5bd" stroke-width="5" stroke-dasharray="10 8"/></g>')


def stamp_no(x, y, txt, k):
    k = max(0.0, min(1.0, k))
    return (f'<g transform="translate({x},{y}) rotate(-12) scale({1.6 - 0.6 * k:.2f})" opacity="{k:.2f}">'
            f'<rect x="-210" y="-60" width="420" height="110" rx="14" fill="none" stroke="{RED}" stroke-width="10"/>'
            f'<text x="0" y="22" {FONT} font-size="62" fill="{RED}" text-anchor="middle">{txt}</text></g>')


def door(x, y, s=1.0, peep=0.0):
    """Flat door from inside with peephole light."""
    return (f'<g transform="translate({x},{y}) scale({s})">'
            '<rect x="-230" y="-520" width="460" height="1040" fill="#6f4518" stroke="#3a2010" stroke-width="12"/>'
            '<rect x="-180" y="-460" width="360" height="400" fill="none" stroke="#3a2010" stroke-width="8"/>'
            '<rect x="-180" y="20" width="360" height="420" fill="none" stroke="#3a2010" stroke-width="8"/>'
            f'<circle cx="0" cy="-300" r="22" fill="{GOLD}" opacity="{0.4 + 0.6 * peep:.2f}"/>'
            '<circle cx="170" cy="0" r="20" fill="#ffd166"/></g>')


def clock(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><circle r="110" fill="#fefae0" stroke="#111" stroke-width="10"/>'
            '<line x1="0" y1="0" x2="0" y2="-80" stroke="#111" stroke-width="12" stroke-linecap="round"/>'
            '<line x1="0" y1="0" x2="8" y2="-60" stroke="#111" stroke-width="16" stroke-linecap="round"/>'
            f'<text x="0" y="160" {FONT} font-size="50" fill="#fff" text-anchor="middle">00:00</text></g>')


def letter_sheet(x, y, s=1.0, k=1.0, lines=("Querida Remedios:", "¿Quieres casarte", "conmigo?", "— Tomás, 1960")):
    k = max(0.0, min(1.0, k))
    o = [f'<g transform="translate({x},{y}) rotate(3) scale({s * (0.7 + 0.3 * k):.2f})" opacity="{k:.2f}">'
         '<rect x="-300" y="-320" width="600" height="640" rx="10" fill="#f8edeb" stroke="#111" stroke-width="7"/>']
    for i in range(9):
        o.append(f'<line x1="-250" y1="{-220 + i * 60}" x2="250" y2="{-220 + i * 60}" stroke="#d6ccc2" stroke-width="3"/>')
    for i, l in enumerate(lines):
        o.append(f'<text x="-240" y="{-150 + i * 110}" {HAND} font-size="52" fill="#1d3557">{l}</text>')
    o.append('</g>')
    return "".join(o)


def heart(x, y, s, op):
    return (f'<path transform="translate({x:.0f},{y:.0f}) scale({s:.2f})" d="M0 10 C-20 -10 -10 -25 0 -12 C10 -25 20 -10 0 10Z" '
            f'fill="{PINK}" opacity="{op:.2f}"/>')


def snow(t, seed=3, n=50):
    random.seed(seed)
    o = []
    for _ in range(n):
        x0, y0, sp, r = random.randint(0, 1080), random.randint(0, 1920), random.uniform(60, 140), random.choice((4, 6, 8))
        y = (y0 + t * sp) % 1920
        o.append(f'<circle cx="{x0 + 20 * math.sin(t + y0):.0f}" cy="{y:.0f}" r="{r}" fill="#fff" opacity=".8"/>')
    return "".join(o)


def edificio_bar(t, D, subs=23, goal=50):
    """Closing card of the community series (last ~2 s): building bar 23/50 + comment CTA."""
    k = ease((t - (D - 2.2)) / 0.35)
    if k <= 0:
        return ""
    fw = 780 * subs / goal * min(1.0, k * 1.3)
    o = [f'<g opacity="{k:.2f}"><rect x="0" y="0" width="1080" height="1920" fill="#0b0b1a" opacity=".82"/>'
         # tiny building icon
         '<g transform="translate(540,640)"><rect x="-150" y="-60" width="300" height="200" fill="#4a4e69" stroke="#fff" stroke-width="6"/>'
         '<rect x="-40" y="40" width="80" height="100" fill="#ffd166"/>'
         + "".join(f'<rect x="{-130 + i * 55}" y="-40" width="40" height="30" fill="#b08968"/>' for i in range(5))
         + '<rect x="-60" y="-330" width="120" height="90" fill="none" stroke="#ffd166" stroke-width="5" stroke-dasharray="12 10"/>'
         '<text x="0" y="-270" ' + FONT + ' font-size="44" fill="#ffd166" text-anchor="middle">13</text></g>'
         f'<text x="540" y="920" {FONT} font-size="54" fill="#fff" text-anchor="middle">EL EDIFICIO DE LOS MISTERIOS</text>'
         '<rect x="140" y="990" width="800" height="100" rx="50" fill="#0d0f16" stroke="#fff" stroke-width="8"/>'
         f'<rect x="150" y="1000" width="{fw:.0f}" height="80" rx="40" fill="{PINK}"/>'
         f'<text x="540" y="1062" {FONT} font-size="56" fill="#fff" stroke="#111" stroke-width="3" paint-order="stroke" '
         f'text-anchor="middle">{subs} / {goal}</text>'
         f'<text x="540" y="1240" {FONT} font-size="64" fill="{GOLD}" stroke="#111" stroke-width="8" paint-order="stroke" '
         'text-anchor="middle">¡Comenta y tu nombre</text>'
         f'<text x="540" y="1330" {FONT} font-size="64" fill="{GOLD}" stroke="#111" stroke-width="8" paint-order="stroke" '
         'text-anchor="middle">sale en un buzón!</text></g>']
    return "".join(o)


# ---------------------------------------------------------------- backgrounds
def bg_portal():
    """Building portal at night: tiled floor, row of brass mailboxes, Christmas garland."""
    o = ['<rect width="1080" height="1920" fill="#1b263b"/>',
         '<rect x="0" y="1500" width="1080" height="420" fill="#415a77"/>']
    for i in range(10):
        o.append(f'<rect x="{i * 110}" y="1500" width="55" height="420" fill="#778da9" opacity=".25"/>')
    o.append('<path d="M0 230 Q135 300 270 230 Q405 300 540 230 Q675 300 810 230 Q945 300 1080 230" fill="none" '
             'stroke="#2d6a4f" stroke-width="30"/>')
    for i, c in enumerate((RED, GOLD, CYAN, PINK, GREEN, RED, GOLD, CYAN, PINK)):
        o.append(f'<circle cx="{60 + i * 120}" cy="{262 + 18 * math.sin(i * 1.7):.0f}" r="16" fill="{c}"/>')
    return "".join(o)


def bg_dark():
    return ('<rect width="1080" height="1920" fill="#0d1b2a"/>'
            '<circle cx="540" cy="900" r="620" fill="#ffd166" opacity=".06"/>')


def bg_stairs():
    o = ['<rect width="1080" height="1920" fill="#22223b"/>']
    for i in range(8):
        o.append(f'<rect x="{560 + i * 70}" y="{700 + i * 110}" width="600" height="110" fill="#4a4e69" stroke="#22223b" stroke-width="6"/>')
    o.append('<rect x="0" y="1500" width="1080" height="420" fill="#3d405b"/>')
    return "".join(o)


def bg_warm():
    return ('<rect width="1080" height="1920" fill="#3d2618"/>'
            '<circle cx="540" cy="1000" r="700" fill="#ff9f1c" opacity=".12"/>')


# ---------------------------------------------------------------- scenes
def s0(t, a, W, D):  # hook: envelope for a man who died in 1960 — big sign from frame 0
    return (mailbox(540, 1500, 0.8, open_=1.0) + envelope(540, 1080, 1.0, 1.0)
            + banner("MURIÓ EN 1960", 520, 118, GOLD) + banner("¿QUIÉN LE ESCRIBE?", 660, 82, "#fff"))


def s1(t, a, W, D):  # Clara, piso 1, Christmas envelope
    tp = wt(W, "Tomás", D * 0.75)
    o = [mailbox(700, 1050, 0.75, open_=1.0 if t >= tp else 0.0), clara(260, 1600, 0.5, face="smile")]
    if t >= tp:
        o.append(envelope(700, 1420, 0.6, ease((t - tp) / 0.4)))
    return "".join(o)


def s2(t, a, W, D):  # no stamp, no sender, shaky handwriting
    o = [envelope(540, 1050, 1.1, 1.0, rot=0)]
    for i, (w, txt) in enumerate((("sello", "SIN SELLO"), ("remite", "SIN REMITE"))):
        tw = wt(W, w, D * (0.15 + 0.3 * i))
        if t >= tw:
            o.append(stamp_no(540, 560 + i * 150, txt, ease((t - tw) / 0.25)))
    tl = wt(W, "temblorosa", D * 0.85)
    if t >= tl:
        o.append(text_pop("LETRA TEMBLOROSA", 540, 1500, ease((t - tl) / 0.3), size=80, fill=CYAN))
    return "".join(o)


def s3(t, a, W, D):  # she waits behind the door; at midnight the neighbour comes down
    tm = wt(W, "medianoche", D * 0.4)
    tr = wt(W, "Remedios", D * 0.7)
    o = [door(330, 1100, 0.8, 0.5 + 0.5 * math.sin(t * 3)), clara(300, 1640, 0.4, face="shock")]
    if t >= tm:
        o.append(clock(800, 560, 0.9))
    if t >= tr:
        o.append(remedios(820, 1520, 0.5 * (0.8 + 0.2 * ease((t - tr) / 0.4)), flip=True, face="sad"))
        o.append(text_pop("REMEDIOS · 90", 800, 1820, ease((t - tr) / 0.3), size=64, fill=GOLD))
    return "".join(o)


def s4(t, a, W, D):  # twist: the 1960 proposal letter
    tm = wt(W, "matrimonio", D * 0.3)
    o = [remedios(250, 1640, 0.42, face="sad")]
    if t >= tm:
        o.append(letter_sheet(640, 1000, 0.85, ease((t - tm) / 0.4)))
        o.append(banner("NAVIDAD DE 1960", 520, 100, GOLD))
    return "".join(o)


def s5(t, a, W, D):  # "every Christmas I answer: yes"
    ts = wt(W, "sí", D * 0.8)
    o = [remedios(540, 1640, 0.5, face="joy"),
         envelope(540, 1000, 0.85, 1.0, rot=-3, to="Para Tomás", sub="Navidad 2026")]
    if t >= ts:
        k = ease((t - ts) / 0.3)
        o.append(text_pop("«SÍ»", 540, 600, k, size=220, fill=PINK))
        for i in range(6):
            p = ((t - ts) * 0.8 + i / 6) % 1.0
            o.append(heart(200 + i * 135, 1400 - 700 * p, 2.4, 1 - p))
    return "".join(o)


def s6(t, a, W, D):  # Clara adds Tomás's name to her mailbox
    tn = wt(W, "suyo", D * 0.7)
    names = ("CLARA", "TOMÁS") if t >= tn else ("CLARA",)
    return (mailbox(540, 1050, 1.0, names=names, glow=1.0 if t >= tn else 0.0)
            + clara(240, 1640, 0.42, face="joy"))


def s7(t, a, W, D):  # loop: mailbox with both names + question + follow, then building bar (~2 s)
    o = [mailbox(540, 1300, 0.8, names=("CLARA", "TOMÁS"), open_=1.0), envelope(540, 1280, 0.45, 1.0),
         text_pop("¿LA HABRÍAS ABIERTO?", 540, 560, ease(t / 0.3), size=76, fill=GOLD),
         text_pop("COMENTA", 540, 680, ease((t - 0.4) / 0.3), size=90, fill="#fff"),
         text_pop("CADA DÍA UNA HISTORIA", 540, 1830, ease((t - 0.8) / 0.3), size=64, fill=PINK)]
    o.append(edificio_bar(t, D))
    return "".join(o)


SCENES = [
    dict(bg=bg_portal(), fn=s0),
    dict(bg=bg_portal(), fn=s1, h="Piso 1", sub="El Edificio de los Misterios"),
    dict(bg=bg_dark(), fn=s2),
    dict(bg=bg_stairs(), fn=s3, h="Medianoche"),
    dict(bg=bg_warm(), fn=s4, h="La vecina del 3.º"),
    dict(bg=bg_warm(), fn=s5),
    dict(bg=bg_portal(), fn=s6, h="Esa Navidad"),
    dict(bg=bg_portal(), fn=s7),
]

META = dict(
    title="Recibe cartas para un hombre que murió en 1960",
    thumb="MURIÓ EN 1960",
    description="Cada Navidad, el buzón de Clara recibe un sobre: «Para Tomás, piso 1». Sin sello, sin remite… y Tomás "
                "murió en 1960. Este año decide esperar tras la puerta. Historia completa de Navidad con giro final, en "
                "un solo vídeo. Pasa en el piso 1 de El Edificio de los Misterios. Ficción original. "
                "#shorts #navidad #misterio #historias #giroinesperado",
    tags=["historia completa", "historia de navidad", "misterio", "historias", "historia con giro final",
          "giro inesperado", "cartas", "buzón", "1960", "historia de amor", "historia emotiva", "vecina",
          "el edificio de los misterios", "historias cortas", "ficción", "shorts"],
    pinned="¿Tú la habrías abierto? Te leo en comentarios. Esta noche abre El Edificio de los Misterios: tu nombre "
           "puede estar en un buzón",
    related="Nieva cada noche… y su coche amanece sin nieve",
    made_for_kids=False,
)

facts = [
    ("Ficción original: personajes inventados (Clara, Tomás, Remedios); sin personas ni casos reales", "—",
     "no requiere verificación de datos"),
]
