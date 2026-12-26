"""HISTORIA COMPLETA — "Su piso tiene 3 cuartos… y el plano dibuja 4". Ficción original de un solo Short, con giro final
y sin continuación (CRECIMIENTO.md §12, idea H1 de ideas.md, reescrita). Pasa en "el piso 3" del Edificio de los
Misterios (serie de comunidad, channels/historias/EDIFICIO.md); es otra puerta del mismo rellano que Remedios (0029).

Nuria hereda el piso 3 de un abuelo al que nunca conoció. El plano tiene cuatro habitaciones; la casa, tres. Faltan tres
metros detrás del armario: una puerta tapada con papel pintado. Dentro, treinta regalos envueltos, uno por cumpleaños,
todos «Para Nuria». Giro: el abuelo se peleó con su madre antes de que Nuria naciera y nunca se atrevió a llamar; en el
último, una nota: «Por si algún día vienes a casa». Y vino. Humano, sin nada sobrenatural ni violento.

Ganchos candidatos:
  1. "Su piso tiene tres habitaciones… pero el plano dibuja cuatro."  <- elegido (imposible, visual, eco de la planta 13)
  2. "Detrás de su armario había una habitación que no sale en ninguna parte."
  3. "Midió su casa y le sobraban tres metros."
Bucle: acaba en el cuarto 4 con los regalos; empieza con el plano y el cuarto 4 marcado.
Cartel desde el fotograma 0 (sin fundido): "3 CUARTOS" / "¿Y EL 4.º?".
Cierre: barra del edificio SUBS/50 + "¡Comenta y tu nombre sale en un buzón!" en los últimos ~2 s.
"""
import math
from art import person
from core import ease, wt

SUBS = 27  # suscriptores del canal para la barra del edificio (actualizar en cada tanda)

TAG = "HISTORIA COMPLETA"

LINES = [
    "Su piso tiene tres habitaciones… pero el plano dibuja cuatro.",
    "Nuria heredó el piso tres del Edificio de los Misterios. Era de un abuelo al que nunca conoció.",
    "Midió todas las paredes. Faltaban tres metros, justo detrás del armario.",
    "Apartó el armario. Debajo del papel pintado había una puerta escondida.",
    "Dentro, treinta regalos envueltos. Uno por cada cumpleaños. Todos decían: para Nuria.",
    "Su abuelo se peleó con su madre antes de que ella naciera. Nunca se atrevió a llamar.",
    "En el último regalo había una nota: por si algún día vienes a casa. Y vino.",
    "¿Cuál habrías abierto primero? Comenta. Sígueme: cada día una historia nueva.",
]

RED, GOLD, CYAN, PINK, GREEN = "#e63946", "#ffd166", "#4cc9f0", "#f72585", "#80ed99"
FONT = 'font-family="DejaVu Sans" font-weight="bold"'
HAND = 'font-family="DejaVu Serif" font-style="italic"'
NURIA = dict(skin="tan", hair="curly", haircol="#111", shirt="#ffb703", pants="#023047", shoes="#111")


