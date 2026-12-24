"""HISTORIA COMPLETA — "El coche sin nieve" (Nochebuena). Ficción original de un solo Short, con giro final y sin
continuación (CRECIMIENTO.md §12, idea H7 de ideas.md).

Nieva cada noche y todos los coches de la calle amanecen enterrados… menos el de Lucía, que aparece limpio diez días
seguidos. La víspera de Nochebuena deja una nota en el parabrisas: «¿QUIÉN ERES?». Por la mañana, debajo, una letra
temblorosa: «EL DE LOS BUENOS DÍAS». Giro: es don Ramón, el vecino del bajo, 87 años, que vive solo; Lucía es la única
que le saluda cada mañana y esta es su forma de dar las gracias. Esa Nochebuena hay un plato más en la mesa de Lucía.
Humano, sin nada sobrenatural ni violento.

Ganchos candidatos:
  1. "Nieva cada noche… y cada mañana su coche aparece sin un copo de nieve."  <- elegido (imposible, visual)
  2. "Toda la calle amanecía enterrada en nieve. Todo menos su coche."
  3. "Alguien le limpiaba el coche cada noche. Y no tenía sus llaves."
Bucle: acaba con la calle nevada y la mesa encendida; empieza con la misma calle nevada y el coche limpio.
Cartel desde el fotograma 0 (sin fundido): "SIN NIEVE" + "¿QUIÉN LO LIMPIA?".

Dibujos nuevos: calle nevada de noche con farola y copos, coches enterrados, coche limpio, Lucía con bufanda, nota en
el parabrisas, cepillo de nieve, ventana del bajo con un anciano (don Ramón), mesa de Nochebuena con plato extra.
"""
import math
import random
from art import person
from core import ease, wt

TAG = "HISTORIA COMPLETA"

LINES = [
    "Nieva cada noche… y cada mañana su coche aparece sin un copo de nieve.",
    "Todos los coches de la calle, enterrados. El de Lucía, reluciente. Diez días seguidos.",
    "Nadie tenía sus llaves. Nadie le debía nada.",
    "La víspera de Nochebuena dejó una nota en el parabrisas: ¿quién eres?",
    "Al amanecer, debajo, una letra temblorosa: el de los buenos días.",
    "Y Lucía lo entendió. Don Ramón, el vecino del bajo. Ochenta y siete años. Vive solo.",
    "Ella es la única que le saluda cada mañana. Era su forma de dar las gracias.",
    "Esa Nochebuena, en la mesa de Lucía, hubo un plato más.",
    "¿A quién invitarías tú esta noche? Comenta. Sígueme: cada día una historia nueva.",
]

RED, GOLD, CYAN, PINK, GREEN = "#e63946", "#ffd166", "#4cc9f0", "#f72585", "#2a9d8f"
FONT = 'font-family="DejaVu Sans" font-weight="bold"'
HAND = 'font-family="DejaVu Sans" font-weight="bold" font-style="italic"'
LUCIA = dict(skin="light", hair="curly", haircol="#8d5524", shirt="#e63946", pants="#22223b", shoes="#111")
RAMON = dict(skin="light", hair="buzz", haircol="#dee2e6", shirt="#6c584c", pants="#3d405b", shoes="#111")


# ---------------------------------------------------------------- characters
def lucia(x, y, s=1.0, flip=False, **kw):
    """Lucía (≈30): curly brown hair, red coat, green scarf."""
    tr = f'translate({x},{y}) scale({-s if flip else s},{s})'
    scarf = (f'<g transform="{tr}"><path d="M-95 -10 Q0 40 95 -10 L95 30 Q0 80 -95 30 Z" fill="{GREEN}"/>'
             f'<rect x="40" y="20" width="40" height="120" rx="12" fill="{GREEN}"/></g>')
    return person(x, y, s, flip=flip, **{**LUCIA, **kw}) + scarf


def ramon(x, y, s=1.0, flip=False, **kw):
    """Don Ramón (87): white buzz hair, glasses, brown cardigan, grey moustache."""
    tr = f'translate({x},{y}) scale({-s if flip else s},{s})'
    tache = f'<g transform="{tr}"><path d="M-50 -62 Q0 -40 50 -62 Q30 -48 0 -52 Q-30 -48 -50 -62 Z" fill="#ced4da"/></g>'
    return person(x, y, s, flip=flip, glasses=True, **{**RAMON, **kw}) + tache


