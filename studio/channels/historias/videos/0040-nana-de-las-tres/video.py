"""HISTORIA COMPLETA — "Vive solo… y cada noche cantan dentro de su casa". Ficción original de un solo Short, con giro
final y sin continuación (CRECIMIENTO.md §12-13). Misterio inquietante (algo imposible en TU casa). Pasa en "el piso 10"
del Edificio de los Misterios; la vecina que se queja es Marta, la del piso 9 (0039).

Diego, panadero, vive solo en el piso 10 y de noche nunca está. Marta, la del 9, le dice que cada noche a las tres le
oye cantar una nana. Diego deja el móvil grabando en el salón vacío: a las tres, una voz de hombre canta dentro de su
casa. Sale de la pared: en el armario empotrado, tras unas cajas, un vigilabebés de los noventa enchufado, olvidado
por los dueños anteriores, que capta la señal del piso 11, donde un padre primerizo canta a su bebé a las tres. Diego
le deja una nota: «Cantas muy bien. Pero baja un poco: te oye todo el edificio». Sin terror, lógico.

Ganchos candidatos:
  1. "Vive solo… y cada noche cantan dentro de su casa."  <- elegido (imposible, concreto, personal: tu casa vacía)
  2. "Su casa está vacía de noche… y la vecina le oye cantar."
  3. "A las tres en punto, una voz canta en su salón vacío."
Bucle: acaba con la lucecita verde del aparato a las 3:00; empieza con el mismo salón vacío y las notas flotando.
Cartel desde el fotograma 0 (sin fundido): "3:00" / "¿QUIÉN CANTA / EN SU CASA?".
Cierre: barra del edificio SUBS/50 + "¡Comenta y tu nombre sale en un buzón!" en los últimos ~2 s (copiada de 0038).
"""
import math
from art import person
from core import ease, wt

SUBS = 27  # suscriptores del canal para la barra del edificio (actualizar en cada tanda)

TAG = "HISTORIA COMPLETA"

LINES = [
    "Vive solo… y cada noche cantan dentro de su casa.",
    "Diego vive solo en el piso diez del Edificio de los Misterios. Es panadero: de noche, nunca está en casa.",
    "Pero Marta, la vecina del nueve, sube enfadada: «Todas las noches, a las tres, te oigo cantar una nana».",
    "Diego deja el móvil grabando en el salón vacío. A las tres en punto… una voz de hombre canta. Dentro de su casa.",
    "La voz sale de la pared. En el armario empotrado, detrás de unas cajas, hay un aparato viejo, enchufado, con una luz verde.",
    "Es un vigilabebés de los noventa. Los dueños anteriores lo dejaron conectado. Y capta la señal… del piso de arriba.",
    "En el once vive un padre primerizo. Su bebé solo se duerme si le canta. A las tres. Desde hace tres semanas.",
    "Diego le dejó una nota en el buzón: «Cantas muy bien. Pero baja un poco: te oye todo el edificio».",
    "¿Cuál es el ruido más raro que has oído en tu casa de noche? Comenta. Sígueme: cada día una historia nueva.",
]

RED, GOLD, CYAN, PINK, GREEN = "#e63946", "#ffd166", "#4cc9f0", "#f72585", "#80ed99"
AMBER = "#ffb703"
FONT = 'font-family="DejaVu Sans" font-weight="bold"'
HAND = 'font-family="DejaVu Serif" font-style="italic"'
MONO = 'font-family="DejaVu Sans Mono" font-weight="bold"'
DIEGO = dict(skin="tan", hair="short", haircol="#1b1b1b", shirt="#f8f9fa", pants="#495057", shoes="#111")
MARTA = dict(skin="light", hair="curly", haircol="#5e3023", shirt="#2a9d8f", pants="#22223b", shoes="#fff")
PADRE = dict(skin="light", hair="slick", haircol="#7f5539", shirt="#577590", pants="#22223b", shoes="#111")


def diego(x, y, s=1.0, flip=False, **kw):
    return person(x, y - 430 * s, s, flip=flip, **{**DIEGO, **kw})  # y = suelo