def nuria(x, y, s=1.0, flip=False, **kw):
    return person(x, y, s, flip=flip, **{**NURIA, **kw})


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
def plan(x, y, s=1.0, k4=1.0, pulse=0.0):
    """Blueprint of the flat: rooms 1-3 + room 4 behind the wardrobe (highlighted with k4)."""
    o = [f'<g transform="translate({x},{y}) scale({s})">'
         '<rect x="-420" y="-330" width="840" height="660" fill="#1d4e89" stroke="#fff" stroke-width="8"/>']
    for i in range(1, 14):
        o.append(f'<line x1="{-420 + i * 60}" y1="-330" x2="{-420 + i * 60}" y2="330" stroke="#fff" stroke-width="1" opacity=".15"/>')
    rooms = ((-400, -310, 380, 300, "1"), (0, -310, 400, 300, "2"), (-400, 10, 380, 300, "3"))
    for rx, ry, rw, rh, n in rooms:
        o.append(f'<rect x="{rx}" y="{ry}" width="{rw}" height="{rh}" fill="none" stroke="#fff" stroke-width="6"/>'
                 f'<text x="{rx + rw / 2}" y="{ry + rh / 2 + 30}" {FONT} font-size="90" fill="#fff" '
                 f'text-anchor="middle" opacity=".85">{n}</text>')
    if k4:
        op = 0.35 + 0.65 * k4
        o.append(f'<rect x="0" y="10" width="400" height="300" fill="{GOLD}" opacity="{0.25 * k4 + 0.15 * pulse:.2f}" '
                 f'stroke="{GOLD}" stroke-width="8" stroke-dasharray="22 14"/>'
                 f'<text x="200" y="200" {FONT} font-size="120" fill="{GOLD}" text-anchor="middle" opacity="{op:.2f}">4</text>')
    o.append(f'<text x="-400" y="-345" {FONT} font-size="36" fill="#fff">PLANO · PISO 3</text></g>')
    return "".join(o)


def wardrobe(x, y, s=1.0, shift=0.0):
    return (f'<g transform="translate({x + shift},{y}) scale({s})">'
            '<rect x="-200" y="-420" width="400" height="840" rx="12" fill="#9c6644" stroke="#3a2010" stroke-width="10"/>'
            '<line x1="0" y1="-400" x2="0" y2="400" stroke="#3a2010" stroke-width="8"/>'
            '<circle cx="-30" cy="0" r="14" fill="#ffd166"/><circle cx="30" cy="0" r="14" fill="#ffd166"/></g>')


def hidden_door(x, y, s=1.0, k=1.0):
    """Door appearing under torn wallpaper."""
    k = max(0.0, min(1.0, k))
    return (f'<g transform="translate({x},{y}) scale({s})">'
            f'<rect x="-190" y="-400" width="380" height="800" fill="#6f4518" stroke="#3a2010" stroke-width="10" opacity="{k:.2f}"/>'
            f'<circle cx="130" cy="20" r="18" fill="#ffd166" opacity="{k:.2f}"/>'
            f'<path d="M-260 -460 L260 -460 L260 {-460 + 920 * (1 - k):.0f} L-260 {-460 + 900 * (1 - k):.0f} Z" fill="#e9c46a" '
            'stroke="#bc6c25" stroke-width="6"/></g>')


def tape(x, y, t, k):
    """Tape measure stretching with '3 m'."""
    k = max(0.0, min(1.0, k))
    w = 600 * k
    return (f'<g transform="translate({x},{y})"><rect x="0" y="-30" width="{w:.0f}" height="60" fill="{GOLD}" stroke="#111" stroke-width="5"/>'
            + "".join(f'<line x1="{i * 40}" y1="-30" x2="{i * 40}" y2="0" stroke="#111" stroke-width="4"/>' for i in range(int(w / 40) + 1))
            + '<rect x="-90" y="-70" width="110" height="140" rx="20" fill="#e63946" stroke="#111" stroke-width="6"/></g>')


GIFT_COLS = (RED, CYAN, PINK, GREEN, GOLD, "#9d4edd", "#ff9f1c")


def gift(x, y, s, col, rib="#fff", label=None):
    o = (f'<g transform="translate({x:.0f},{y:.0f}) scale({s:.2f})">'
         f'<rect x="-60" y="-50" width="120" height="100" fill="{col}" stroke="#111" stroke-width="5"/>'
         f'<rect x="-10" y="-50" width="20" height="100" fill="{rib}"/><rect x="-60" y="-8" width="120" height="16" fill="{rib}"/>'
         f'<path d="M0 -50 Q-40 -90 -30 -55 M0 -50 Q40 -90 30 -55" fill="none" stroke="{rib}" stroke-width="8"/>')
    if label:
        o += (f'<rect x="20" y="15" width="70" height="40" rx="6" fill="#fefae0" stroke="#111" stroke-width="3"/>'
              f'<text x="55" y="44" {FONT} font-size="24" fill="#111" text-anchor="middle">{label}</text>')
    return o + '</g>'


