"""HISTORIA COMPLETA — "Una caja de música rota… empezó a sonar sola". Ficción original de un solo Short, con giro final
y sin continuación (CRECIMIENTO.md §12-13: emotivo-cotidiano con objeto imposible). Pasa en "el piso 6" del Edificio de
los Misterios (idea nueva; la opción B del Ep. 1, el ascensor, queda para mañana si se vota).

Sara se acaba de mudar sola al piso 6. Entre las cajas trae la caja de música de su madre, rota desde hace veinte años.
La primera noche suena sola a las nueve en punto; la segunda, otra vez. Llama a su padre, que la ayudó con la mudanza:
"No sé de qué me hablas". Abre la caja: una pieza nueva, un temporizador diminuto y una nota: «Me llevó un año. Papá».
Giro: su padre, que nunca sabe decir las cosas, la arregló con un relojero y la programó a las nueve, la hora en que su
madre le cantaba esa canción para dormir, para que no estuviera sola en su primera casa. Sin terror, sin Navidad.

Ganchos candidatos:
  1. "La caja de música lleva veinte años rota… y anoche sonó sola."  <- elegido (imposible + objeto que destaca en el nicho)
  2. "Cada noche, a las nueve en punto, suena una canción en su piso… y vive sola."
  3. "Su caja de música no tiene cuerda desde 2006… y esta noche ha sonado."
Bucle: acaba con la caja abierta sonando; empieza con la misma caja sonando.
Cartel desde el fotograma 0 (sin fundido): "ROTA" / "¿Y SUENA?".
Cierre: barra del edificio SUBS/50 + "¡Comenta y tu nombre sale en un buzón!" en los últimos ~2 s (copiada de 0033).
"""
import math
from art import person
from core import ease, wt

SUBS = 27  # suscriptores del canal para la barra del edificio (actualizar en cada tanda)

TAG = "HISTORIA COMPLETA"

LINES = [
    "La caja de música lleva veinte años rota… y anoche sonó sola.",
    "Sara acaba de mudarse al piso seis del Edificio de los Misterios. La caja era de su madre.",
    "Sonó a las nueve en punto. Y a la noche siguiente, otra vez. A las nueve.",
    "Llamó a su padre, que la había ayudado con la mudanza. Él solo dijo: no sé de qué me hablas.",
    "Abrió la caja. Dentro había una pieza nueva, un reloj diminuto y una nota: me llevó un año. Papá.",
    "Su padre, que nunca sabe decir las cosas, la había arreglado con un relojero.",
    "Y la programó a las nueve: la hora en que su madre le cantaba esa canción para dormir. Para que no estuviera sola.",
    "¿Qué canción te cantaban a ti para dormir? Comenta. Sígueme: cada día una historia nueva.",
]

RED, GOLD, CYAN, PINK, GREEN = "#e63946", "#ffd166", "#4cc9f0", "#f72585", "#80ed99"
FONT = 'font-family="DejaVu Sans" font-weight="bold"'
HAND = 'font-family="DejaVu Serif" font-style="italic"'
SARA = dict(skin="light", hair="slick", haircol="#7f4f24", shirt="#2a9d8f", pants="#22223b", shoes="#111")
PADRE = dict(skin="light", hair="buzz", haircol="#6c757d", shirt="#bc4749", pants="#3d405b", shoes="#5e3023")


def sara(x, y, s=1.0, flip=False, **kw):
    return person(x, y, s, flip=flip, **{**SARA, **kw})