def marta(x, y, s=1.0, flip=False, **kw):
    return person(x, y - 430 * s, s, flip=flip, **{**MARTA, **kw})  # y = suelo


def padre(x, y, s=1.0, flip=False, **kw):
    return person(x, y - 430 * s, s, flip=flip, **{**PADRE, **kw})  # y = suelo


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


def bubble(x, y, txt, k, size=54, fill="#fff"):
    k = max(0.0, min(1.0, k))
    w = len(txt) * size * 0.55 + 80
    return (f'<g transform="translate({x},{y}) scale({0.6 + 0.4 * k:.2f})" opacity="{k:.2f}">'
            f'<rect x="{-w / 2:.0f}" y="-60" width="{w:.0f}" height="110" rx="40" fill="{fill}" stroke="#111" stroke-width="6"/>'
            f'<text x="0" y="14" {HAND} font-size="{size}" fill="#111" text-anchor="middle">{txt}</text></g>')


# ---------------------------------------------------------------- props
def notes(t, x0=540, y0=1100, n=5, col=GOLD):
    """Musical notes floating up through the room."""
    o = []
    for i in range(n):
        ph = (t * 0.35 + i / n) % 1.0
        x = x0 + 260 * math.sin(i * 1.7 + t * 0.8) * (0.4 + ph)
        y = y0 - 600 * ph
        op = math.sin(ph * math.pi)
        o.append(f'<text x="{x:.0f}" y="{y:.0f}" {FONT} font-size="{90 + 20 * (i % 2)}" fill="{col}" stroke="#111" '
                 f'stroke-width="4" paint-order="stroke" opacity="{op:.2f}" text-anchor="middle">{"♪♫"[i % 2]}</text>')
    return "".join(o)


def clock(x, y, s=1.0, txt="3:00"):
    return (f'<g transform="translate({x},{y}) scale({s})">'
            '<rect x="-200" y="-90" width="400" height="180" rx="24" fill="#0b0b0f" stroke="#495057" stroke-width="8"/>'
            f'<text x="0" y="45" {MONO} font-size="130" fill="{RED}" text-anchor="middle">{txt}</text></g>')


def mobile_rec(x, y, s, t):
    on = int(t * 2) % 2 == 0
    return (f'<g transform="translate({x},{y}) scale({s})">'
            '<rect x="-150" y="-280" width="300" height="560" rx="40" fill="#111" stroke="#adb5bd" stroke-width="6"/>'
            '<rect x="-130" y="-240" width="260" height="480" rx="14" fill="#1d3557"/>'
            f'<circle cx="0" cy="-80" r="50" fill="{RED if on else "#5a1a1a"}"/>'
            f'<text x="0" y="40" {FONT} font-size="44" fill="#fff" text-anchor="middle">GRABANDO</text>'
            + "".join(f'<rect x="{-110 + i * 28}" y="{140 - 40 * abs(math.sin(t * 5 + i))}" width="16" '
                      f'height="{80 * abs(math.sin(t * 5 + i)) + 6:.0f}" fill="{GREEN}"/>' for i in range(8))
            + '</g>')


def monitor(x, y, s=1.0, k=1.0, t=0.0):
    """90s baby-monitor receiver: beige box, antenna, speaker grille, green LED."""
    led = GREEN if int(t * 3) % 2 == 0 else "#2d6a4f"
    return (f'<g transform="translate({x},{y}) scale({s})" opacity="{max(0.0, min(1.0, k)):.2f}">'
            '<rect x="-20" y="-330" width="26" height="200" rx="10" fill="#495057"/>'
            '<rect x="-150" y="-150" width="300" height="320" rx="40" fill="#e9dcc9" stroke="#111" stroke-width="8"/>'
            + "".join(f'<rect x="-100" y="{-100 + i * 34}" width="200" height="14" rx="7" fill="#8d8172"/>' for i in range(5))
            + f'<circle cx="0" cy="110" r="22" fill="{led}" stroke="#111" stroke-width="4"/>'
            '<path d="M150 120 Q230 140 240 300" stroke="#111" stroke-width="10" fill="none"/></g>')


