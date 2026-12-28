"""HISTORIA COMPLETA — "Una llave en su buzón… de un piso que no existe". Ficción original de un solo Short, con giro
final y sin continuación (CRECIMIENTO.md §12-13). Es la opción A votada en el Ep. 1 del Edificio para el piso 5 (idea
H11 de ideas.md; título acortado a ≤50 caracteres). Pasa en "el piso 5" del Edificio de los Misterios.

Elena (piso 5) encuentra en su buzón una llave con la etiqueta «5.º C» y una nota: «Gracias por cuidarla». En su
rellano solo hay A y B, y ningún vecino ha oído hablar del 5.º C. El portero saca los planos de 1958: su piso antes eran
dos, y su dormitorio era el 5.º C. Giro: la llave es de Julián, que nació en ese cuarto y la ha guardado 70 años; se muda
a una residencia y se la deja a quien vive ahora en su casa. Esa tarde vuelve a su cuarto: bajo la pintura siguen las
rayas de su altura de niño. Emotivo, sin terror, sin Navidad.

Ganchos candidatos:
  1. "Encontró en su buzón la llave de un piso que no existe."  <- elegido (imposible en 9 palabras, título votado)
  2. "En su rellano hay dos puertas… y alguien le dejó la llave de la tercera."
  3. "La llave decía 5.º C. En su planta no hay 5.º C."
Bucle: acaba con la llave en la mano de Elena; empieza con la misma llave en el buzón.
Cartel desde el fotograma 0 (sin fundido): "5.º C" / "¿NO EXISTE?".
Cierre: barra del edificio SUBS/50 + "¡Comenta y tu nombre sale en un buzón!" en los últimos ~2 s (copiada de 0033).
"""
import math
from art import person
from core import ease, wt

SUBS = 27  # suscriptores del canal para la barra del edificio (actualizar en cada tanda)

TAG = "HISTORIA COMPLETA"

LINES = [
    "Encontró en su buzón la llave de un piso que no existe.",
    "Elena vive en el piso cinco del Edificio de los Misterios. En su rellano solo hay dos puertas: A y B.",
    "La etiqueta decía: quinto C. Y una nota: gracias por cuidarla.",
    "Preguntó a todos los vecinos. Nadie había oído hablar del quinto C.",
    "Hasta que el portero sacó los planos de mil novecientos cincuenta y ocho: su piso antes eran dos.",
    "Su dormitorio era el quinto C. La llave era de Julián, que nació en ese cuarto y ahora se muda a una residencia.",
    "Esa tarde Julián volvió a su cuarto. Bajo la pintura seguían las rayitas de su altura de niño.",
    "¿Qué guardarías tú de la casa donde creciste? Comenta. Sígueme: cada día una historia nueva.",
]

RED, GOLD, CYAN, PINK, GREEN = "#e63946", "#ffd166", "#4cc9f0", "#f72585", "#80ed99"
FONT = 'font-family="DejaVu Sans" font-weight="bold"'
HAND = 'font-family="DejaVu Serif" font-style="italic"'
ELENA = dict(skin="tan", hair="curly", haircol="#3d2314", shirt="#e76f51", pants="#264653", shoes="#111")
JULIAN = dict(skin="light", hair="buzz", haircol="#dee2e6", shirt="#6c757d", pants="#3d405b", shoes="#5e3023")
PORTERO = dict(skin="brown", hair="short", haircol="#111", shirt="#1d3557", pants="#1d3557", shoes="#111")


def elena(x, y, s=1.0, flip=False, **kw):
    return person(x, y, s, flip=flip, **{**ELENA, **kw})


def julian(x, y, s=1.0, flip=False, **kw):
    return person(x, y, s, flip=flip, glasses=True, **{**JULIAN, **kw})


def portero(x, y, s=1.0, flip=False, **kw):
    return person(x, y, s, flip=flip, cap="#1d3557", **{**PORTERO, **kw})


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


# ---------------------------------------------------------------- props
def key(x, y, s=1.0, rot=0, glow=0.0, label="5.º C"):
    """Old brass key with paper tag."""
    o = [f'<g transform="translate({x},{y}) rotate({rot}) scale({s})">']
    if glow:
        o.append(f'<circle cx="0" cy="0" r="260" fill="{GOLD}" opacity="{0.22 * glow:.2f}"/>')
    o.append('<circle cx="-130" cy="0" r="70" fill="none" stroke="#b8860b" stroke-width="34"/>'
             '<rect x="-70" y="-17" width="260" height="34" rx="10" fill="#d4a017" stroke="#7a5b00" stroke-width="4"/>'
             '<path d="M140 17 v40 h20 v-40 M175 17 v55 h20 v-55" fill="#d4a017" stroke="#7a5b00" stroke-width="4"/>'
             '<line x1="-150" y1="-60" x2="-200" y2="-150" stroke="#8d6e63" stroke-width="5"/>'
             '<g transform="translate(-230,-200) rotate(-12)"><rect x="-80" y="-45" width="160" height="90" rx="8" '
             'fill="#fefae0" stroke="#111" stroke-width="5"/><circle cx="-66" cy="-28" r="7" fill="#111"/>'
             f'<text x="6" y="18" {FONT} font-size="44" fill="#111" text-anchor="middle">{label}</text></g></g>')
    return "".join(o)


