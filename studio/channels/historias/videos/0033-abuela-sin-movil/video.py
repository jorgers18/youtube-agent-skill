"""HISTORIA COMPLETA — "Su abuela no tiene móvil… y le escribió un mensaje". Ficción original de un solo Short, con giro
final y sin continuación (CRECIMIENTO.md §12, idea H3 de ideas.md). Pasa en "el piso 4" del Edificio de los Misterios
(serie de comunidad, channels/historias/EDIFICIO.md).

Lucas (piso 4) recibe de un número desconocido: «FELIZ CUMPLEAÑOS CARIÑO. TU ABUELA», todo en mayúsculas. Su abuela
Carmen vive en el pueblo y nunca ha tenido móvil. Llama al fijo: nadie contesta en toda la mañana. Por la tarde suena el
timbre del piso 4. Giro: es la abuela, con un móvil nuevo; lleva un mes aprendiendo a escondidas con el nieto del
vecino, y el primer mensaje de su vida era para él. Humano, sin nada sobrenatural, sin terror y sin Navidad.

Ganchos candidatos:
  1. "Su abuela no ha tenido móvil nunca… y esta mañana le ha escrito un mensaje."  <- elegido (imposible + cercano)
  2. "Le llegó un mensaje firmado por su abuela… desde un número que no existe en su agenda."
  3. "Un número desconocido le felicitó el cumpleaños… y firmaba su abuela."
Bucle: acaba con el móvil de la abuela y el mensaje; empieza con el mismo mensaje en pantalla.
Cartel desde el fotograma 0 (sin fundido): "SIN MÓVIL" / "¿Y ESTE MENSAJE?".
Cierre: barra del edificio SUBS/50 + "¡Comenta y tu nombre sale en un buzón!" en los últimos ~2 s (copiada de 0032).
"""
import math
from art import person
from core import ease, wt

SUBS = 27  # suscriptores del canal para la barra del edificio (actualizar en cada tanda)

TAG = "HISTORIA COMPLETA"

LINES = [
    "Su abuela no ha tenido móvil nunca… y esta mañana le ha escrito un mensaje.",
    "Lucas vive en el piso cuatro del Edificio de los Misterios. Su abuela Carmen vive en el pueblo, sin móvil.",
    "Número desconocido: feliz cumpleaños, cariño. Tu abuela. Todo en mayúsculas.",
    "Llamó al fijo del pueblo. Nadie contestó en toda la mañana.",
    "Por la tarde sonó el timbre del piso cuatro.",
    "Era su abuela, con un móvil nuevo. Llevaba un mes aprendiendo a escondidas con el nieto del vecino.",
    "Y el primer mensaje de su vida… era para él.",
    "¿Quién te mandó a ti tu primer mensaje? Comenta. Sígueme: cada día una historia nueva.",
]

RED, GOLD, CYAN, PINK, GREEN = "#e63946", "#ffd166", "#4cc9f0", "#f72585", "#80ed99"
FONT = 'font-family="DejaVu Sans" font-weight="bold"'
HAND = 'font-family="DejaVu Serif" font-style="italic"'
LUCAS = dict(skin="light", hair="short", haircol="#5e3023", shirt="#2a9d8f", pants="#264653", shoes="#111")
ABUELA = dict(skin="light", hair="curly", haircol="#e9ecef", shirt="#9d4edd", pants="#3d405b", shoes="#5e3023")


def lucas(x, y, s=1.0, flip=False, **kw):
    return person(x, y, s, flip=flip, **{**LUCAS, **kw})


