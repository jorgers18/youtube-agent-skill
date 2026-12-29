"""HISTORIA COMPLETA — "Le llegó una carta… que escribió él con 8 años". Ficción original de un solo Short, con giro
final y sin continuación (CRECIMIENTO.md §12-13: emotivo-cotidiano con objeto imposible). Pasa en "el piso 7" del
Edificio de los Misterios.

Hugo (38 años, piso 7) recibe en su buzón una carta con su propia letra de niño: un dibujo y «Hugo, si estás triste,
llama a mamá». No recuerda haberla escrito y nadie de su familia la ha enviado. El remite: Colegio San Blas, 3.º B,
1996. Giro: su maestra, doña Pilar, hizo a la clase escribir a su yo del futuro y guardó las cartas treinta años; hoy,
con 89, las ha ido enviando una a una. Detrás: «Eras el último». Y Hugo llama a su madre. Sin terror, sin Navidad.

Ganchos candidatos:
  1. "Le llegó una carta escrita por él mismo… con ocho años."  <- elegido (imposible + cotidiano, se entiende en 1 s)
  2. "En su buzón había una carta con su letra… de cuando tenía ocho años."
  3. "Alguien le escribió con su letra de niño… treinta años después."
Bucle: acaba con el sobre infantil en pantalla; empieza con el mismo sobre.
Cartel desde el fotograma 0 (sin fundido): "SU LETRA" / "¿CON 8 AÑOS?".
Cierre: barra del edificio SUBS/50 + "¡Comenta y tu nombre sale en un buzón!" en los últimos ~2 s (copiada de 0036).
"""
import math
from art import person
from core import ease, wt

SUBS = 27  # suscriptores del canal para la barra del edificio (actualizar en cada tanda)

TAG = "HISTORIA COMPLETA"

LINES = [
    "Le llegó una carta escrita por él mismo… con ocho años.",
    "Hugo vive en el piso siete del Edificio de los Misterios. La letra del sobre era la suya, de niño.",
    "Dentro había un dibujo y una frase: Hugo, si estás triste, llama a mamá.",
    "Él no recordaba haberla escrito. Y nadie de su familia la había enviado.",
    "En el sobre había un remite: Colegio San Blas, tercero B, mil novecientos noventa y seis.",
    "Su maestra, doña Pilar, les hizo escribir a su yo del futuro. Y guardó las cartas treinta años.",
    "Hoy tiene ochenta y nueve, y las ha ido enviando una a una. Detrás ponía: eras el último. Y Hugo llamó a su madre.",
    "¿Qué te dirías a ti mismo con ocho años? Comenta. Sígueme: cada día una historia nueva.",
]

RED, GOLD, CYAN, PINK, GREEN = "#e63946", "#ffd166", "#4cc9f0", "#f72585", "#80ed99"
FONT = 'font-family="DejaVu Sans" font-weight="bold"'
HAND = 'font-family="DejaVu Serif" font-style="italic"'
KID = 'font-family="DejaVu Sans" font-style="italic"'
HUGO = dict(skin="light", hair="short", haircol="#3d2b1f", shirt="#3a86ff", pants="#22223b", shoes="#111")
PILAR = dict(skin="light", hair="curly", haircol="#e9ecef", shirt="#9d4edd", pants="#3d405b", shoes="#5e3023")


def hugo(x, y, s=1.0, flip=False, **kw):
    return person(x, y, s, flip=flip, **{**HUGO, **kw})


def pilar(x, y, s=1.0, flip=False, **kw):
    return person(x, y, s, flip=flip, glasses=True, **{**PILAR, **kw})


# ---------------------------------------------------------------- helpers (barra del edificio copiada de 0032)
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


def phone_call(x, y, s, name="Papá"):
    return (f'<g transform="translate({x},{y}) scale({s})">'
            '<rect x="-150" y="-280" width="300" height="560" rx="40" fill="#111" stroke="#adb5bd" stroke-width="6"/>'
            '<rect x="-130" y="-240" width="260" height="480" rx="14" fill="#264653"/>'
            f'<text x="0" y="-120" {FONT} font-size="52" fill="#fff" text-anchor="middle">{name}</text>'
            f'<text x="0" y="-60" {FONT} font-size="30" fill="{GREEN}" text-anchor="middle">en llamada</text>'
            '<circle cx="0" cy="150" r="45" fill="#e63946"/></g>')


def note(x, y, s, k, lines=("Me llevó un año.", "Papá")):
    k = max(0.0, min(1.0, k))
    o = [f'<g transform="translate({x},{y}) rotate(-4) scale({s * (0.6 + 0.4 * k):.2f})" opacity="{k:.2f}">'
         '<rect x="-280" y="-120" width="560" height="240" fill="#fff8e1" stroke="#111" stroke-width="5"/>']
    for i, ln in enumerate(lines):
        o.append(f'<text x="0" y="{-15 + i * 85}" {HAND} font-size="62" fill="#1d3557" text-anchor="middle">{ln}</text>')
    o.append('</g>')
    return "".join(o)