def mailbox(x, y, s=1.0, open_k=0.0, num="5.º"):
    """Wall mailbox of the portal (flap opens)."""
    k = max(0.0, min(1.0, open_k))
    return (f'<g transform="translate({x},{y}) scale({s})">'
            '<rect x="-220" y="-170" width="440" height="340" rx="16" fill="#adb5bd" stroke="#111" stroke-width="8"/>'
            '<rect x="-170" y="-110" width="340" height="40" rx="8" fill="#111"/>'
            f'<rect x="-190" y="-40" width="380" height="{180 - 150 * k:.0f}" rx="10" fill="#ced4da" stroke="#111" stroke-width="6"/>'
            f'<rect x="-70" y="40" width="140" height="60" rx="6" fill="#fefae0" stroke="#111" stroke-width="4"/>'
            f'<text x="0" y="86" {FONT} font-size="40" fill="#111" text-anchor="middle">{num}</text></g>')


def note(x, y, s, k, lines=("Gracias por", "cuidarla.")):
    k = max(0.0, min(1.0, k))
    o = [f'<g transform="translate({x},{y}) rotate(4) scale({s * (0.6 + 0.4 * k):.2f})" opacity="{k:.2f}">'
         '<rect x="-230" y="-130" width="460" height="260" fill="#fff8e1" stroke="#111" stroke-width="5"/>']
    for i, ln in enumerate(lines):
        o.append(f'<text x="0" y="{-20 + i * 80}" {HAND} font-size="62" fill="#1d3557" text-anchor="middle">{ln}</text>')
    o.append('</g>')
    return "".join(o)


def flat_door(x, y, s, letter, ghost=False):
    """Landing door with letter plate; ghost = dashed outline (the missing C)."""
    if ghost:
        return (f'<g transform="translate({x},{y}) scale({s})"><rect x="-150" y="-330" width="300" height="660" fill="none" '
                'stroke="#fff" stroke-width="8" stroke-dasharray="26 18" opacity=".8"/>'
                f'<text x="0" y="20" {FONT} font-size="150" fill="#fff" opacity=".85" text-anchor="middle">?</text>'
                f'<text x="0" y="-370" {FONT} font-size="70" fill="#fff" text-anchor="middle">C</text></g>')
    return (f'<g transform="translate({x},{y}) scale({s})">'
            '<rect x="-150" y="-330" width="300" height="660" fill="#7f5539" stroke="#3a2010" stroke-width="10"/>'
            '<rect x="-110" y="-280" width="220" height="250" fill="none" stroke="#5e3023" stroke-width="6"/>'
            '<rect x="-110" y="20" width="220" height="250" fill="none" stroke="#5e3023" stroke-width="6"/>'
            f'<circle cx="110" cy="0" r="16" fill="{GOLD}"/>'
            f'<rect x="-50" y="-420" width="100" height="70" rx="10" fill="{GOLD}" stroke="#111" stroke-width="5"/>'
            f'<text x="0" y="-367" {FONT} font-size="52" fill="#111" text-anchor="middle">{letter}</text></g>')


def blueprint(x, y, s, k):
    """1958 plan: two flats (A and C) where now there is one; k draws the dividing wall in red."""
    k = max(0.0, min(1.0, k))
    o = [f'<g transform="translate({x},{y}) scale({s})">'
         '<rect x="-400" y="-320" width="800" height="640" fill="#1d4e89" stroke="#fff" stroke-width="8"/>']
    for i in range(1, 8):
        o.append(f'<line x1="{-400 + i * 100}" y1="-320" x2="{-400 + i * 100}" y2="320" stroke="#fff" stroke-width="1" opacity=".2"/>')
    o.append('<rect x="-340" y="-240" width="680" height="480" fill="none" stroke="#fff" stroke-width="10"/>'
             f'<text x="-170" y="20" {FONT} font-size="110" fill="#fff" text-anchor="middle">5.º A</text>'
             f'<text x="170" y="20" {FONT} font-size="110" fill="{GOLD}" text-anchor="middle" opacity="{k:.2f}">5.º C</text>'
             f'<line x1="20" y1="-240" x2="20" y2="{-240 + 480 * k:.0f}" stroke="{RED}" stroke-width="16"/>'
             f'<text x="0" y="300" {FONT} font-size="44" fill="#fff" text-anchor="middle">PLANO · 1958</text></g>')
    return "".join(o)