def wardrobe(open_k=1.0):
    """Built-in wardrobe with boxes; doors swing open."""
    k = ease(max(0.0, min(1.0, open_k)))
    dw = 300 * (1 - k) + 40 * k
    return ('<rect x="160" y="520" width="760" height="1200" fill="#2b2118" stroke="#111" stroke-width="10"/>'
            '<rect x="220" y="1380" width="260" height="200" fill="#bc8a5f" stroke="#111" stroke-width="6"/>'
            '<rect x="600" y="1430" width="260" height="150" fill="#a47148" stroke="#111" stroke-width="6"/>'
            '<rect x="180" y="1580" width="720" height="20" fill="#6f4e37"/>'
            f'<rect x="160" y="520" width="{dw + 80:.0f}" height="1200" fill="#d4a373" stroke="#111" stroke-width="8"/>'
            f'<rect x="{920 - dw - 80:.0f}" y="520" width="{dw + 80:.0f}" height="1200" fill="#d4a373" stroke="#111" '
            'stroke-width="8"/>')


def crib(x, y, s):
    return (f'<g transform="translate({x},{y}) scale({s})">'
            '<rect x="-260" y="-160" width="520" height="220" fill="#fefae0" stroke="#111" stroke-width="8"/>'
            + "".join(f'<line x1="{-230 + i * 52}" y1="-160" x2="{-230 + i * 52}" y2="60" stroke="#111" stroke-width="7"/>'
                      for i in range(10))
            + '<rect x="-270" y="60" width="20" height="120" fill="#111"/><rect x="250" y="60" width="20" height="120" '
            'fill="#111"/><circle cx="-60" cy="-110" r="50" fill="#f1c7a0" stroke="#111" stroke-width="6"/>'
            '<path d="M-82 -115 q10 6 20 0 M-58 -115 q10 6 20 0" stroke="#222" stroke-width="5" fill="none"/></g>')


def mailbox_note(x, y, s, k, lines=("Cantas muy bien.", "Pero baja un poco:", "te oye todo el edificio.", "Diego, 10.º")):
    k = max(0.0, min(1.0, k))
    o = [f'<g transform="translate({x},{y}) rotate(-3) scale({s * (0.6 + 0.4 * k):.2f})" opacity="{k:.2f}">'
         '<rect x="-400" y="-230" width="800" height="460" fill="#fff8e1" stroke="#111" stroke-width="6"/>']
    for i, ln in enumerate(lines):
        o.append(f'<text x="0" y="{-130 + i * 95}" {HAND} font-size="{62 if i < 3 else 52}" fill="#1d3557" '
                 f'text-anchor="middle">{ln}</text>')
    o.append('</g>')
    return "".join(o)


# ---------------------------------------------------------------- backgrounds
def bg_flat_night():
    """Empty living room of piso 10 at night: moonlit window, sofa, dark wall."""
    return ('<rect width="1080" height="1920" fill="#1b1b3a"/>'
            '<rect x="0" y="1620" width="1080" height="300" fill="#3d3047"/>'
            '<rect x="90" y="300" width="380" height="560" fill="#0d1b2a" stroke="#6c757d" stroke-width="14"/>'
            '<circle cx="330" cy="430" r="60" fill="#fefae0" opacity=".9"/>'
            '<rect x="560" y="1380" width="440" height="200" rx="30" fill="#4a4e69"/>'
            '<rect x="540" y="1300" width="60" height="280" rx="20" fill="#3c3f58"/>'
            '<rect x="960" y="1300" width="60" height="280" rx="20" fill="#3c3f58"/>')


def bg_bakery():
    return ('<rect width="1080" height="1920" fill="#7f5539"/>'
            '<rect x="0" y="1620" width="1080" height="300" fill="#432818"/>'
            '<rect x="560" y="700" width="460" height="560" rx="20" fill="#343a40" stroke="#111" stroke-width="10"/>'
            '<rect x="600" y="760" width="380" height="200" fill="#e85d04" opacity=".8"/>'
            + "".join(f'<ellipse cx="{640 + i * 100}" cy="1060" rx="40" ry="22" fill="#e9c46a"/>' for i in range(4)))