def bubble(x, y, txt, k, size=54):
    k = max(0.0, min(1.0, k))
    w = len(txt) * size * 0.55 + 80
    return (f'<g transform="translate({x},{y}) scale({0.6 + 0.4 * k:.2f})" opacity="{k:.2f}">'
            f'<rect x="{-w / 2:.0f}" y="-60" width="{w:.0f}" height="110" rx="40" fill="#fff" stroke="#111" stroke-width="6"/>'
            f'<path d="M-20 48 L-50 110 L20 48 Z" fill="#fff" stroke="#111" stroke-width="6"/>'
            f'<rect x="-40" y="40" width="80" height="14" fill="#fff"/>'
            f'<text x="0" y="14" {HAND} font-size="{size}" fill="#111" text-anchor="middle">{txt}</text></g>')


def bg_night():
    return ('<rect width="1080" height="1920" fill="#1b1b3a"/>'
            '<circle cx="540" cy="1150" r="650" fill="#ffd166" opacity=".07"/>')


# ---------------------------------------------------------------- props
def envelope(x, y, s, back=False, glow=True, t=0.0):
    """Envelope addressed in a child's wobbly handwriting (front) or with the school sender (back)."""
    o = [f'<g transform="translate({x},{y}) scale({s}) rotate({2 * math.sin(t * 2):.2f})">']
    if glow:
        o.append(f'<circle cx="0" cy="0" r="420" fill="{GOLD}" opacity="{0.10 + 0.05 * math.sin(t * 4):.2f}"/>')
    o.append('<rect x="-330" y="-210" width="660" height="420" rx="16" fill="#fdf0d5" stroke="#3a2010" stroke-width="8"/>')
    if not back:
        o.append('<rect x="190" y="-180" width="110" height="130" fill="#e63946" stroke="#fff" stroke-width="6" '
                 'stroke-dasharray="10 6"/><circle cx="245" cy="-115" r="30" fill="#ffd166"/>'
                 f'<text x="-40" y="20" {KID} font-size="66" fill="#1d3557" text-anchor="middle" '
                 'transform="rotate(-3)">Para Hugo</text>'
                 f'<text x="-40" y="110" {KID} font-size="46" fill="#1d3557" text-anchor="middle" '
                 'transform="rotate(2)">(el de mayor)</text>')
    else:
        o.append('<path d="M-330 -210 L0 40 L330 -210" fill="none" stroke="#3a2010" stroke-width="6"/>'
                 f'<text x="0" y="110" {FONT} font-size="40" fill="#1d3557" text-anchor="middle">Colegio San Blas</text>'
                 f'<text x="0" y="170" {FONT} font-size="40" fill="#1d3557" text-anchor="middle">3.º B · 1996</text>')
    o.append('</g>')
    return "".join(o)


def kid_drawing(x, y, s, k=1.0):
    """Crayon drawing: house, sun, a boy and his mum + the sentence."""
    k = max(0.0, min(1.0, k))
    return (f'<g transform="translate({x},{y}) scale({s * (0.7 + 0.3 * k):.2f}) rotate(-2)" opacity="{k:.2f}">'
            '<rect x="-400" y="-430" width="800" height="860" fill="#fff" stroke="#111" stroke-width="6"/>'
            '<circle cx="250" cy="-300" r="70" fill="#ffd166" stroke="#f4a261" stroke-width="10"/>'
            '<path d="M-330 -80 L-200 -220 L-70 -80 Z" fill="#e63946" stroke="#111" stroke-width="6"/>'
            '<rect x="-310" y="-80" width="220" height="170" fill="#f4a261" stroke="#111" stroke-width="6"/>'
            '<circle cx="60" cy="-80" r="40" fill="none" stroke="#111" stroke-width="8"/>'
            '<path d="M60 -40 V60 M60 60 L30 130 M60 60 L90 130 M20 0 H180" stroke="#111" stroke-width="8" fill="none"/>'
            '<circle cx="200" cy="-110" r="50" fill="none" stroke="#9d4edd" stroke-width="8"/>'
            '<path d="M200 -60 L140 130 H260 Z" fill="none" stroke="#9d4edd" stroke-width="8"/>'
            f'<text x="0" y="260" {KID} font-size="54" fill="#1d3557" text-anchor="middle">Hugo, si estás triste,</text>'
            f'<text x="0" y="340" {KID} font-size="54" fill="#1d3557" text-anchor="middle">llama a mamá</text></g>')