def padre(x, y, s=1.0, flip=False, **kw):
    return person(x, y, s, flip=flip, glasses=True, **{**PADRE, **kw})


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
def music_box(x, y, s, t, open_k=1.0, playing=True, inside=False):
    """Wooden music box; lid opens (open_k), ballerina spins and notes float while playing."""
    k = max(0.0, min(1.0, open_k))
    o = [f'<g transform="translate({x},{y}) scale({s})">']
    if playing:
        o.append(f'<circle cx="0" cy="-80" r="330" fill="{GOLD}" opacity="{0.12 + 0.08 * math.sin(t * 5):.2f}"/>')
    # lid (rotates up around the back edge)
    o.append(f'<g transform="translate(0,-60) scale(1,{1 - 1.9 * k:.2f})">'
             '<rect x="-250" y="-90" width="500" height="90" rx="14" fill="#8d5524" stroke="#3a2010" stroke-width="8"/>'
             f'<rect x="-200" y="-70" width="400" height="50" fill="{PINK if k > 0.5 else "#a0522d"}" opacity=".6"/></g>')
    o.append('<rect x="-250" y="-60" width="500" height="220" rx="14" fill="#a0522d" stroke="#3a2010" stroke-width="8"/>'
             '<rect x="-210" y="-30" width="420" height="40" fill="#5e3023"/>'
             f'<circle cx="0" cy="90" r="22" fill="{GOLD}" stroke="#3a2010" stroke-width="5"/>'
             '<rect x="250" y="40" width="50" height="20" fill="#adb5bd"/><path d="M300 20 h20 v60 h-20" fill="none" '
             'stroke="#adb5bd" stroke-width="10"/>')
    if k > 0.3:
        sx = math.cos(t * 4) if playing else 1.0
        o.append(f'<g transform="translate(0,-60) scale({sx:.2f},1)">'
                 '<line x1="0" y1="0" x2="0" y2="-60" stroke="#adb5bd" stroke-width="6"/>'
                 f'<circle cx="0" cy="-150" r="22" fill="#ffe0bd"/><path d="M0 -128 L-45 -60 L45 -60 Z" fill="{PINK}"/>'
                 '<line x1="0" y1="-120" x2="-50" y2="-160" stroke="#ffe0bd" stroke-width="8" stroke-linecap="round"/>'
                 '<line x1="0" y1="-120" x2="50" y2="-160" stroke="#ffe0bd" stroke-width="8" stroke-linecap="round"/></g>')
    if inside:
        o.append('<g transform="translate(-150,-20)"><circle cx="0" cy="0" r="30" fill="#e9ecef" stroke="#111" stroke-width="4"/>'
                 '<line x1="0" y1="0" x2="0" y2="-20" stroke="#111" stroke-width="4"/><line x1="0" y1="0" x2="14" y2="0" '
                 'stroke="#111" stroke-width="4"/></g>'
                 f'<g transform="translate(150,-20)"><circle cx="0" cy="0" r="26" fill="{GOLD}" stroke="#111" stroke-width="4"/>'
                 + "".join(f'<rect x="-6" y="-38" width="12" height="16" fill="{GOLD}" stroke="#111" stroke-width="3" '
                           f'transform="rotate({i * 45})"/>' for i in range(8)) + '</g>')
    if playing:
        for i in range(4):
            ph = (t * 0.7 + i * 0.25) % 1.0
            nx, ny = (-180 + i * 120) + 30 * math.sin(t * 3 + i), -200 - 350 * ph
            o.append(f'<text x="{nx:.0f}" y="{ny:.0f}" font-family="DejaVu Sans" font-size="90" fill="{GOLD}" '
                     f'opacity="{1 - ph:.2f}" stroke="#111" stroke-width="3" paint-order="stroke">{"♪♫"[i % 2]}</text>')
    o.append('</g>')
    return "".join(o)


def clock9(x, y, r):
    """Wall clock fixed at 9:00."""
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fefae0" stroke="#111" stroke-width="10"/>'
            f'<line x1="{x}" y1="{y}" x2="{x - r * 0.5:.0f}" y2="{y}" stroke="#111" stroke-width="14" stroke-linecap="round"/>'
            f'<line x1="{x}" y1="{y}" x2="{x}" y2="{y - r * 0.8:.0f}" stroke="#111" stroke-width="8" stroke-linecap="round"/>'
            f'<text x="{x}" y="{y + r + 70}" {FONT} font-size="60" fill="#fff" stroke="#111" stroke-width="6" '
            f'paint-order="stroke" text-anchor="middle">21:00</text>')