# ---------------------------------------------------------------- props
def text_pop(txt, x, y, k, size=120, fill=PINK):
    return (f'<g transform="translate({x},{y}) scale({0.6 + 0.4 * k:.2f})" opacity="{k:.2f}">'
            f'<text x="0" y="0" {FONT} font-size="{size}" fill="{fill}" stroke="#111" stroke-width="9" '
            f'paint-order="stroke" text-anchor="middle">{txt}</text></g>')


def banner(txt, y, size=150, fill=GOLD):
    """Static big sign (no fade): readable from frame 0."""
    return (f'<text x="540" y="{y}" {FONT} font-size="{size}" fill="{fill}" stroke="#111" stroke-width="12" '
            f'paint-order="stroke" text-anchor="middle">{txt}</text>')


def snow(t, seed=3, n=70):
    """Falling snowflakes, looping."""
    random.seed(seed)
    o = []
    for _ in range(n):
        x0, y0, sp, r = random.randint(0, 1080), random.randint(0, 1920), random.uniform(80, 200), random.choice((4, 6, 8))
        y = (y0 + sp * t) % 1920
        x = x0 + 20 * math.sin(t * 1.5 + y0)
        o.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r}" fill="#fff" opacity=".85"/>')
    return "".join(o)


def car(x, y, s=1.0, col="#3a86ff", buried=False, note_k=0.0, note_txt=""):
    """Side view of a small car. buried=True covers it in a snow mound."""
    o = [f'<g transform="translate({x},{y}) scale({s})">']
    o.append(f'<path d="M-300 0 L-300 -110 Q-290 -140 -240 -150 L-150 -160 L-80 -250 L140 -250 L220 -160 L290 -140 '
             f'Q310 -120 310 -60 L310 0 Z" fill="{col}" stroke="#111" stroke-width="8"/>'
             '<path d="M-60 -235 L130 -235 L195 -165 L-115 -165 Z" fill="#a9d6e5" stroke="#111" stroke-width="6"/>'
             '<rect x="35" y="-235" width="14" height="72" fill="#111"/>'
             '<circle cx="-170" cy="0" r="62" fill="#222"/><circle cx="-170" cy="0" r="26" fill="#adb5bd"/>'
             '<circle cx="180" cy="0" r="62" fill="#222"/><circle cx="180" cy="0" r="26" fill="#adb5bd"/>'
             '<rect x="270" y="-110" width="40" height="28" rx="8" fill="#ffd166"/>')
    if note_k:
        o.append(f'<g opacity="{note_k:.2f}" transform="translate(70,-205) rotate(-6)">'
                 '<rect x="-70" y="-30" width="140" height="70" fill="#fff" stroke="#adb5bd" stroke-width="4"/>'
                 f'<text x="0" y="14" {HAND} font-size="26" fill="#1d3557" text-anchor="middle">{note_txt}</text></g>')
    if buried:
        o.append('<path d="M-360 40 Q-360 -200 -200 -260 Q0 -330 200 -270 Q370 -210 370 40 Z" fill="#f8f9fa" '
                 'stroke="#ced4da" stroke-width="6"/>'
                 '<path d="M-250 -150 Q-100 -200 60 -170" stroke="#dee2e6" stroke-width="10" fill="none"/>')
    else:
        o.append('<path d="M-300 6 L310 6" stroke="#fff" stroke-width="0"/>')
    o.append('</g>')
    return "".join(o)


def sparkle(x, y, t, k=1.0):
    a = 0.5 + 0.5 * math.sin(t * 8)
    return (f'<g transform="translate({x},{y}) scale({0.6 + 0.4 * a:.2f})" opacity="{k * a:.2f}">'
            '<path d="M0 -50 L12 -12 L50 0 L12 12 L0 50 L-12 12 L-50 0 L-12 -12 Z" fill="#fff"/></g>')


