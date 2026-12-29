"""HISTORIA COMPLETA — "El ascensor para cada noche en su piso… sin nadie". Ficción original de un solo Short, con giro
final y sin continuación (CRECIMIENTO.md §12-13). Es la opción B que quedó pendiente en la votación del Ep. 1 del
Edificio (idea H12 de ideas.md; título acortado a ≤50 caracteres). Pasa en "el piso 8" del Edificio de los Misterios.

Lucía (piso 8) ve que cada noche, a las 22:00, el ascensor para en su planta, abre las puertas y no hay nadie. Los
vecinos dicen que lleva haciéndolo cuarenta años. El técnico encuentra la parada programada en 1986, firmada «Ramón».
Giro: Ramón era su abuelo, que instaló ese ascensor; su abuela, enfermera, vivía en ese mismo piso y salía cada noche a
las diez a su turno: él lo programó para que ella nunca tuviera que esperar. Lucía, hoy enfermera de noche, no deja que
lo quiten: ahora el ascensor la espera a ella. Emotivo, sin terror, sin Navidad.

Ganchos candidatos:
  1. "El ascensor para cada noche en su piso… y nadie lo llama."  <- elegido (título votado, imposible y cotidiano)
  2. "A las diez en punto se abre el ascensor en su planta… y no hay nadie."
  3. "Lleva cuarenta años parando en el piso ocho… sin que nadie lo pulse."
Bucle: acaba con las puertas abiertas a las 22:00; empieza con las mismas puertas abriéndose.
Cartel desde el fotograma 0 (sin fundido): "22:00" / "¿Y NO HAY NADIE?".
Cierre: barra del edificio SUBS/50 + "¡Comenta y tu nombre sale en un buzón!" en los últimos ~2 s (copiada de 0036).
"""
import math
from art import person
from core import ease, wt

SUBS = 27  # suscriptores del canal para la barra del edificio (actualizar en cada tanda)

TAG = "HISTORIA COMPLETA"

LINES = [
    "El ascensor para cada noche en su piso… y nadie lo llama.",
    "Lucía vive en el piso ocho del Edificio de los Misterios. A las diez en punto se abren las puertas. Y no hay nadie.",
    "Los vecinos dicen que lleva haciéndolo cuarenta años.",
    "El técnico lo revisó: alguien lo programó así en mil novecientos ochenta y seis. Y firmó: Ramón.",
    "Ramón era su abuelo. Instaló ese ascensor. Su abuela era enfermera y salía de ese piso cada noche a las diez.",
    "Él lo programó para que ella nunca tuviera que esperar.",
    "El técnico preguntó si lo quitaba. Lucía, que hoy es enfermera de noche, dijo que no. Ahora el ascensor la espera a ella.",
    "¿Qué detalle de tus abuelos sigue funcionando hoy? Comenta. Sígueme: cada día una historia nueva.",
]

RED, GOLD, CYAN, PINK, GREEN = "#e63946", "#ffd166", "#4cc9f0", "#f72585", "#80ed99"
AMBER = "#ffb703"
FONT = 'font-family="DejaVu Sans" font-weight="bold"'
HAND = 'font-family="DejaVu Serif" font-style="italic"'
LUCIA = dict(skin="light", hair="curly", haircol="#3d2b1f", shirt="#4cc9f0", pants="#22223b", shoes="#fff")
RAMON = dict(skin="light", hair="buzz", haircol="#3d2b1f", shirt="#1d3557", pants="#1d3557", shoes="#111")
ABUELA = dict(skin="light", hair="curly", haircol="#7f4f24", shirt="#ffffff", pants="#ffffff", shoes="#fff")


def lucia(x, y, s=1.0, flip=False, **kw):
    return person(x, y, s, flip=flip, **{**LUCIA, **kw})


def ramon(x, y, s=1.0, flip=False, **kw):
    return person(x, y, s, flip=flip, **{**RAMON, **kw})


