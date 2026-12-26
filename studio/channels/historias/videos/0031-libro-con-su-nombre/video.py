"""HISTORIA COMPLETA — "Compró un libro usado y dentro ponía su nombre". Ficción original de un solo Short, con giro
final y sin continuación (CRECIMIENTO.md §12, idea H5 de ideas.md). Pasa en "el piso 2" del Edificio de los Misterios
(serie de comunidad, channels/historias/EDIFICIO.md).

Martín (piso 2) compra en el rastro un libro de un euro. En la primera página: «Para nuestro Martín, cuando llegue»,
fechado en 1991; él nació en 1992 y reconoce la letra de su madre. Giro: su madre se lo regaló a su padre de novios y
le prometió que su hijo se llamaría como el protagonista; su padre lo vendió en una mudanza y 30 años después el libro
volvió a casa. Humano, sin nada sobrenatural ni violento.

Ganchos candidatos:
  1. "Compró un libro de segunda mano… y en la primera página estaba su nombre."  <- elegido (imposible y visual)
  2. "Un libro de un euro sabía cómo se llamaba."
  3. "Alguien le dedicó un libro un año antes de que naciera."  (bueno, pero revela demasiado)
Bucle: acaba con el libro abierto por la dedicatoria; empieza con el mismo libro abierto.
Cartel desde el fotograma 0 (sin fundido): "¡ES SU NOMBRE!" + "¿QUIÉN LO ESCRIBIÓ?".
Cierre: barra del edificio SUBS/50 + "¡Comenta y tu nombre sale en un buzón!" en los últimos ~2 s.
"""
import math
from art import person
from core import ease, wt

SUBS = 27  # suscriptores del canal para la barra del edificio (actualizar en cada tanda)

TAG = "HISTORIA COMPLETA"

LINES = [
    "Compró un libro de segunda mano… y en la primera página estaba su nombre.",
    "Martín vive en el piso dos del Edificio de los Misterios. El libro costó un euro en el rastro.",
    "La dedicatoria decía: para nuestro Martín, cuando llegue. Fecha: mil novecientos noventa y uno.",
    "Martín nació en el noventa y dos. Y aquella letra la conocía: era la de su madre.",
    "Se lo enseñó. Ella se echó a reír y a llorar a la vez.",
    "Se lo regalé a tu padre de novios. Nuestro hijo se llamaría como el protagonista.",
    "Tu padre lo vendió en una mudanza. Treinta años después, ha vuelto a casa.",
    "¿Te llamas como alguien de un libro? Comenta. Sígueme: cada día una historia nueva.",
]

RED, GOLD, CYAN, PINK, GREEN = "#e63946", "#ffd166", "#4cc9f0", "#f72585", "#80ed99"
FONT = 'font-family="DejaVu Sans" font-weight="bold"'
HAND = 'font-family="DejaVu Serif" font-style="italic"'
MARTIN = dict(skin="light", hair="short", haircol="#3a2010", shirt="#e76f51", pants="#264653", shoes="#111")
MADRE = dict(skin="light", hair="curly", haircol="#adb5bd", shirt="#457b9d", pants="#3d405b", shoes="#111")


def martin(x, y, s=1.0, flip=False, **kw):
    return person(x, y, s, flip=flip, **{**MARTIN, **kw})


def madre(x, y, s=1.0, flip=False, **kw):
    return person(x, y, s, flip=flip, glasses=True, **{**MADRE, **kw})


# ---------------------------------------------------------------- helpers (barra del edificio copiada de 0029)
def text_pop(txt, x, y, k, size=120, fill=PINK):
    k = max(0.0, min(1.0, k))
    return (f'<g transform="translate({x},{y}) scale({0.6 + 0.4 * k:.2f})" opacity="{k:.2f}">'
            f'<text x="0" y="0" {FONT} font-size="{size}" fill="{fill}" stroke="#111" stroke-width="9" '
            f'paint-order="stroke" text-anchor="middle">{txt}</text></g>')


def banner(txt, y, size=150, fill=GOLD):
    """Static big sign (no fade): readable from frame 0."""
    return (f'<text x="540" y="{y}" {FONT} font-size="{size}" fill="{fill}" stroke="#111" stroke-width="12" '
            f'paint-order="stroke" text-anchor="middle">{txt}</text>')


def edificio_bar(t, D, subs=None, goal=50):
    """Closing card of the community series (last ~2 s): building bar SUBS/50 + comment CTA (copied from 0029)."""
    subs = SUBS if subs is None else subs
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