def height_marks(x, y, k):
    """Child height marks on a doorframe, revealed as paint peels off (k)."""
    k = max(0.0, min(1.0, k))
    o = [f'<g transform="translate({x},{y})">'
         '<rect x="-60" y="-700" width="120" height="900" fill="#fefae0" stroke="#3a2010" stroke-width="8"/>']
    marks = [("1948", 120), ("1950", 20), ("1952", -90), ("1954", -200), ("1956", -310), ("1958", -420)]
    for i, (yr, my) in enumerate(marks):
        a = max(0.0, min(1.0, k * len(marks) - i))
        o.append(f'<g opacity="{a:.2f}"><line x1="-50" y1="{my}" x2="50" y2="{my}" stroke="#1d3557" stroke-width="7"/>'
                 f'<text x="70" y="{my + 14}" {HAND} font-size="40" fill="#fff" stroke="#111" stroke-width="5" '
                 f'paint-order="stroke">{yr}</text></g>')
    o.append('</g>')
    return "".join(o)


# ---------------------------------------------------------------- backgrounds
def bg_navy():
    return ('<rect width="1080" height="1920" fill="#14213d"/>'
            '<circle cx="540" cy="1150" r="650" fill="#ffd166" opacity=".07"/>')


def bg_portal():
    """Portal of the building: tiles + row of mailboxes."""
    o = ['<rect width="1080" height="1920" fill="#c9ada7"/>']
    for i in range(9):
        o.append(f'<rect x="{i * 120}" y="1550" width="120" height="370" fill="{"#e9ecef" if i % 2 else "#495057"}"/>')
    return "".join(o)


def bg_landing():
    return ('<rect width="1080" height="1920" fill="#ddb892"/>'
            '<rect x="0" y="1550" width="1080" height="370" fill="#9c6644"/>'
            '<rect x="0" y="1540" width="1080" height="20" fill="#7f5539"/>')


def bg_room():
    """Elena's bedroom (the old 5.º C): blue wall, window with afternoon light."""
    return ('<rect width="1080" height="1920" fill="#a8dadc"/>'
            '<rect x="620" y="300" width="340" height="420" fill="#ffe8a3" stroke="#fff" stroke-width="18"/>'
            '<line x1="790" y1="300" x2="790" y2="720" stroke="#fff" stroke-width="12"/>'
            '<rect x="0" y="1550" width="1080" height="370" fill="#bc8a5f"/>')


# ---------------------------------------------------------------- scenes
def s0(t, a, W, D):  # hook: the key in the mailbox + big sign from frame 0
    return (mailbox(540, 1500, 1.1, open_k=1.0)
            + key(560, 1180, 1.15, rot=-8 + 3 * math.sin(t * 3), glow=0.6 + 0.4 * math.sin(t * 5))
            + banner("5.º C", 560, 200, "#fff") + banner("¿NO EXISTE?", 720, 110, GOLD))


def s1(t, a, W, D):  # Elena, piso 5; landing with only A and B
    tb = wt(W, "puertas", D * 0.7)
    o = [flat_door(250, 1220, 0.9, "A"), flat_door(830, 1220, 0.9, "B"), elena(540, 1700, 0.42, face="smile")]
    if t >= tb:
        o.append(text_pop("SOLO A Y B", 540, 520, ease((t - tb) / 0.3), size=100, fill=GOLD))
    return "".join(o)


def s2(t, a, W, D):  # the tag and the note
    tn = wt(W, "nota", D * 0.5)
    o = [key(560, 900, 1.3, rot=-6, glow=0.4), elena(860, 1760, 0.36, flip=True, face="shock")]
    if t >= tn:
        o.append(note(380, 1420, 1.0, ease((t - tn) / 0.4)))
    return "".join(o)


def s3(t, a, W, D):  # asks every neighbour; nobody knows
    tn = wt(W, "Nadie", D * 0.5)
    o = [flat_door(250, 1220, 0.9, "A"), flat_door(830, 1220, 0.9, "B"),
         flat_door(540, 1220, 0.75, "C", ghost=True), elena(540, 1720, 0.36, face="sad" if t >= tn else "smile")]
    if t >= tn:
        o.append(text_pop("NADIE LO CONOCE", 540, 500, ease((t - tn) / 0.3), size=88, fill="#fff"))
    return "".join(o)