def boxes(x, y):
    """Stack of moving boxes."""
    o = []
    for dx, dy, w, h in ((0, 0, 260, 200), (240, 20, 220, 180), (90, -190, 220, 190)):
        o.append(f'<rect x="{x + dx}" y="{y + dy}" width="{w}" height="{h}" fill="#d4a373" stroke="#7f5539" stroke-width="6"/>'
                 f'<line x1="{x + dx + w / 2}" y1="{y + dy}" x2="{x + dx + w / 2}" y2="{y + dy + 60}" stroke="#7f5539" stroke-width="10"/>')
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


# ---------------------------------------------------------------- backgrounds
def bg_night():
    return ('<rect width="1080" height="1920" fill="#1b1b3a"/>'
            '<circle cx="540" cy="1150" r="650" fill="#ffd166" opacity=".07"/>')


def bg_flat():
    """Piso 6: lilac wall, night window, wooden floor."""
    o = ['<rect width="1080" height="1920" fill="#b8a9c9"/>',
         '<rect x="50" y="720" width="260" height="380" fill="#0b2545" stroke="#fff" stroke-width="18"/>',
         '<circle cx="250" cy="810" r="32" fill="#fefae0"/>',
         '<line x1="180" y1="720" x2="180" y2="1100" stroke="#fff" stroke-width="12"/>',
         '<rect x="0" y="1550" width="1080" height="370" fill="#7f5539"/>']
    return "".join(o)


def bg_memory():
    """Sepia memory: mother singing at a child's bed at nine."""
    return ('<rect width="1080" height="1920" fill="#e9d8a6"/>'
            '<rect x="0" y="1550" width="1080" height="370" fill="#bb9457"/>'
            '<rect x="20" y="20" width="1040" height="1880" fill="none" stroke="#7f5539" stroke-width="14" opacity=".4"/>')


def bg_workshop():
    return ('<rect width="1080" height="1920" fill="#ddb892"/>'
            + "".join(f'<circle cx="{180 + i * 240}" cy="520" r="80" fill="#fefae0" stroke="#3a2010" stroke-width="8"/>'
                      for i in range(4))
            + '<rect x="0" y="1450" width="1080" height="470" fill="#6f4518"/>')


# ---------------------------------------------------------------- scenes
def s0(t, a, W, D):  # hook: the broken box playing + big sign from frame 0
    return (music_box(540, 1250, 1.3, t) + banner("ROTA", 560, 210, "#fff") + banner("¿Y SUENA?", 730, 120, GOLD))


def s1(t, a, W, D):  # Sara moving in, piso 6; it was her mother's
    tm = wt(W, "madre", D * 0.8)
    o = [boxes(560, 1360), sara(300, 1700, 0.45, face="smile"),
         music_box(700, 1270, 0.42, t, open_k=0.0, playing=False)]
    if t >= tm:
        o.append(text_pop("ERA DE SU MADRE", 540, 520, ease((t - tm) / 0.3), size=88, fill=GOLD))
    return "".join(o)


def s2(t, a, W, D):  # 21:00, two nights in a row
    ts = wt(W, "siguiente", D * 0.55)
    o = [clock9(800, 900, 160), music_box(400, 1330, 0.7, t), sara(860, 1760, 0.34, flip=True, face="shock")]
    o.append(text_pop("1.ª NOCHE" if t < ts else "2.ª NOCHE", 540, 480, 1.0, size=100, fill="#fff"))
    return "".join(o)


def s3(t, a, W, D):  # calls dad: "no sé de qué me hablas"
    tn = wt(W, "hablas", D * 0.7) - 0.8
    o = [phone_call(540, 1000, 1.1), sara(250, 1720, 0.38, face="sad" if t >= tn else "smile")]
    if t >= tn:
        o.append(bubble(620, 520, "«No sé de qué me hablas»", ease((t - tn) / 0.3), size=50))
    return "".join(o)


def s4(t, a, W, D):  # opens the box: new part, tiny timer, note
    tn = wt(W, "nota", D * 0.65)
    o = [music_box(540, 1100, 1.2, t, open_k=1.0, playing=False, inside=True),
         sara(860, 1760, 0.34, flip=True, face="shock"),
         text_pop("PIEZA NUEVA + RELOJ", 540, 420, ease(t / 0.3), size=74, fill=GOLD)]
    if t >= tn:
        o.append(note(420, 1520, 1.0, ease((t - tn) / 0.4)))
    return "".join(o)