# ---------------------------------------------------------------- props
def book(x, y, s=1.0, open_=1.0, ded=True, glow=0.0, rot=0):
    """Old book: closed cover (open_=0) or open on the dedication page."""
    o = [f'<g transform="translate({x},{y}) rotate({rot}) scale({s})">']
    if glow:
        o.append(f'<circle r="420" fill="{GOLD}" opacity="{0.2 * glow:.2f}"/>')
    if open_ < 0.5:
        o.append('<rect x="-200" y="-280" width="400" height="560" rx="16" fill="#6a040f" stroke="#111" stroke-width="10"/>'
                 '<rect x="-160" y="-240" width="320" height="480" rx="8" fill="none" stroke="#ffd166" stroke-width="5"/>'
                 f'<text x="0" y="-60" {HAND} font-size="54" fill="#ffd166" text-anchor="middle">Las aventuras</text>'
                 f'<text x="0" y="10" {HAND} font-size="54" fill="#ffd166" text-anchor="middle">de Martín</text>'
                 '<rect x="70" y="140" width="110" height="70" rx="8" fill="#fefae0" stroke="#111" stroke-width="4"/>'
                 f'<text x="125" y="188" {FONT} font-size="36" fill="{RED}" text-anchor="middle">1 €</text>')
    else:
        o.append('<path d="M0 -270 Q-200 -300 -400 -260 L-400 280 Q-200 240 0 280 Z" fill="#fdf0d5" stroke="#111" stroke-width="8"/>'
                 '<path d="M0 -270 Q200 -300 400 -260 L400 280 Q200 240 0 280 Z" fill="#fefae0" stroke="#111" stroke-width="8"/>'
                 '<line x1="0" y1="-270" x2="0" y2="280" stroke="#9c6644" stroke-width="8"/>')
        for i in range(7):
            o.append(f'<line x1="-350" y1="{-180 + i * 60}" x2="-60" y2="{-180 + i * 60}" stroke="#d6ccc2" stroke-width="5"/>')
        if ded:
            o.append(f'<text x="200" y="-110" {HAND} font-size="44" fill="#1d3557" text-anchor="middle">Para nuestro</text>'
                     f'<text x="200" y="-20" {HAND} font-size="72" fill="{RED}" text-anchor="middle">Martín,</text>'
                     f'<text x="200" y="60" {HAND} font-size="44" fill="#1d3557" text-anchor="middle">cuando llegue.</text>'
                     f'<text x="200" y="170" {HAND} font-size="40" fill="#6c584c" text-anchor="middle">— 1991</text>')
    o.append('</g>')
    return "".join(o)


def stall():
    """Flea-market stall with book piles and a price sign."""
    o = ['<rect x="80" y="1250" width="920" height="70" fill="#9c6644" stroke="#111" stroke-width="6"/>',
         '<rect x="120" y="1320" width="30" height="300" fill="#7f5539"/><rect x="930" y="1320" width="30" height="300" fill="#7f5539"/>']
    cols = ("#264653", "#e9c46a", "#2a9d8f", "#6a040f", "#457b9d", "#bc6c25")
    for p in range(4):
        for i in range(4):
            o.append(f'<rect x="{150 + p * 210}" y="{1190 - i * 55}" width="170" height="50" rx="6" '
                     f'fill="{cols[(p + i) % 6]}" stroke="#111" stroke-width="4"/>')
    o.append('<path d="M60 700 L1020 700 L960 820 L120 820 Z" fill="#e63946" stroke="#111" stroke-width="6"/>')
    for i in range(8):
        o.append(f'<path d="M{120 + i * 105} 820 l52 0 l-26 50 Z" fill="#fff"/>')
    o.append(f'<text x="540" y="785" {FONT} font-size="60" fill="#fff" text-anchor="middle">TODO A 1 €</text>')
    return "".join(o)


def calendar(x, y, year, k, col):
    k = max(0.0, min(1.0, k))
    return (f'<g transform="translate({x},{y}) scale({0.6 + 0.4 * k:.2f})" opacity="{k:.2f}">'
            '<rect x="-170" y="-130" width="340" height="260" rx="20" fill="#fefae0" stroke="#111" stroke-width="8"/>'
            f'<rect x="-170" y="-130" width="340" height="70" rx="20" fill="{col}" stroke="#111" stroke-width="8"/>'
            f'<text x="0" y="80" {FONT} font-size="110" fill="#111" text-anchor="middle">{year}</text></g>')


def tear(x, y, t, ph=0):
    p = ((t * 0.9 + ph) % 1.0)
    return f'<ellipse cx="{x}" cy="{y + 120 * p:.0f}" rx="9" ry="14" fill="{CYAN}" opacity="{1 - p:.2f}"/>'