def bg_landing():
    return ('<rect width="1080" height="1920" fill="#3d405b"/>'
            '<rect x="0" y="1640" width="1080" height="280" fill="#6d6875"/>'
            '<rect x="700" y="600" width="300" height="1040" fill="#6f4e37" stroke="#111" stroke-width="8"/>'
            f'<text x="850" y="700" {FONT} font-size="70" fill="{GOLD}" text-anchor="middle">10.º</text>')


def bg_nursery():
    return ('<rect width="1080" height="1920" fill="#22223b"/>'
            '<circle cx="540" cy="1100" r="620" fill="#ffd166" opacity=".08"/>'
            '<rect x="0" y="1640" width="1080" height="280" fill="#4a4e69"/>')


def bg_mailboxes():
    return ('<rect width="1080" height="1920" fill="#495057"/>'
            + "".join(f'<rect x="{80 + (i % 4) * 235}" y="{380 + (i // 4) * 170}" width="210" height="140" fill="#b08968" '
                      f'stroke="#111" stroke-width="6"/><text x="{185 + (i % 4) * 235}" y="{470 + (i // 4) * 170}" {FONT} '
                      f'font-size="44" fill="#111" text-anchor="middle">{i + 1}</text>' for i in range(12)))


# ---------------------------------------------------------------- scenes
def s0(t, a, W, D):  # hook: empty room, notes floating + big sign from frame 0
    return (notes(t, 540, 1500) + banner("3:00", 1000, 230, RED)
            + banner("¿QUIÉN CANTA", 1250, 120, GOLD) + banner("EN SU CASA?", 1390, 120, GOLD))


def s1(t, a, W, D):  # Diego, baker, never home at night
    tp = wt(W, "panadero", D * 0.5)
    o = [diego(300, 1800, 0.62, face="smile", cap="#fff")]
    if t >= tp:
        o.append(text_pop("DE NOCHE", 540, 700, ease((t - tp) / 0.3), size=120, fill=GOLD))
        o.append(text_pop("NUNCA EN CASA", 540, 840, ease((t - tp - 0.5) / 0.3), size=100, fill="#fff"))
    return "".join(o)


def s2(t, a, W, D):  # Marta (piso 9) complains: every night at 3 she hears him sing
    tn = wt(W, "Todas", D * 0.4)
    o = [marta(300, 1800, 0.6, face="sad"), diego(800, 1800, 0.6, flip=True, face="shock")]
    if t >= tn:
        o.append(bubble(500, 620, "«Todas las noches,", ease((t - tn) / 0.3), size=58))
        o.append(bubble(500, 790, "a las tres, cantas»", ease((t - tn - 0.9) / 0.3), size=58))
    return "".join(o)


def s3(t, a, W, D):  # phone recording in the empty room; at 3:00 a man's voice sings
    tv = wt(W, "voz", D * 0.55)
    o = [mobile_rec(300, 1300, 0.7, t), clock(780, 1000, 0.9, "2:59" if t < tv else "3:00")]
    if t >= tv:
        o.append(notes(t - tv, 760, 1500))
        o.append(text_pop("DENTRO DE SU CASA", 540, 520, ease((t - tv - 0.8) / 0.3), size=84, fill=PINK))
    return "".join(o)


def s4(t, a, W, D):  # voice from the wall; wardrobe opens; old device with green light
    tw = wt(W, "armario", D * 0.3)
    k = ease((t - tw) / 1.0) if t >= tw else 0.0
    o = [wardrobe(k)]
    if k > 0.5:
        o.append(monitor(540, 1150, 0.9, ease((t - tw - 0.6) / 0.4), t))
    o.append(notes(t, 540, 1200, n=3))
    return "".join(o)