def s5(t, a, W, D):  # twist: dad repaired it with a watchmaker
    tr = wt(W, "relojero", D * 0.6)
    o = [padre(330, 1500, 0.5, face="smile"), music_box(720, 1330, 0.55, t, open_k=1.0, playing=False, inside=True)]
    if t >= tr:
        o.append(person(860, 1520, 0.36, skin="tan", hair="buzz", haircol="#e9ecef", shirt="#6c757d", flip=True,
                        glasses=True, face="joy"))
        o.append(text_pop("UN AÑO ARREGLÁNDOLA", 540, 1000, ease((t - tr) / 0.3), size=72, fill=PINK))
    return "".join(o)


def s6(t, a, W, D):  # 9 pm = mother's lullaby; so she wouldn't be alone
    ts = wt(W, "sola", D * 0.85)
    if t < ts:
        return (person(380, 1700, 0.5, skin="light", hair="curly", haircol="#7f4f24", shirt="#9d4edd", face="joy")
                + person(760, 1760, 0.3, skin="light", hair="slick", haircol="#7f4f24", shirt="#2a9d8f", flip=True,
                         face="joy")
                + clock9(540, 760, 130) + text_pop("SU CANCIÓN DE CUNA", 540, 420, ease(t / 0.3), size=78, fill=GOLD))
    k = ease((t - ts) / 0.3)
    return (music_box(540, 1250, 1.0, t) + sara(860, 1760, 0.34, flip=True, face="joy")
            + text_pop("PARA QUE NO", 540, 440, k, size=100, fill=PINK)
            + text_pop("ESTUVIERA SOLA", 540, 560, k, size=100, fill=PINK))


def s7(t, a, W, D):  # loop: the box playing + question + follow, then building bar (~2 s)
    o = [music_box(540, 1300, 0.95, t),
         text_pop("¿QUÉ CANCIÓN", 540, 420, ease(t / 0.3), size=80, fill=GOLD),
         text_pop("TE CANTABAN A TI?", 540, 515, ease(t / 0.3), size=74, fill=GOLD),
         text_pop("COMENTA", 540, 640, ease((t - 0.4) / 0.3), size=90, fill="#fff"),
         text_pop("CADA DÍA UNA HISTORIA", 540, 1850, ease((t - 0.8) / 0.3), size=64, fill=PINK)]
    o.append(edificio_bar(t, D))
    return "".join(o)


SCENES = [
    dict(bg=bg_night(), fn=s0),
    dict(bg=bg_flat(), fn=s1, h="Piso 6", sub="El Edificio de los Misterios"),
    dict(bg=bg_flat(), fn=s2),
    dict(bg=bg_flat(), fn=s3),
    dict(bg=bg_night(), fn=s4),
    dict(bg=bg_workshop(), fn=s5, h="Un año antes"),
    dict(bg=bg_memory(), fn=s6),
    dict(bg=bg_night(), fn=s7),
]

META = dict(
    title="Una caja de música rota… empezó a sonar sola",
    thumb="¿ROTA Y SUENA?",
    description="La caja de música de su madre lleva veinte años rota. Pero la primera noche de Sara en su piso nuevo, "
                "a las nueve en punto, empieza a sonar sola… Historia completa con giro final, en un solo vídeo. Pasa "
                "en el piso 6 de El Edificio de los Misterios. Ficción original. "
                "#shorts #misterio #historias #giroinesperado",
    tags=["historia completa", "misterio", "historias", "historia con giro final", "giro inesperado",
          "caja de música", "suena sola", "padre e hija", "canción de cuna", "historia emotiva", "historia bonita",
          "el edificio de los misterios", "historias cortas", "ficción", "shorts"],
    pinned="¿Qué canción te cantaban a ti para dormir? Te leo. "
           "Mañana, el ascensor que para solo, si lo votáis. Comenta y tienes buzón",
    related="Una llave en su buzón… de un piso que no existe",
    made_for_kids=False,
)

facts = [
    ("Ficción original: personajes inventados (Sara, su padre, su madre y el relojero); sin personas ni casos reales",
     "—", "no requiere verificación de datos"),
]