def boxes():
    """Moving boxes (the father's old move)."""
    o = []
    for i, (bx, by) in enumerate(((260, 1400), (520, 1440), (780, 1400), (390, 1220))):
        o.append(f'<rect x="{bx - 130}" y="{by - 100}" width="260" height="200" fill="#d4a373" stroke="#111" stroke-width="6"/>'
                 f'<line x1="{bx - 130}" y1="{by - 60}" x2="{bx + 130}" y2="{by - 60}" stroke="#bc6c25" stroke-width="10"/>')
    o.append(f'<text x="520" y="1460" {FONT} font-size="44" fill="#3a2010" text-anchor="middle">MUDANZA</text>')
    return "".join(o)


def arc_arrow(t):
    """Book travelling back home: dotted arc with a moving book."""
    o = ['<path d="M180 1350 Q540 700 900 1350" fill="none" stroke="#fff" stroke-width="8" stroke-dasharray="20 18" opacity=".7"/>']
    p = (t * 0.35) % 1.0
    bx = 180 + 720 * p
    by = 1350 - 1300 * p * (1 - p) * 2
    o.append(book(bx, by, 0.25, open_=0.0))
    return "".join(o)


def house(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-160 0 L0 -150 L160 0 Z" fill="{RED}" stroke="#111" stroke-width="8"/>'
            '<rect x="-130" y="0" width="260" height="200" fill="#fefae0" stroke="#111" stroke-width="8"/>'
            '<rect x="-30" y="80" width="60" height="120" fill="#7f5539"/><rect x="50" y="40" width="50" height="50" fill="#ffd166"/></g>')


# ---------------------------------------------------------------- backgrounds
def bg_market():
    return ('<rect width="1080" height="1920" fill="#8ecae6"/><circle cx="880" cy="300" r="110" fill="#ffd166"/>'
            '<rect x="0" y="1550" width="1080" height="370" fill="#adb5bd"/>')


def bg_room():
    """Piso 2 living room: wallpaper stripes, window, lamp light."""
    o = ['<rect width="1080" height="1920" fill="#3d405b"/>']
    for i in range(12):
        o.append(f'<rect x="{i * 90}" y="0" width="45" height="1550" fill="#4a4e69" opacity=".5"/>')
    o.append('<rect x="0" y="1550" width="1080" height="370" fill="#7f5539"/>'
             '<circle cx="540" cy="900" r="650" fill="#ffd166" opacity=".08"/>')
    return "".join(o)


def bg_dark():
    return ('<rect width="1080" height="1920" fill="#0d1b2a"/>'
            '<circle cx="540" cy="1000" r="620" fill="#ffd166" opacity=".07"/>')


def bg_warm():
    return ('<rect width="1080" height="1920" fill="#3d2618"/>'
            '<circle cx="540" cy="1000" r="700" fill="#ff9f1c" opacity=".12"/>')


def bg_sepia():
    return ('<rect width="1080" height="1920" fill="#6b4f3a"/>'
            '<rect x="0" y="1550" width="1080" height="370" fill="#4a3426"/>'
            '<rect x="20" y="20" width="1040" height="1880" fill="none" stroke="#fefae0" stroke-width="14" opacity=".4"/>')


# ---------------------------------------------------------------- scenes
def s0(t, a, W, D):  # hook: open book with his name — big sign from frame 0
    return (book(540, 1180, 1.15, glow=0.6 + 0.4 * math.sin(t * 4))
            + banner("¡ES SU NOMBRE!", 520, 104, GOLD) + banner("¿QUIÉN LO ESCRIBIÓ?", 660, 80, "#fff"))


def s1(t, a, W, D):  # Martín, piso 2, flea market, 1 euro
    te = wt(W, "euro", D * 0.75)
    o = [stall(), martin(300, 1680, 0.48, face="smile")]
    if t >= te:
        o.append(book(720, 1050, 0.45 * (0.8 + 0.2 * ease((t - te) / 0.3)), open_=0.0, rot=-8))
    return "".join(o)


def s2(t, a, W, D):  # the dedication + 1991
    tf = wt(W, "Fecha", D * 0.65)
    o = [book(540, 1050, 1.15)]
    if t >= tf:
        o.append(calendar(540, 1600, "1991", ease((t - tf) / 0.3), CYAN))
    return "".join(o)


def s3(t, a, W, D):  # born in 1992; mother's handwriting
    tn = wt(W, "noventa", D * 0.25)
    tl = wt(W, "letra", D * 0.55)
    tm = wt(W, "madre", D * 0.85)
    o = [martin(250, 1680, 0.45, face="shock")]
    if t >= tn:
        o.append(calendar(330, 560, "1991", 1.0, CYAN))
        o.append(calendar(750, 560, "1992", ease((t - tn) / 0.3), PINK))
        o.append(text_pop("NACIÓ AQUÍ", 750, 790, ease((t - tn) / 0.3), size=56, fill=PINK))
    if t >= tl:
        o.append(book(700, 1250, 0.6))
    if t >= tm:
        o.append(text_pop("¡LA LETRA DE SU MADRE!", 540, 1000, ease((t - tm) / 0.3), size=70, fill=GOLD))
    return "".join(o)