def big_note(x, y, s=1.0, k=1.0, t=0.0, reply=False):
    """Note from the windscreen: '¿QUIÉN ERES?' and, below, a shaky reply."""
    fy = 8 * math.sin(t * 2)
    o = [f'<g transform="translate({x},{y + fy:.0f}) rotate(-3) scale({s * (0.6 + 0.4 * k):.2f})" opacity="{k:.2f}">',
         '<rect x="-340" y="-300" width="680" height="600" fill="#fdfdfd" stroke="#adb5bd" stroke-width="6"/>']
    for i in range(1, 15):
        o.append(f'<line x1="-340" y1="{-300 + i * 40}" x2="340" y2="{-300 + i * 40}" stroke="#a2d2ff" stroke-width="2"/>')
    o.append(f'<text x="0" y="-150" {HAND} font-size="84" fill="#1d3557" text-anchor="middle">¿QUIÉN ERES?</text>')
    if reply:
        o.append(f'<g transform="translate(0,80) rotate(2)"><text x="0" y="0" {HAND} font-size="56" fill="{RED}" '
                 'text-anchor="middle" letter-spacing="3">El de los</text>'
                 f'<text x="0" y="90" {HAND} font-size="56" fill="{RED}" text-anchor="middle" letter-spacing="3">'
                 'buenos días</text></g>')
    o.append('</g>')
    return "".join(o)


def brush(x, y, s=1.0, rot=0):
    return (f'<g transform="translate({x},{y}) rotate({rot:.0f}) scale({s})">'
            '<rect x="-12" y="-260" width="24" height="260" rx="10" fill="#8d6e63" stroke="#111" stroke-width="5"/>'
            '<rect x="-90" y="-300" width="180" height="50" rx="12" fill="#2a9d8f" stroke="#111" stroke-width="5"/></g>')


def window_low(x, y, s=1.0, lit=True):
    """Ground-floor window with lace curtain and warm light."""
    return (f'<g transform="translate({x},{y}) scale({s})">'
            '<rect x="-230" y="-260" width="460" height="460" fill="#6c584c" stroke="#111" stroke-width="8"/>'
            f'<rect x="-200" y="-230" width="400" height="400" fill="{"#ffe8a3" if lit else "#1d2633"}"/>'
            '<path d="M-200 -230 Q-150 -50 -200 170 L-110 170 Q-90 -40 -110 -230 Z" fill="#fff" opacity=".7"/>'
            '<path d="M200 -230 Q150 -50 200 170 L110 170 Q90 -40 110 -230 Z" fill="#fff" opacity=".7"/>'
            '<rect x="-250" y="190" width="500" height="34" fill="#f8f9fa"/></g>')


def table(x, y, s=1.0, k_extra=1.0, t=0.0):
    """Christmas Eve table with candles and plates; the extra plate pops in."""
    fl = 0.85 + 0.15 * math.sin(t * 9)
    o = [f'<g transform="translate({x},{y}) scale({s})">',
         '<ellipse cx="0" cy="0" rx="460" ry="140" fill="#e63946" stroke="#111" stroke-width="8"/>',
         '<ellipse cx="0" cy="-10" rx="430" ry="118" fill="#fff" opacity=".18"/>']
    for px in (-280, 0, 280):
        o.append(f'<ellipse cx="{px}" cy="0" rx="90" ry="34" fill="#f8f9fa" stroke="#adb5bd" stroke-width="5"/>')
    o.append(f'<g opacity="{k_extra:.2f}"><ellipse cx="0" cy="80" rx="{90 * k_extra:.0f}" ry="{34 * k_extra:.0f}" '
             'fill="#ffd166" stroke="#111" stroke-width="5"/></g>')
    for cx in (-140, 140):
        o.append(f'<rect x="{cx - 14}" y="-140" width="28" height="110" fill="#fefae0" stroke="#111" stroke-width="4"/>'
                 f'<ellipse cx="{cx}" cy="-160" rx="{14 * fl:.0f}" ry="{26 * fl:.0f}" fill="#ff9f1c"/>')
    o.append('</g>')
    return "".join(o)