def abuela(x, y, s=1.0, flip=False, **kw):
    return person(x, y, s, flip=flip, glasses=True, **{**ABUELA, **kw})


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
def phone(x, y, s=1.0, k=1.0, sender="Desconocido", msg=("FELIZ CUMPLEAÑOS", "CARIÑO.", "TU ABUELA"), glow=0.0, case=None):
    """Smartphone with one chat bubble (k = bubble pop)."""
    k = max(0.0, min(1.0, k))
    o = [f'<g transform="translate({x},{y}) scale({s})">']
    if glow:
        o.append(f'<rect x="-330" y="-560" width="660" height="1120" rx="90" fill="{GOLD}" opacity="{0.25 * glow:.2f}"/>')
    o.append(f'<rect x="-290" y="-520" width="580" height="1040" rx="70" fill="{case or "#111"}" stroke="#adb5bd" stroke-width="8"/>'
             '<rect x="-255" y="-450" width="510" height="900" rx="20" fill="#ece5dd"/>'
             '<rect x="-255" y="-450" width="510" height="120" fill="#075e54"/>'
             '<circle cx="-195" cy="-390" r="38" fill="#adb5bd"/>'
             f'<text x="-140" y="-375" {FONT} font-size="40" fill="#fff">{sender}</text>')
    if k:
        o.append(f'<g transform="translate(-240,-280) scale({0.6 + 0.4 * k:.2f})" opacity="{k:.2f}">'
                 '<rect x="0" y="0" width="480" height="270" rx="24" fill="#fff" stroke="#111" stroke-width="4"/>')
        for i, ln in enumerate(msg):
            o.append(f'<text x="24" y="{70 + i * 75}" {FONT} font-size="38" fill="#111">{ln}</text>')
        o.append('</g>')
    o.append('</g>')
    return "".join(o)


def landline(x, y, s, t, ring=False):
    """Old village landline; ringing lines when ring."""
    sh = 8 * math.sin(t * 40) if ring else 0
    o = (f'<g transform="translate({x + sh:.1f},{y}) scale({s})">'
         '<rect x="-170" y="-40" width="340" height="180" rx="30" fill="#bc4749" stroke="#111" stroke-width="7"/>'
         '<path d="M-190 -40 Q0 -170 190 -40 L150 -10 Q0 -110 -150 -10 Z" fill="#9b2226" stroke="#111" stroke-width="7"/>'
         '<circle cx="0" cy="55" r="60" fill="#fefae0" stroke="#111" stroke-width="5"/>'
         + "".join(f'<circle cx="{40 * math.cos(i * 0.6):.0f}" cy="{55 + 40 * math.sin(i * 0.6):.0f}" r="8" fill="#111"/>'
                   for i in range(10)) + '</g>')
    if ring:
        o += ''.join(f'<path d="M{x - 260 - i * 40} {y - 60} q-30 60 0 120 M{x + 260 + i * 40} {y - 60} q30 60 0 120" '
                     f'stroke="#fff" stroke-width="10" fill="none" opacity="{0.8 - 0.3 * i:.2f}"/>' for i in range(2))
    return o


def clock(x, y, r, hours):
    """Wall clock; `hours` moves the hour hand."""
    ang = hours * 30 - 90
    hx, hy = x + r * 0.5 * math.cos(math.radians(ang)), y + r * 0.5 * math.sin(math.radians(ang))
    ma = hours * 360 - 90
    mx, my = x + r * 0.8 * math.cos(math.radians(ma)), y + r * 0.8 * math.sin(math.radians(ma))
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fefae0" stroke="#111" stroke-width="10"/>'
            f'<line x1="{x}" y1="{y}" x2="{hx:.0f}" y2="{hy:.0f}" stroke="#111" stroke-width="14" stroke-linecap="round"/>'
            f'<line x1="{x}" y1="{y}" x2="{mx:.0f}" y2="{my:.0f}" stroke="#111" stroke-width="8" stroke-linecap="round"/>')