def s4(t, a, W, D):  # mother laughs and cries
    tr = wt(W, "reír", D * 0.5)
    o = [martin(280, 1680, 0.45, face="shock", flip=False), book(300, 1180, 0.3)]
    face = "joy" if t >= tr else "smile"
    o.append(madre(780, 1680, 0.48, flip=True, face=face))
    if t >= tr:
        o += [tear(740, 1180, t), tear(820, 1180, t, 0.5)]
    return "".join(o)


def s5(t, a, W, D):  # twist: gift to the father, the promise
    tp = wt(W, "protagonista", D * 0.8)
    o = [book(540, 900, 0.6, open_=0.0, glow=1.0),
         person(330, 1680, 0.45, skin="light", hair="curly", haircol="#3a2010", shirt="#f4a261", pants="#3d405b", face="joy"),
         person(750, 1680, 0.45, skin="light", hair="short", haircol="#111", shirt="#2a9d8f", pants="#22223b", flip=True, face="joy")]
    if t >= tp:
        o.append(text_pop("SU HIJO = MARTÍN", 540, 1260, ease((t - tp) / 0.3), size=80, fill=PINK))
    return "".join(o)


def s6(t, a, W, D):  # sold in a move; 30 years later it comes back home
    tt = wt(W, "Treinta", D * 0.45)
    if t < tt:
        return boxes() + text_pop("VENDIDO", 540, 800, ease(t / 0.3), size=110, fill=RED)
    k = ease((t - tt) / 0.3)
    return (arc_arrow(t) + house(900, 1450, 0.8)
            + text_pop("30 AÑOS DESPUÉS", 540, 560, k, size=88, fill=GOLD)
            + text_pop("VUELVE A CASA", 540, 690, ease((t - tt - 0.5) / 0.3), size=80, fill="#fff"))


def s7(t, a, W, D):  # loop: open book + question + follow, then building bar (~2 s)
    o = [book(540, 1250, 0.8, glow=0.6),
         text_pop("¿TE LLAMAS COMO", 540, 470, ease(t / 0.3), size=72, fill=GOLD),
         text_pop("UN PERSONAJE?", 540, 570, ease(t / 0.3), size=72, fill=GOLD),
         text_pop("COMENTA", 540, 700, ease((t - 0.4) / 0.3), size=90, fill="#fff"),
         text_pop("CADA DÍA UNA HISTORIA", 540, 1830, ease((t - 0.8) / 0.3), size=64, fill=PINK)]
    o.append(edificio_bar(t, D))
    return "".join(o)


SCENES = [
    dict(bg=bg_room(), fn=s0),
    dict(bg=bg_market(), fn=s1, h="Piso 2", sub="El Edificio de los Misterios"),
    dict(bg=bg_dark(), fn=s2),
    dict(bg=bg_room(), fn=s3),
    dict(bg=bg_warm(), fn=s4, h="Su madre"),
    dict(bg=bg_sepia(), fn=s5, h="1991"),
    dict(bg=bg_dark(), fn=s6),
    dict(bg=bg_room(), fn=s7),
]

META = dict(
    title="Compró un libro usado y dentro ponía su nombre",
    thumb="¡ES SU NOMBRE!",
    description="Martín compra un libro de un euro en el rastro. En la primera página, una dedicatoria: «Para nuestro "
                "Martín, cuando llegue»… fechada un año antes de que él naciera. Y la letra es de su madre. Historia "
                "completa con giro final, en un solo vídeo. Pasa en el piso 2 de El Edificio de los Misterios. "
                "Ficción original. #shorts #misterio #historias #giroinesperado",
    tags=["historia completa", "misterio", "historias", "historia con giro final", "giro inesperado", "libro usado",
          "dedicatoria", "rastro", "historia emotiva", "madre", "el edificio de los misterios", "historias cortas",
          "ficción", "shorts"],
    pinned="¿Te llamas como alguien de un libro? Te leo en comentarios. Esta noche, el piso 3. Y comenta: tu nombre "
           "puede salir en un buzón",
    related="Recibe cartas para un hombre que murió en 1960",
    made_for_kids=False,
)

facts = [
    ("Ficción original: personajes inventados (Martín y sus padres); sin personas ni casos reales", "—",
     "no requiere verificación de datos"),
]