# ---------------------------------------------------------------- backgrounds
def bg_street():
    """Snowy street at night: sky, houses, lamp post, snowy ground."""
    random.seed(11)
    o = ['<defs><linearGradient id="skyS" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#03071e"/>'
         '<stop offset="1" stop-color="#1d3557"/></linearGradient></defs>', '<rect width="1080" height="1920" fill="url(#skyS)"/>']
    for _ in range(50):
        o.append(f'<circle cx="{random.randint(0, 1080)}" cy="{random.randint(0, 800)}" r="2" fill="#fff" opacity=".6"/>')
    for bx, bh, c in ((0, 700, "#2b2d42"), (300, 560, "#3d405b"), (620, 760, "#2b2d42"), (880, 620, "#3d405b")):
        o.append(f'<rect x="{bx}" y="{1500 - bh}" width="260" height="{bh}" fill="{c}"/>'
                 f'<path d="M{bx - 10} {1500 - bh} Q{bx + 130} {1460 - bh} {bx + 270} {1500 - bh} L{bx + 270} {1520 - bh} '
                 f'L{bx - 10} {1520 - bh} Z" fill="#f8f9fa"/>')
        for wy in range(1560 - bh, 1440, 140):
            o.append(f'<rect x="{bx + 50}" y="{wy}" width="60" height="70" fill="#ffd166" opacity=".5"/>'
                     f'<rect x="{bx + 150}" y="{wy}" width="60" height="70" fill="#1d2633"/>')
    o.append('<rect x="980" y="900" width="18" height="620" fill="#495057"/><circle cx="989" cy="890" r="40" fill="#fff3b0"/>'
             '<circle cx="989" cy="890" r="160" fill="#fff3b0" opacity=".15"/>'
             '<rect x="0" y="1500" width="1080" height="420" fill="#e9ecef"/>'
             '<path d="M0 1500 Q270 1470 540 1500 Q810 1530 1080 1500 L1080 1540 L0 1540 Z" fill="#fff"/>')
    return "".join(o)


def bg_close():
    return ('<rect width="1080" height="1920" fill="#1d3557"/>'
            '<rect x="0" y="1300" width="1080" height="620" fill="#f8f9fa"/>')


def bg_warm():
    return ('<rect width="1080" height="1920" fill="#3d2618"/>'
            '<circle cx="540" cy="1100" r="700" fill="#ff9f1c" opacity=".14"/>'
            '<path d="M0 0 L1080 0 L1080 60 L0 60 Z" fill="#2a9d8f"/>'
            + "".join(f'<circle cx="{60 + i * 120}" cy="70" r="16" fill="{("#e63946", "#ffd166", "#4cc9f0")[i % 3]}"/>'
                      for i in range(9)))


# ---------------------------------------------------------------- scenes
def s0(t, a, W, D):  # hook: buried cars and one clean car — big sign from frame 0
    return (car(230, 1720, 0.6, "#8d99ae", buried=True) + car(830, 1720, 0.6, "#6d597a", buried=True)
            + car(540, 1560, 0.85, "#e63946") + sparkle(700, 1380, t) + sparkle(380, 1450, t + 1)
            + snow(t) + banner("SIN NIEVE", 560, 190, GOLD) + banner("¿QUIÉN LO LIMPIA?", 700, 84, "#fff"))


def s1(t, a, W, D):  # all buried, hers shining, ten days in a row
    td = wt(W, "Diez", D * 0.75)
    o = [car(230, 1720, 0.6, "#8d99ae", buried=True), car(830, 1720, 0.6, "#6d597a", buried=True),
         car(540, 1560, 0.85, "#e63946"), sparkle(700, 1380, t), lucia(160, 1500, 0.4, face="shock"), snow(t, 5)]
    if t >= td:
        o.append(text_pop("10 DÍAS", 540, 620, ease((t - td) / 0.3), size=160, fill=GOLD))
    return "".join(o)


def s2(t, a, W, D):  # nobody has her keys
    tn = wt(W, "debía", D * 0.6)
    o = [lucia(540, 1500, 0.65, face="sad"),
         text_pop("SIN LLAVES", 540, 600, ease(t / 0.3), size=120, fill="#fff")]
    if t >= tn:
        o.append(text_pop("SIN DEUDAS", 540, 760, ease((t - tn) / 0.3), size=120, fill=GOLD))
    return "".join(o) + snow(t, 6, 40)


def s3(t, a, W, D):  # Dec 23: a note on the windscreen
    k = ease(t / 0.5)
    return (car(540, 1500, 1.2, "#e63946", note_k=k, note_txt="¿QUIÉN?") + lucia(180, 1560, 0.4, face="smile")
            + text_pop("23 DE DICIEMBRE", 540, 600, ease(t / 0.3), size=90, fill=GOLD) + snow(t, 7, 50))


def s4(t, a, W, D):  # the reply
    tr = wt(W, "buenos", D * 0.6)
    return big_note(540, 1050, 1.1, ease(t / 0.4), t, reply=t >= tr) + snow(t, 8, 30)