def abuela(x, y, s=1.0, flip=False, **kw):
    return person(x, y, s, flip=flip, **{**ABUELA, **kw})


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
def indicator(x, y, txt, s=1.0, col=AMBER):
    return (f'<g transform="translate({x},{y}) scale({s})">'
            '<rect x="-160" y="-80" width="320" height="160" rx="20" fill="#0b0b0f" stroke="#495057" stroke-width="8"/>'
            f'<text x="0" y="40" font-family="DejaVu Sans Mono" font-weight="bold" font-size="110" fill="{col}" '
            f'text-anchor="middle">{txt}</text></g>')


def lift(open_k, inner="", warm=True, label="8", ind=True):
    """Lift doors (240..840 x 620..1600) sliding open over an empty, lit cabin (+ optional inner svg)."""
    k = ease(max(0.0, min(1.0, open_k)))
    w = 300 * (1 - k)
    o = ['<rect x="200" y="580" width="680" height="1060" fill="#6c757d" stroke="#343a40" stroke-width="10"/>',
         f'<rect x="240" y="620" width="600" height="980" fill="{"#fff3b0" if warm else "#e9ecef"}"/>',
         '<rect x="240" y="620" width="600" height="40" fill="#fff" opacity=".9"/>',
         '<rect x="260" y="1480" width="560" height="120" fill="#bc8a5f"/>', inner,
         f'<rect x="240" y="620" width="{w:.0f}" height="980" fill="#adb5bd" stroke="#6c757d" stroke-width="4"/>',
         f'<rect x="{840 - w:.0f}" y="620" width="{w:.0f}" height="980" fill="#adb5bd" stroke="#6c757d" stroke-width="4"/>',
         indicator(540, 470, label, 0.8) if ind else ""]
    return "".join(o)


def wall_clock(x, y, r, txt="22:00"):
    """Wall clock at 10:00."""
    a = math.radians(-60)
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fefae0" stroke="#111" stroke-width="10"/>'
            f'<line x1="{x}" y1="{y}" x2="{x + r * 0.5 * math.sin(a):.0f}" y2="{y - r * 0.5 * math.cos(a):.0f}" '
            'stroke="#111" stroke-width="14" stroke-linecap="round"/>'
            f'<line x1="{x}" y1="{y}" x2="{x}" y2="{y - r * 0.8:.0f}" stroke="#111" stroke-width="8" stroke-linecap="round"/>'
            f'<text x="{x}" y="{y + r + 70}" {FONT} font-size="60" fill="#fff" stroke="#111" stroke-width="6" '
            f'paint-order="stroke" text-anchor="middle">{txt}</text>')


def board(x, y, s, k=1.0):
    """Lift control board with a programmed stop: '22:00 → P8 · 1986 · Ramón'."""
    k = max(0.0, min(1.0, k))
    return (f'<g transform="translate({x},{y}) scale({s})">'
            '<rect x="-340" y="-260" width="680" height="520" rx="18" fill="#343a40" stroke="#adb5bd" stroke-width="8"/>'
            '<rect x="-300" y="-220" width="600" height="300" rx="10" fill="#0b3d20"/>'
            f'<text x="-270" y="-140" font-family="DejaVu Sans Mono" font-size="52" fill="{GREEN}">PARADA FIJA</text>'
            f'<text x="-270" y="-60" font-family="DejaVu Sans Mono" font-size="52" fill="{GREEN}">22:00 → P8</text>'
            f'<text x="-270" y="20" font-family="DejaVu Sans Mono" font-size="52" fill="{GREEN}" opacity="{k:.2f}">'
            'AÑO 1986</text>'
            + "".join(f'<circle cx="{-240 + i * 120}" cy="170" r="30" fill="{(RED, GOLD, GREEN, CYAN, "#fff")[i]}"/>'
                      for i in range(5))
            + '</g>')


def nurse_cap(x, y, s):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M-70 0 L-50 -60 H50 L70 0 Z" fill="#fff" '
            'stroke="#111" stroke-width="5"/><path d="M-10 -45 h20 v12 h12 v20 h-12 v12 h-20 v-12 h-12 v-20 h12 Z" '
            f'fill="{RED}"/></g>')