def door(x, y, s=1.0, open_k=0.0, num="4"):
    """Flat door 4 (open_k: swings open showing light)."""
    w = 380 * (1 - 0.8 * max(0.0, min(1.0, open_k)))
    return (f'<g transform="translate({x},{y}) scale({s})">'
            '<rect x="-210" y="-430" width="420" height="860" fill="#ffe8a3" stroke="#3a2010" stroke-width="12"/>'
            f'<rect x="-190" y="-410" width="{w:.0f}" height="820" fill="#7f5539" stroke="#3a2010" stroke-width="8"/>'
            f'<circle cx="{-190 + w - 40:.0f}" cy="20" r="18" fill="{GOLD}"/>'
            f'<rect x="-60" y="-520" width="120" height="70" rx="10" fill="{GOLD}" stroke="#111" stroke-width="5"/>'
            f'<text x="0" y="-468" {FONT} font-size="52" fill="#111" text-anchor="middle">{num}.º</text></g>')


def bell(x, y, t, k):
    k = max(0.0, min(1.0, k))
    sw = 18 * math.sin(t * 30) * k
    return (f'<g transform="translate({x},{y}) rotate({sw:.1f}) scale({0.7 + 0.3 * k:.2f})" opacity="{k:.2f}">'
            f'<path d="M-90 60 Q-90 -110 0 -110 Q90 -110 90 60 L120 90 L-120 90 Z" fill="{GOLD}" stroke="#111" stroke-width="7"/>'
            '<circle cx="0" cy="110" r="22" fill="#111"/></g>')