def s4(t, a, W, D):  # concierge and the 1958 plans: it used to be two flats
    td = wt(W, "dos", D * 0.85)
    o = [blueprint(540, 900, 1.05, ease((t - td) / 0.6) if t >= td else 0.0),
         portero(260, 1720, 0.38, face="smile"), elena(820, 1720, 0.38, flip=True, face="shock" if t >= td else "smile")]
    if t >= td:
        o.append(text_pop("ERAN DOS PISOS", 540, 420, ease((t - td) / 0.3), size=96, fill=GOLD))
    return "".join(o)


def s5(t, a, W, D):  # twist: her bedroom was 5.º C; the key belongs to Julián
    tj = wt(W, "Julián", D * 0.4)
    if t < tj:
        return (flat_door(540, 1150, 0.95, "C") + elena(840, 1720, 0.38, flip=True, face="shock")
                + text_pop("SU DORMITORIO", 540, 420, ease(t / 0.3), size=100, fill=PINK))
    k = ease((t - tj) / 0.3)
    return (julian(380, 1700, 0.48, face="smile") + key(760, 1050, 0.75, rot=-20, glow=0.5)
            + text_pop("NACIÓ AHÍ", 540, 420, k, size=110, fill=GOLD)
            + text_pop("70 AÑOS CON LA LLAVE", 540, 560, ease((t - tj - 0.5) / 0.3), size=64, fill="#fff"))


def s6(t, a, W, D):  # Julián back in his room: height marks under the paint
    tr = wt(W, "rayitas", D * 0.6)
    o = [height_marks(540, 1260, ease((t - tr) / 1.2) if t >= tr else 0.0),
         julian(260, 1720, 0.4, face="joy"), elena(830, 1720, 0.38, flip=True, face="joy")]
    if t >= tr:
        o.append(text_pop("SU ALTURA DE NIÑO", 540, 420, ease((t - tr) / 0.3), size=80, fill=GOLD))
    return "".join(o)


def s7(t, a, W, D):  # loop: the key again + question + follow, then building bar (~2 s)
    o = [key(560, 1250, 1.0, rot=-8, glow=0.5),
         text_pop("¿QUÉ GUARDARÍAS TÚ", 540, 420, ease(t / 0.3), size=72, fill=GOLD),
         text_pop("DE LA CASA DONDE CRECISTE?", 540, 510, ease(t / 0.3), size=58, fill=GOLD),
         text_pop("COMENTA", 540, 640, ease((t - 0.4) / 0.3), size=90, fill="#fff"),
         text_pop("CADA DÍA UNA HISTORIA", 540, 1850, ease((t - 0.8) / 0.3), size=64, fill=PINK)]
    o.append(edificio_bar(t, D))
    return "".join(o)


SCENES = [
    dict(bg=bg_navy(), fn=s0),
    dict(bg=bg_landing(), fn=s1, h="Piso 5", sub="El Edificio de los Misterios"),
    dict(bg=bg_navy(), fn=s2),
    dict(bg=bg_landing(), fn=s3),
    dict(bg=bg_portal(), fn=s4),
    dict(bg=bg_room(), fn=s5),
    dict(bg=bg_room(), fn=s6, h="Esa tarde"),
    dict(bg=bg_navy(), fn=s7),
]

META = dict(
    title="Una llave en su buzón… de un piso que no existe",
    thumb="¿5.º C?",
    description="Elena encuentra en su buzón una llave con la etiqueta «5.º C». En su rellano solo hay A y B, y ningún "
                "vecino ha oído hablar de ese piso… Historia completa con giro final, en un solo vídeo. Pasa en el "
                "piso 5 de El Edificio de los Misterios (la historia que votasteis en el episodio 1). Ficción original. "
                "#shorts #misterio #historias #giroinesperado",
    tags=["historia completa", "misterio", "historias", "historia con giro final", "giro inesperado",
          "llave misteriosa", "piso que no existe", "buzón", "historia emotiva", "historia bonita",
          "el edificio de los misterios", "historias cortas", "ficción", "shorts"],
    pinned="¿Qué guardarías tú de la casa donde creciste? Te leo. La otra opción, mañana si la votáis. "
           "Esta noche, el piso 6. Y comenta: tu nombre puede salir en un buzón",
    related="Su abuela no tiene móvil… y le escribió un mensaje",
    made_for_kids=False,
)

facts = [
    ("Ficción original: personajes inventados (Elena, Julián y el portero); sin personas ni casos reales",
     "—", "no requiere verificación de datos"),
]