def gift_pile(t, n=30, k=1.0, cx=540, base=1500):
    """Pyramid of 30 wrapped gifts (appear one by one with k)."""
    o, i = [], 0
    rows = (8, 7, 6, 5, 3, 1)
    for r, cnt in enumerate(rows):
        for c in range(cnt):
            if i >= n * k:
                break
            x = cx + (c - (cnt - 1) / 2) * 118
            y = base - r * 102
            o.append(gift(x, y, 0.95, GIFT_COLS[(i * 3) % 7]))
            i += 1
    return "".join(o)


def tag_card(x, y, txt, k, size=62):
    k = max(0.0, min(1.0, k))
    return (f'<g transform="translate({x},{y}) rotate(-5) scale({0.6 + 0.4 * k:.2f})" opacity="{k:.2f}">'
            '<rect x="-260" y="-70" width="520" height="140" rx="16" fill="#fefae0" stroke="#111" stroke-width="6"/>'
            '<circle cx="-220" cy="0" r="14" fill="none" stroke="#111" stroke-width="5"/>'
            f'<text x="20" y="22" {HAND} font-size="{size}" fill="#1d3557" text-anchor="middle">{txt}</text></g>')


def note(x, y, s, k):
    k = max(0.0, min(1.0, k))
    return (f'<g transform="translate({x},{y}) rotate(2) scale({s * (0.7 + 0.3 * k):.2f})" opacity="{k:.2f}">'
            '<rect x="-330" y="-200" width="660" height="400" rx="10" fill="#f8edeb" stroke="#111" stroke-width="7"/>'
            f'<text x="0" y="-60" {HAND} font-size="58" fill="#1d3557" text-anchor="middle">Por si algún día</text>'
            f'<text x="0" y="30" {HAND} font-size="58" fill="#1d3557" text-anchor="middle">vienes a casa.</text>'
            f'<text x="150" y="130" {HAND} font-size="44" fill="#6c584c" text-anchor="middle">— El abuelo</text></g>')


def phone(x, y, s, t):
    """Old phone that never rang: crossed-out call."""
    return (f'<g transform="translate({x},{y}) scale({s})">'
            '<rect x="-150" y="-60" width="300" height="160" rx="30" fill="#111" stroke="#adb5bd" stroke-width="6"/>'
            '<path d="M-170 -60 Q0 -160 170 -60 L130 -30 Q0 -100 -130 -30 Z" fill="#333" stroke="#adb5bd" stroke-width="6"/>'
            '<circle cx="0" cy="20" r="50" fill="#444" stroke="#adb5bd" stroke-width="4"/></g>')


def split_line(t):
    return ('<line x1="540" y1="900" x2="540" y2="1700" stroke="#fff" stroke-width="10" stroke-dasharray="30 20" '
            f'opacity="{0.5 + 0.3 * math.sin(t * 5):.2f}"/>')


# ---------------------------------------------------------------- backgrounds
def bg_blue():
    return ('<rect width="1080" height="1920" fill="#0b2545"/>'
            '<circle cx="540" cy="1100" r="650" fill="#4cc9f0" opacity=".07"/>')


def bg_flat():
    """Inherited piso 3: old floral wallpaper, wooden floor, boxes."""
    o = ['<rect width="1080" height="1920" fill="#e9c46a"/>']
    for r in range(9):
        for c in range(6):
            o.append(f'<circle cx="{90 + c * 180 + (r % 2) * 90}" cy="{120 + r * 170}" r="22" fill="#bc6c25" opacity=".35"/>')
    o.append('<rect x="0" y="1550" width="1080" height="370" fill="#7f5539"/>')
    for i in range(6):
        o.append(f'<line x1="0" y1="{1600 + i * 55}" x2="1080" y2="{1600 + i * 55}" stroke="#5e3023" stroke-width="4"/>')
    return "".join(o)