def calendar(x, y, t):
    """Calendar with 30 days crossed one by one."""
    o = [f'<g transform="translate({x},{y})"><rect x="-330" y="-300" width="660" height="560" rx="20" fill="#fefae0" '
         'stroke="#111" stroke-width="7"/><rect x="-330" y="-300" width="660" height="90" rx="20" fill="#e63946"/>'
         f'<text x="0" y="-235" {FONT} font-size="48" fill="#fff" text-anchor="middle">UN MES</text>']
    n = int(min(30, t * 18))
    for i in range(30):
        cx, cy = -270 + (i % 6) * 108, -160 + (i // 6) * 88
        o.append(f'<rect x="{cx - 40}" y="{cy - 34}" width="80" height="68" fill="none" stroke="#adb5bd" stroke-width="3"/>')
        if i < n:
            o.append(f'<path d="M{cx - 28} {cy - 24} L{cx + 28} {cy + 24} M{cx + 28} {cy - 24} L{cx - 28} {cy + 24}" '
                     f'stroke="{RED}" stroke-width="8" stroke-linecap="round"/>')
    o.append('</g>')
    return "".join(o)


def cake(x, y, s):
    return (f'<g transform="translate({x},{y}) scale({s})">'
            '<rect x="-160" y="-40" width="320" height="140" rx="16" fill="#f4a261" stroke="#111" stroke-width="6"/>'
            '<path d="M-160 -10 Q-120 30 -80 -10 Q-40 30 0 -10 Q40 30 80 -10 Q120 30 160 -10 L160 -40 L-160 -40 Z" fill="#fff"/>'
            '<rect x="-12" y="-130" width="24" height="90" fill="#4cc9f0"/>'
            f'<ellipse cx="0" cy="-150" rx="16" ry="26" fill="{GOLD}"/></g>')


# ---------------------------------------------------------------- backgrounds
def bg_blue():
    return ('<rect width="1080" height="1920" fill="#0b2545"/>'
            '<circle cx="540" cy="1150" r="650" fill="#4cc9f0" opacity=".08"/>')


def bg_flat():
    """Piso 4: green wallpaper with stripes, wooden floor."""
    o = ['<rect width="1080" height="1920" fill="#a7c957"/>']
    for i in range(10):
        o.append(f'<rect x="{i * 120}" y="0" width="40" height="1550" fill="#6a994e" opacity=".35"/>')
    o.append('<rect x="0" y="1550" width="1080" height="370" fill="#7f5539"/>')
    for i in range(6):
        o.append(f'<line x1="0" y1="{1600 + i * 55}" x2="1080" y2="{1600 + i * 55}" stroke="#5e3023" stroke-width="4"/>')
    return "".join(o)


def bg_landing():
    """Warm landing of the building outside door 4."""
    return ('<rect width="1080" height="1920" fill="#ddb892"/>'
            '<rect x="0" y="1550" width="1080" height="370" fill="#9c6644"/>'
            '<rect x="0" y="1540" width="1080" height="20" fill="#7f5539"/>')


def bg_village():
    """Sepia memory: village kitchen, the neighbour's grandson teaching her."""
    return ('<rect width="1080" height="1920" fill="#e9d8a6"/>'
            '<rect x="0" y="1550" width="1080" height="370" fill="#bb9457"/>'
            '<rect x="20" y="20" width="1040" height="1880" fill="none" stroke="#7f5539" stroke-width="14" opacity=".4"/>')


# ---------------------------------------------------------------- scenes
def s0(t, a, W, D):  # hook: the message on screen + big sign from frame 0
    return (phone(540, 1260, 0.85, 1.0, glow=0.5 + 0.5 * math.sin(t * 5))
            + banner("SIN MÓVIL", 400, 140, "#fff") + banner("¿Y ESTE MENSAJE?", 560, 96, GOLD))


def s1(t, a, W, D):  # Lucas in piso 4; grandma in the village, no phone
    tc = wt(W, "Carmen", D * 0.6)
    ts = wt(W, "sin", D * 0.9)
    o = [lucas(300, 1680, 0.5, face="smile", mouth=None)]
    if t >= tc:
        k = ease((t - tc) / 0.3)
        o.append(f'<g opacity="{k:.2f}"><circle cx="760" cy="1000" r="260" fill="#fefae0" stroke="#111" stroke-width="8"/></g>')
        o.append(abuela(760, 1180, 0.32 * k + 0.01, face="joy"))
    if t >= ts:
        o.append(text_pop("SIN MÓVIL", 760, 700, ease((t - ts) / 0.3), size=90, fill=RED))
    return "".join(o)


def s2(t, a, W, D):  # message from unknown number, all caps
    tm = wt(W, "mayúsculas", D * 0.85)
    o = [phone(540, 1150, 0.95, ease(t / 0.5)), lucas(870, 1760, 0.34, flip=True, face="shock")]
    if t >= tm:
        o.append(text_pop("TODO EN MAYÚSCULAS", 540, 420, ease((t - tm) / 0.3), size=74, fill=GOLD))
    return "".join(o)


def s3(t, a, W, D):  # calls the landline; no answer all morning (clock spins)
    tn = wt(W, "Nadie", D * 0.5)
    o = [landline(540, 900, 1.3, t, ring=t < tn), clock(860, 1300, 110, 9 + 5 * ease(t / D)),
         lucas(260, 1700, 0.45, face="sad" if t >= tn else "smile")]
    if t >= tn:
        o.append(text_pop("NADIE CONTESTA", 540, 620, ease((t - tn) / 0.3), size=86, fill="#fff"))
    return "".join(o)


def s4(t, a, W, D):  # doorbell rings at piso 4
    tt = wt(W, "timbre", D * 0.6)
    k = ease((t - tt) / 0.3) if t >= tt else 0.0
    o = [door(540, 1120, 0.95), lucas(880, 1700, 0.4, flip=True, face="shock" if k else "smile")]
    if k:
        o.append(bell(220, 650, t, k))
        o.append(text_pop("DING DONG", 640, 600, k, size=110, fill=GOLD))
    return "".join(o)


def s5(t, a, W, D):  # twist: grandma with new phone; a month learning in secret
    tm = wt(W, "mes", D * 0.55)
    if t < tm:
        return (door(540, 1120, 0.95, open_k=ease(t / 0.5)) + abuela(540, 1700, 0.5, face="joy")
                + phone(820, 1300, 0.22, 0.0, case=PINK)
                + text_pop("¡LA ABUELA!", 540, 420, ease(t / 0.3), size=110, fill=PINK))
    k = ease((t - tm) / 0.3)
    o = ['<g>' + bg_village() + '</g>', calendar(540, 650, t - tm),
         abuela(320, 1700, 0.42, face="smile"),
         person(760, 1720, 0.34, skin="brown", hair="short", haircol="#111", shirt=CYAN, pants="#1d3557", flip=True,
                face="joy"),
         phone(540, 1330, 0.22, 0.0, case=PINK),
         text_pop("A ESCONDIDAS", 540, 1060, k, size=86, fill=RED)]
    return "".join(o)


def s6(t, a, W, D):  # her first message ever was for him
    tp = wt(W, "primer", D * 0.3)
    o = [phone(540, 1050, 0.8, 1.0, sender="Abuela", glow=0.6 + 0.4 * math.sin(t * 4), case=PINK),
         cake(860, 1700, 0.6), abuela(220, 1760, 0.34, face="joy"), lucas(500, 1760, 0.34, face="joy")]
    if t >= tp:
        o.append(text_pop("SU PRIMER MENSAJE", 540, 400, ease((t - tp) / 0.3), size=80, fill=GOLD))
    return "".join(o)


def s7(t, a, W, D):  # loop: the message again + question + follow, then building bar (~2 s)
    o = [phone(540, 1250, 0.7, 1.0, sender="Abuela", case=PINK),
         text_pop("¿QUIÉN TE MANDÓ", 540, 420, ease(t / 0.3), size=74, fill=GOLD),
         text_pop("TU PRIMER MENSAJE?", 540, 515, ease(t / 0.3), size=74, fill=GOLD),
         text_pop("COMENTA", 540, 640, ease((t - 0.4) / 0.3), size=90, fill="#fff"),
         text_pop("CADA DÍA UNA HISTORIA", 540, 1850, ease((t - 0.8) / 0.3), size=64, fill=PINK)]
    o.append(edificio_bar(t, D))
    return "".join(o)


SCENES = [
    dict(bg=bg_blue(), fn=s0),
    dict(bg=bg_flat(), fn=s1, h="Piso 4", sub="El Edificio de los Misterios"),
    dict(bg=bg_flat(), fn=s2),
    dict(bg=bg_flat(), fn=s3, h="Toda la mañana"),
    dict(bg=bg_landing(), fn=s4, h="Por la tarde"),
    dict(bg=bg_landing(), fn=s5),
    dict(bg=bg_flat(), fn=s6),
    dict(bg=bg_blue(), fn=s7),
]

META = dict(
    title="Su abuela no tiene móvil… y le escribió un mensaje",
    thumb="¿SIN MÓVIL?",
    description="La abuela de Lucas nunca ha tenido móvil. Pero el día de su cumpleaños le llega un mensaje de un "
                "número desconocido firmado «TU ABUELA», todo en mayúsculas… Historia completa con giro final, en un "
                "solo vídeo. Pasa en el piso 4 de El Edificio de los Misterios. Ficción original. "
                "#shorts #misterio #historias #giroinesperado",
    tags=["historia completa", "misterio", "historias", "historia con giro final", "giro inesperado",
          "abuela", "primer mensaje", "móvil", "cumpleaños", "historia emotiva", "historia bonita",
          "el edificio de los misterios", "historias cortas", "ficción", "shorts"],
    pinned="¿Quién te mandó tu primer mensaje? Te leo en comentarios. "
           "Esta noche, episodio 1 del Edificio: el primer buzón tiene dueño",
    related="Su piso tiene 3 cuartos… y el plano dibuja 4",
    made_for_kids=False,
)

facts = [
    ("Ficción original: personajes inventados (Lucas, su abuela Carmen y el nieto del vecino); sin personas ni casos reales",
     "—", "no requiere verificación de datos"),
]