def s5(t, a, W, D):  # twist: don Ramón, ground floor, 87, alone
    tr = wt(W, "Ramón", D * 0.3)
    ta = wt(W, "solo", D * 0.85)
    o = [window_low(540, 1000, 1.2)]
    if t >= tr:
        o.append(ramon(540, 1220, 0.5 * (0.8 + 0.2 * ease((t - tr) / 0.4)), face="smile"))
        o.append(banner("DON RAMÓN", 560, 130, RED))
    o.append(brush(860, 1700, 0.9, -20 + 15 * math.sin(t * 3)))
    if t >= ta:
        o.append(text_pop("87 AÑOS · SOLO", 540, 1560, ease((t - ta) / 0.3), size=80, fill="#fff"))
    return "".join(o) + snow(t, 9, 35)


def s6(t, a, W, D):  # she greets him every morning; his thank-you
    tg = wt(W, "gracias", D * 0.7)
    o = [lucia(300, 1560, 0.5, face="joy", flip=False), ramon(780, 1560, 0.5, flip=True, face="joy"),
         text_pop("¡BUENOS DÍAS!", 540, 650, ease(t / 0.3), size=100, fill="#fff")]
    if t >= tg:
        o.append(text_pop("GRACIAS", 540, 820, ease((t - tg) / 0.3), size=140, fill=GOLD))
    return "".join(o) + snow(t, 10, 40)


def s7(t, a, W, D):  # Christmas Eve: one more plate
    tp = wt(W, "plato", D * 0.6)
    k = ease((t - tp) / 0.4) if t >= tp else 0.0
    o = [lucia(260, 1250, 0.45, face="joy"), ramon(820, 1250, 0.45, flip=True, face="joy"),
         table(540, 1500, 1.0, k, t), banner("NOCHEBUENA", 560, 130, GOLD)]
    if t >= tp:
        o.append(text_pop("+1 PLATO", 540, 760, k, size=120, fill=RED))
    return "".join(o)


def s8(t, a, W, D):  # loop: snowy street, clean car, question + follow
    return (car(540, 1560, 0.85, "#e63946") + sparkle(700, 1380, t) + snow(t, 3)
            + text_pop("¿A QUIÉN INVITARÍAS?", 540, 560, ease(t / 0.3), size=80, fill=GOLD)
            + text_pop("COMENTA", 540, 680, ease((t - 0.5) / 0.3), size=90, fill="#fff")
            + text_pop("CADA DÍA UNA HISTORIA", 540, 1830, ease((t - 1.0) / 0.3), size=64, fill=PINK))


SCENES = [
    dict(bg=bg_street(), fn=s0),
    dict(bg=bg_street(), fn=s1, h="Toda la calle"),
    dict(bg=bg_close(), fn=s2, h="Nadie"),
    dict(bg=bg_street(), fn=s3, h="Una nota"),
    dict(bg=bg_close(), fn=s4, h="La respuesta"),
    dict(bg=bg_street(), fn=s5),
    dict(bg=bg_street(), fn=s6, h="Cada mañana"),
    dict(bg=bg_warm(), fn=s7),
    dict(bg=bg_street(), fn=s8),
]

META = dict(
    title="Nieva cada noche… y su coche amanece sin nieve",
    thumb="SIN NIEVE",
    description="Nieva cada noche y todos los coches de la calle amanecen enterrados… menos el de Lucía. Diez días "
                "seguidos. Nadie tiene sus llaves. La víspera de Nochebuena deja una nota en el parabrisas: «¿Quién "
                "eres?». La respuesta lo cambia todo. Historia completa de Navidad con giro final, en un solo vídeo. "
                "Ficción original. #shorts #nochebuena #navidad #historias #giroinesperado",
    tags=["historia completa", "historia de navidad", "nochebuena", "navidad", "misterio", "historias",
          "historia con giro final", "giro inesperado", "nieve", "vecino", "historia emotiva", "historias cortas",
          "buenos días", "ficción", "shorts"],
    pinned="Feliz Nochebuena. ¿A quién invitarías tú esta noche a tu mesa? Te leo en comentarios. "
           "Sígueme: cada día una historia nueva.",
    related="Vive en un 9º piso… y le escriben en la ventana (historia completa, 0026-ventana-piso-9)",
    made_for_kids=False,
)

facts = [
    ("Ficción original: personajes inventados (Lucía, don Ramón); sin personas ni casos reales", "—",
     "no requiere verificación de datos"),
]