def bg_room4():
    """The hidden room: dust, warm lamp light."""
    return ('<rect width="1080" height="1920" fill="#2b1d14"/>'
            '<circle cx="540" cy="1150" r="720" fill="#ffd166" opacity=".14"/>'
            '<rect x="0" y="1560" width="1080" height="360" fill="#3a2a1e"/>')


def bg_sepia():
    return ('<rect width="1080" height="1920" fill="#6b4f3a"/>'
            '<rect x="0" y="1550" width="1080" height="370" fill="#4a3426"/>'
            '<rect x="20" y="20" width="1040" height="1880" fill="none" stroke="#fefae0" stroke-width="14" opacity=".4"/>')


# ---------------------------------------------------------------- scenes
def s0(t, a, W, D):  # hook: plan with 4 rooms — big sign from frame 0
    return (plan(540, 1250, 1.1, 1.0, 0.5 + 0.5 * math.sin(t * 5))
            + banner("3 CUARTOS", 520, 130, "#fff") + banner("¿Y EL 4.º?", 680, 120, GOLD))


def s1(t, a, W, D):  # Nuria inherits piso 3 from a grandfather she never met
    tn = wt(W, "nunca", D * 0.75)
    o = [nuria(330, 1680, 0.5, face="smile"),
         '<rect x="640" y="1380" width="260" height="190" fill="#d4a373" stroke="#111" stroke-width="6"/>'
         '<rect x="680" y="1240" width="200" height="140" fill="#d4a373" stroke="#111" stroke-width="6"/>']
    if t >= tn:
        o.append(text_pop("ABUELO", 740, 820, ease((t - tn) / 0.3), size=90, fill=RED))
        o.append(text_pop("DESCONOCIDO", 740, 930, ease((t - tn - 0.2) / 0.3), size=70, fill="#fff"))
    return "".join(o)


def s2(t, a, W, D):  # measuring: 3 metres missing behind the wardrobe
    tf = wt(W, "Faltaban", D * 0.35)
    ta = wt(W, "armario", D * 0.85)
    o = [wardrobe(780, 1150, 0.9), nuria(260, 1680, 0.45, face="shock" if t >= tf else "smile"),
         tape(160, 760, t, ease(t / 1.2))]
    if t >= tf:
        o.append(text_pop("FALTAN 3 METROS", 540, 560, ease((t - tf) / 0.3), size=84, fill=GOLD))
    if t >= ta:
        o.append(text_pop("?", 780, 1150, ease((t - ta) / 0.3), size=300, fill=PINK))
    return "".join(o)


def s3(t, a, W, D):  # she moves it: a door under the wallpaper
    tp = wt(W, "papel", D * 0.5)
    tdo = wt(W, "puerta", D * 0.85)
    k = ease((t - tp) / 1.0) if t >= tp else 0.0
    o = [hidden_door(600, 1100, 0.9, k), wardrobe(600, 1150, 0.9, shift=ease(t / 0.8) * 380),
         nuria(200, 1680, 0.42, face="shock")]
    if t >= tdo:
        o.append(text_pop("UNA PUERTA", 540, 520, ease((t - tdo) / 0.3), size=100, fill=GOLD))
    return "".join(o)


def s4(t, a, W, D):  # 30 wrapped gifts "para Nuria"
    tt = wt(W, "treinta", D * 0.15)
    tn = wt(W, "Nuria", D * 0.85)
    o = [gift_pile(t, 30, ease((t - tt) / 2.5))]
    o.append(text_pop("30 REGALOS", 540, 560, ease((t - tt) / 0.3), size=110, fill=GOLD))
    if t >= tn:
        o.append(tag_card(540, 760, "Para Nuria", ease((t - tn) / 0.3), size=70))
    return "".join(o)