def mailboxes(x, y, s=1.0):
    """Portal mailboxes 3.º-8.º, the 7.º highlighted."""
    o = [f'<g transform="translate({x},{y}) scale({s})">']
    for i in range(6):
        cx, cy = -260 + (i % 3) * 260, -120 + (i // 3) * 220
        hi = i == 4
        o.append(f'<rect x="{cx - 110}" y="{cy - 90}" width="220" height="180" rx="10" '
                 f'fill="{"#e9c46a" if hi else "#8d99ae"}" stroke="#111" stroke-width="6"/>'
                 f'<rect x="{cx - 70}" y="{cy - 60}" width="140" height="16" fill="#111"/>'
                 f'<text x="{cx}" y="{cy + 50}" {FONT} font-size="44" fill="#111" text-anchor="middle">{3 + i}.º</text>')
    o.append('</g>')
    return "".join(o)


def stack_letters(x, y, s, n_left):
    o = [f'<g transform="translate({x},{y}) scale({s})">']
    for i in range(n_left):
        o.append(f'<rect x="{-150 + (i % 2) * 8}" y="{-i * 26}" width="300" height="180" rx="8" fill="#fdf0d5" '
                 'stroke="#3a2010" stroke-width="5"/>')
    o.append('</g>')
    return "".join(o)


# ---------------------------------------------------------------- backgrounds
def bg_portal():
    return ('<rect width="1080" height="1920" fill="#cdb4db"/>'
            '<rect x="0" y="1550" width="1080" height="370" fill="#6d6875"/>')


def bg_flat():
    """Piso 7: warm green wall, window, wooden floor."""
    return ('<rect width="1080" height="1920" fill="#a3b18a"/>'
            '<rect x="760" y="700" width="260" height="380" fill="#0b2545" stroke="#fff" stroke-width="18"/>'
            '<circle cx="840" cy="790" r="30" fill="#fefae0"/>'
            '<rect x="0" y="1550" width="1080" height="370" fill="#7f5539"/>')


def bg_class():
    """Sepia classroom 1996: blackboard 'Querido yo del futuro'."""
    return ('<rect width="1080" height="1920" fill="#e9d8a6"/>'
            '<rect x="90" y="560" width="900" height="420" fill="#2d6a4f" stroke="#7f5539" stroke-width="20"/>'
            f'<text x="540" y="740" {HAND} font-size="64" fill="#fff" text-anchor="middle">Querido yo</text>'
            f'<text x="540" y="840" {HAND} font-size="64" fill="#fff" text-anchor="middle">del futuro:</text>'
            '<rect x="0" y="1550" width="1080" height="370" fill="#bb9457"/>'
            '<rect x="20" y="20" width="1040" height="1880" fill="none" stroke="#7f5539" stroke-width="14" opacity=".4"/>')


def bg_pilar():
    return ('<rect width="1080" height="1920" fill="#f2cc8f"/>'
            '<rect x="80" y="620" width="300" height="400" fill="#bde0fe" stroke="#fff" stroke-width="16"/>'
            '<rect x="0" y="1550" width="1080" height="370" fill="#9c6644"/>')


# ---------------------------------------------------------------- scenes
def s0(t, a, W, D):  # hook: the child's envelope + big sign from frame 0
    return (envelope(540, 1250, 1.2, t=t) + banner("SU LETRA", 560, 190, "#fff") + banner("¿CON 8 AÑOS?", 730, 120, GOLD))


def s1(t, a, W, D):  # Hugo at the mailboxes, piso 7; it's his handwriting
    tm = wt(W, "suya", D * 0.75)
    o = [mailboxes(540, 1000, 1.0), hugo(780, 1760, 0.42, flip=True, face="shock" if t >= tm else "smile"),
         envelope(330, 1480, 0.45, glow=False, t=t)]
    if t >= tm:
        o.append(text_pop("SU LETRA DE NIÑO", 540, 520, ease((t - tm) / 0.3), size=86, fill=GOLD))
    return "".join(o)


def s2(t, a, W, D):  # the drawing + sentence
    return kid_drawing(540, 1050, 1.0, ease(t / 0.5)) + hugo(880, 1800, 0.3, flip=True, face="sad")


def s3(t, a, W, D):  # he doesn't remember; family didn't send it
    tn = wt(W, "nadie", D * 0.5)
    o = [hugo(540, 1700, 0.55, face="shock"),
         text_pop("?", 300, 900, ease(t / 0.3), size=220, fill="#fff"),
         text_pop("?", 640, 760, ease((t - 0.3) / 0.3), size=180, fill="#fff")]
    if t >= tn:
        o.append(text_pop("NADIE LA ENVIÓ", 540, 500, ease((t - tn) / 0.3), size=96, fill=PINK))
    return "".join(o)


def s4(t, a, W, D):  # back of the envelope: sender
    tr = wt(W, "remite", D * 0.2)
    o = [envelope(540, 1050, 1.25, back=True, t=t), hugo(850, 1780, 0.32, flip=True, face="shock")]
    if t >= tr:
        o.append(text_pop("REMITE: SU COLEGIO", 540, 480, ease((t - tr) / 0.3), size=80, fill=GOLD))
    return "".join(o)


def s5(t, a, W, D):  # 1996 classroom: write to your future self; kept 30 years
    tt = wt(W, "treinta", D * 0.75)
    o = [pilar(860, 1700, 0.45, flip=True, face="joy")]
    for i, x in enumerate((180, 400, 620)):
        o.append(person(x, 1760, 0.26, skin=("light", "tan", "light")[i], hair=("short", "curly", "slick")[i],
                        haircol=("#3d2b1f", "#111", "#7f4f24")[i], shirt=("#3a86ff", "#ef476f", "#06d6a0")[i],
                        face="joy"))
        o.append(f'<rect x="{x - 70}" y="1560" width="140" height="30" fill="#fff" stroke="#111" stroke-width="4"/>')
    if t >= tt:
        o.append(text_pop("30 AÑOS GUARDADAS", 540, 450, ease((t - tt) / 0.3), size=84, fill=PINK))
    return "".join(o)


def s6(t, a, W, D):  # Pilar today, 89, sending them one by one; "eras el último"; Hugo calls his mum
    tu = wt(W, "último", D * 0.6)
    tl = wt(W, "llamó", D * 0.8)
    if t < tl:
        n = max(1, 6 - int(t * 2))
        o = [pilar(300, 1720, 0.5, face="joy"), stack_letters(780, 1500, 1.0, n),
             text_pop("89 AÑOS", 540, 620, ease(t / 0.3), size=110, fill="#fff")]
        if t >= tu:
            o.append(note(540, 1050, 1.0, ease((t - tu) / 0.4), lines=("Eras el último.", "Pilar")))
        return "".join(o)
    k = ease((t - tl) / 0.3)
    return (phone_call(620, 1000, 1.0, name="Mamá") + hugo(250, 1720, 0.4, face="joy")
            + text_pop("Y LLAMÓ A SU MADRE", 540, 430, k, size=84, fill=PINK))


def s7(t, a, W, D):  # loop: the envelope + question + follow, then building bar (~2 s)
    o = [envelope(540, 1300, 0.95, t=t),
         text_pop("¿QUÉ TE DIRÍAS", 540, 420, ease(t / 0.3), size=84, fill=GOLD),
         text_pop("CON 8 AÑOS?", 540, 520, ease(t / 0.3), size=84, fill=GOLD),
         text_pop("COMENTA", 540, 650, ease((t - 0.4) / 0.3), size=90, fill="#fff"),
         text_pop("CADA DÍA UNA HISTORIA", 540, 1850, ease((t - 0.8) / 0.3), size=64, fill=PINK)]
    o.append(edificio_bar(t, D))
    return "".join(o)


SCENES = [
    dict(bg=bg_night(), fn=s0),
    dict(bg=bg_portal(), fn=s1, h="Piso 7", sub="El Edificio de los Misterios"),
    dict(bg=bg_flat(), fn=s2),
    dict(bg=bg_flat(), fn=s3),
    dict(bg=bg_night(), fn=s4),
    dict(bg=bg_class(), fn=s5, h="1996"),
    dict(bg=bg_pilar(), fn=s6, h="Hoy"),
    dict(bg=bg_night(), fn=s7),
]

META = dict(
    title="Le llegó una carta… que escribió él con 8 años",
    thumb="¿SU LETRA CON 8 AÑOS?",
    description="En el buzón de Hugo hay una carta con su propia letra… de cuando tenía ocho años. Él no recuerda "
                "haberla escrito y nadie de su familia la ha enviado. Historia completa con giro final, en un solo "
                "vídeo. Pasa en el piso 7 de El Edificio de los Misterios. Ficción original. "
                "#shorts #misterio #historias #giroinesperado",
    tags=["historia completa", "misterio", "historias", "historia con giro final", "giro inesperado",
          "carta al futuro", "carta a mi yo del futuro", "maestra", "cápsula del tiempo", "historia emotiva",
          "historia bonita", "el edificio de los misterios", "historias cortas", "ficción", "shorts"],
    pinned="¿Qué te dirías a ti mismo con 8 años? Te leo. "
           "Esta noche, el piso 8: el ascensor que para solo. Y comenta: tu nombre puede salir en un buzón",
    related="Una caja de música rota… empezó a sonar sola",
    made_for_kids=False,
)

facts = [
    ("Ficción original: personajes inventados (Hugo, doña Pilar, su madre; el Colegio San Blas es inventado); "
     "sin personas ni casos reales", "—", "no requiere verificación de datos"),
]