# ---------------------------------------------------------------- backgrounds
def bg_landing():
    """Rellano del piso 8 at night: tiled floor, dim wall."""
    return ('<rect width="1080" height="1920" fill="#3d405b"/>'
            '<rect x="0" y="1640" width="1080" height="280" fill="#6d6875"/>'
            + "".join(f'<line x1="{i * 120}" y1="1640" x2="{i * 120 - 60}" y2="1920" stroke="#5a5566" stroke-width="4"/>'
                      for i in range(11)))


def bg_machine():
    return ('<rect width="1080" height="1920" fill="#495057"/>'
            '<rect x="0" y="1500" width="1080" height="420" fill="#343a40"/>')


def bg_memory():
    return ('<rect width="1080" height="1920" fill="#e9d8a6"/>'
            '<rect x="0" y="1640" width="1080" height="280" fill="#bb9457"/>'
            '<rect x="20" y="20" width="1040" height="1880" fill="none" stroke="#7f5539" stroke-width="14" opacity=".4"/>')


# ---------------------------------------------------------------- scenes
def s0(t, a, W, D):  # hook: doors open on an empty cabin + big sign from frame 0
    return (lift(0.6 + 0.4 * min(1.0, t / 1.2), ind=False) + banner("22:00", 1000, 230, "#fff")
            + banner("¿Y NO HAY", 1250, 130, GOLD) + banner("NADIE?", 1400, 130, GOLD))


def s1(t, a, W, D):  # Lucía on the 8th floor landing; 22:00, doors open, nobody
    tp = wt(W, "puertas", D * 0.6)
    k = ease((t - tp) / 0.8) if t >= tp else 0.0
    o = [lift(k), lucia(960, 1800, 0.34, flip=True, face="shock" if k > 0.5 else "smile"),
         wall_clock(105, 1150, 70)]
    if k > 0.6:
        o.append(text_pop("NADIE", 540, 1150, ease((t - tp - 0.5) / 0.3), size=150, fill=PINK))
    return "".join(o)


def s2(t, a, W, D):  # neighbours: 40 years
    o = [lift(1.0), person(330, 1800, 0.34, skin="tan", hair="buzz", haircol="#e9ecef", shirt="#6c757d", face="smile",
                           glasses=True),
         person(750, 1800, 0.34, skin="light", hair="curly", haircol="#adb5bd", shirt="#e76f51", flip=True, face="smile"),
         text_pop("40 AÑOS", 540, 1100, ease(t / 0.3), size=170, fill=GOLD)]
    return "".join(o)


def s3(t, a, W, D):  # technician: programmed in 1986, signed Ramón
    tr = wt(W, "Ramón", D * 0.8)
    o = [board(540, 950, 1.2, ease((t - 0.5) / 0.4)),
         person(300, 1820, 0.36, skin="tan", hair="short", haircol="#111", shirt="#f4a261", face="shock", cap="#264653"),
         lucia(800, 1820, 0.34, flip=True, face="shock")]
    if t >= tr:
        o.append(note(540, 1400, 0.9, ease((t - tr) / 0.3), lines=("Firmado:", "Ramón")))
    return "".join(o)


def s4(t, a, W, D):  # Ramón = her grandfather, installed it; grandma nurse, left at 22:00
    te = wt(W, "enfermera", D * 0.5)
    o = [ramon(300, 1780, 0.45, face="joy"),
         text_pop("SU ABUELO", 540, 620, ease(t / 0.3), size=120, fill=GOLD)]
    if t >= te:
        k = ease((t - te) / 0.3)
        o.append(f'<g opacity="{k:.2f}">' + abuela(760, 1780, 0.45, flip=True, face="joy")
                 + nurse_cap(760, 1780 - 0.45 * 225, 0.45 * 1.3) + '</g>')
        o.append(wall_clock(540, 980, 110))
    return "".join(o)