def s5(t, a, W, D):  # twist: grandfather and mother fell out; he never dared to call
    tl = wt(W, "llamar", D * 0.85)
    o = [person(300, 1680, 0.46, skin="tan", hair="buzz", haircol="#e9ecef", shirt="#6c757d", pants="#343a40",
                face="sad", glasses=True),
         person(780, 1680, 0.46, skin="tan", hair="curly", haircol="#3a2010", shirt="#9d4edd", pants="#3d405b",
                flip=True, face="sad"),
         split_line(t), text_pop("SE PELEARON", 540, 560, ease(t / 0.3), size=96, fill=RED)]
    if t >= tl:
        o.append(phone(540, 900, 0.9, t))
        o.append(text_pop("NUNCA LLAMÓ", 540, 1150, ease((t - tl) / 0.3), size=80, fill="#fff"))
    return "".join(o)


def s6(t, a, W, D):  # the note in the last gift: "por si algún día vienes a casa". And she came.
    tv = wt(W, "vino", D * 0.9)
    o = [gift(540, 1350, 1.6, GOLD, label="30"), note(540, 900, 1.0, ease(t / 0.5))]
    if t >= tv:
        o.append(nuria(800, 1700, 0.42, flip=True, face="joy"))
        o.append(text_pop("Y VINO", 540, 520, ease((t - tv) / 0.3), size=130, fill=PINK))
    return "".join(o)


def s7(t, a, W, D):  # loop: room 4 with gifts + question + follow, then building bar (~2 s)
    o = [gift_pile(t, 30, 1.0, base=1560), nuria(900, 1700, 0.36, flip=True, face="joy"),
         text_pop("¿CUÁL ABRIRÍAS", 540, 470, ease(t / 0.3), size=78, fill=GOLD),
         text_pop("PRIMERO?", 540, 570, ease(t / 0.3), size=78, fill=GOLD),
         text_pop("COMENTA", 540, 700, ease((t - 0.4) / 0.3), size=90, fill="#fff"),
         text_pop("CADA DÍA UNA HISTORIA", 540, 1830, ease((t - 0.8) / 0.3), size=64, fill=PINK)]
    o.append(edificio_bar(t, D))
    return "".join(o)


SCENES = [
    dict(bg=bg_blue(), fn=s0),
    dict(bg=bg_flat(), fn=s1, h="Piso 3", sub="El Edificio de los Misterios"),
    dict(bg=bg_flat(), fn=s2),
    dict(bg=bg_flat(), fn=s3),
    dict(bg=bg_room4(), fn=s4, h="El cuarto 4"),
    dict(bg=bg_sepia(), fn=s5, h="Hace 30 años"),
    dict(bg=bg_room4(), fn=s6),
    dict(bg=bg_room4(), fn=s7),
]

META = dict(
    title="Su piso tiene 3 cuartos… y el plano dibuja 4",
    thumb="¿Y EL 4.º?",
    description="Nuria hereda el piso de un abuelo al que nunca conoció. El plano dibuja cuatro habitaciones; la casa "
                "solo tiene tres. Detrás del armario faltan tres metros… Historia completa con giro final, en un solo "
                "vídeo. Pasa en el piso 3 de El Edificio de los Misterios. Ficción original. "
                "#shorts #misterio #historias #giroinesperado",
    tags=["historia completa", "misterio", "historias", "historia con giro final", "giro inesperado",
          "habitación secreta", "plano", "herencia", "abuelo", "regalos", "historia emotiva",
          "el edificio de los misterios", "historias cortas", "ficción", "shorts"],
    pinned="¿Cuál habrías abierto primero? Te leo en comentarios. Mañana, episodio 1 del Edificio: los buzones se llenan",
    related="Compró un libro usado y dentro ponía su nombre",
    made_for_kids=False,
)

facts = [
    ("Ficción original: personajes inventados (Nuria, su madre y su abuelo); sin personas ni casos reales", "—",
     "no requiere verificación de datos"),
]