def s5(t, a, W, D):  # it is a 90s baby monitor that picks up the signal from upstairs
    tu = wt(W, "arriba", D * 0.75)
    o = [monitor(540, 1250, 1.2, 1.0, t),
         text_pop("VIGILABEBÉS", 540, 520, ease(t / 0.3), size=120, fill=GOLD),
         text_pop("DE LOS 90", 540, 660, ease((t - 0.4) / 0.3), size=100, fill="#fff")]
    if t >= tu:
        k = ease((t - tu) / 0.3)
        o.append(f'<path d="M540 880 V760" stroke="{CYAN}" stroke-width="16" opacity="{k:.2f}"/>')
        o.append(text_pop("↑ PISO 11", 540, 1780, k, size=110, fill=CYAN))
    return "".join(o)


def s6(t, a, W, D):  # piso 11: new dad sings to his baby at 3
    tt = wt(W, "tres.", D * 0.6)
    o = [crib(700, 1500, 0.9), padre(260, 1800, 0.62, face="joy"), notes(t, 420, 1100, n=4),
         text_pop("PISO 11", 540, 520, ease(t / 0.3), size=120, fill=GOLD)]
    if t >= tt:
        o.append(clock(540, 760, 0.8, "3:00"))
    return "".join(o)


def s7(t, a, W, D):  # Diego's note in the mailbox
    return (mailbox_note(540, 1250, 1.05, ease(t / 0.4)) + diego(820, 1880, 0.42, flip=True, face="joy", cap="#fff"))


def s8(t, a, W, D):  # loop: room at 3:00 + question + follow, then building bar (~2 s)
    o = [monitor(540, 1350, 0.8, 1.0, t), notes(t, 540, 1300, n=3),
         text_pop("¿EL RUIDO MÁS RARO", 540, 340, ease(t / 0.3), size=76, fill=GOLD),
         text_pop("DE TU CASA DE NOCHE?", 540, 440, ease(t / 0.3), size=76, fill=GOLD),
         text_pop("COMENTA", 540, 700, ease((t - 0.4) / 0.3), size=110, fill="#fff"),
         text_pop("CADA DÍA UNA HISTORIA", 540, 1800, ease((t - 0.8) / 0.3), size=64, fill=PINK)]
    o.append(edificio_bar(t, D))
    return "".join(o)


SCENES = [
    dict(bg=bg_flat_night(), fn=s0),
    dict(bg=bg_bakery(), fn=s1, h="Piso 10", sub="El Edificio de los Misterios"),
    dict(bg=bg_landing(), fn=s2),
    dict(bg=bg_flat_night(), fn=s3),
    dict(bg=bg_flat_night(), fn=s4),
    dict(bg=bg_flat_night(), fn=s5),
    dict(bg=bg_nursery(), fn=s6),
    dict(bg=bg_mailboxes(), fn=s7),
    dict(bg=bg_flat_night(), fn=s8),
]

META = dict(
    title="Vive solo… y cada noche cantan dentro de su casa",
    thumb="¿QUIÉN CANTA A LAS 3:00?",
    description="Diego vive solo y de noche nunca está en casa. Pero su vecina le oye cantar una nana cada noche a las "
                "tres. Deja el móvil grabando en el salón vacío… y a las tres, una voz canta dentro de su casa. "
                "Historia completa con giro final, en un solo vídeo. Pasa en el piso 10 de El Edificio de los "
                "Misterios. Ficción original. #shorts #misterio #historias #giroinesperado",
    tags=["historia completa", "misterio", "historias", "historia con giro final", "giro inesperado",
          "ruidos de noche", "una voz en mi casa", "misterio inquietante", "historia de misterio", "vigilabebés",
          "el edificio de los misterios", "historias cortas", "ficción", "historias que dan escalofríos", "shorts"],
    pinned="¿Cuál es el ruido más raro que has oído en tu casa de noche? Te leo. "
           "Mañana, el piso 11. Comenta y tienes buzón en el edificio",
    related="Llamó a su casa vacía… y contestó su propia voz",
    made_for_kids=False,
)

facts = [
    ("Ficción original: personajes inventados (Diego, Marta del 9.º y el padre del 11.º); sin personas ni casos reales",
     "—", "no requiere verificación de datos"),
    ("Los vigilabebés analógicos antiguos pueden captar la señal de otro emisor cercano en la misma frecuencia",
     "—", "hecho general conocido; se usa como recurso de ficción"),
]