def s5(t, a, W, D):  # so she'd never have to wait: grandma steps into the waiting lift
    k = min(1.0, t / max(0.1, D * 0.7))
    o = [lift(1.0, inner=abuela(540 - 60 * (1 - k), 1580, 0.38, face="joy")
              + nurse_cap(540 - 60 * (1 - k), 1580 - 0.38 * 225, 0.38 * 1.3), ind=False),
         ramon(130, 1800, 0.3, face="joy"),
         text_pop("PARA QUE NUNCA", 540, 430, ease(t / 0.3), size=88, fill=PINK),
         text_pop("ESPERARA", 540, 540, ease(t / 0.3), size=88, fill=PINK)]
    return "".join(o)


def s6(t, a, W, D):  # Lucía, night nurse today, says no: now it waits for her
    tn = wt(W, "ahora", D * 0.7)
    if t < tn:
        return (lucia(330, 1780, 0.6, face="smile") + nurse_cap(330, 1780 - 0.6 * 225, 0.6 * 1.3)
                + person(780, 1800, 0.55, skin="tan", hair="short", haircol="#111", shirt="#f4a261", flip=True,
                         face="smile", cap="#264653")
                + text_pop("¿LO QUITO?", 700, 800, ease(t / 0.3), size=90, fill="#fff")
                + text_pop("NO", 330, 1150, ease((t - 1.6) / 0.3), size=170, fill=GREEN))
    k = ease((t - tn) / 0.3)
    return (lift(1.0, inner=lucia(540, 1580, 0.38, face="joy") + nurse_cap(540, 1580 - 0.38 * 225, 0.38 * 1.3),
                 ind=False)
            + text_pop("AHORA LA ESPERA", 540, 340, k, size=88, fill=PINK)
            + text_pop("A ELLA", 540, 450, k, size=88, fill=PINK))


def s7(t, a, W, D):  # loop: doors open at 22:00 + question + follow, then building bar (~2 s)
    o = [lift(1.0, ind=False),
         text_pop("¿QUÉ DETALLE DE", 540, 340, ease(t / 0.3), size=76, fill=GOLD),
         text_pop("TUS ABUELOS SIGUE?", 540, 440, ease(t / 0.3), size=76, fill=GOLD),
         text_pop("COMENTA", 540, 1150, ease((t - 0.4) / 0.3), size=110, fill="#fff"),
         text_pop("CADA DÍA UNA HISTORIA", 540, 1800, ease((t - 0.8) / 0.3), size=64, fill=PINK)]
    o.append(edificio_bar(t, D))
    return "".join(o)


SCENES = [
    dict(bg=bg_landing(), fn=s0),
    dict(bg=bg_landing(), fn=s1, h="Piso 8", sub="El Edificio de los Misterios"),
    dict(bg=bg_landing(), fn=s2),
    dict(bg=bg_machine(), fn=s3),
    dict(bg=bg_memory(), fn=s4, h="1986"),
    dict(bg=bg_memory(), fn=s5),
    dict(bg=bg_landing(), fn=s6, h="Hoy"),
    dict(bg=bg_landing(), fn=s7),
]

META = dict(
    title="El ascensor para cada noche en su piso… sin nadie",
    thumb="¿22:00 Y NO HAY NADIE?",
    description="Cada noche, a las diez en punto, el ascensor para en el piso de Lucía, abre las puertas… y no hay "
                "nadie. Los vecinos dicen que lleva cuarenta años haciéndolo. Historia completa con giro final, en un "
                "solo vídeo. Pasa en el piso 8 de El Edificio de los Misterios. Ficción original. "
                "#shorts #misterio #historias #giroinesperado",
    tags=["historia completa", "misterio", "historias", "historia con giro final", "giro inesperado",
          "ascensor", "el ascensor para solo", "abuelos", "historia de amor", "enfermera", "historia emotiva",
          "historia bonita", "el edificio de los misterios", "historias cortas", "ficción", "shorts"],
    pinned="¿Qué detalle de tus abuelos sigue funcionando hoy? Te leo. "
           "Mañana, el piso 9. Comenta y tienes buzón en el edificio",
    related="Le llegó una carta… que escribió él con 8 años",
    made_for_kids=False,
)

facts = [
    ("Ficción original: personajes inventados (Lucía, su abuelo Ramón, su abuela, el técnico y los vecinos); "
     "sin personas ni casos reales", "—", "no requiere verificación de datos"),
]
