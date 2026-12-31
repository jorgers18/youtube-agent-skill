"""HISTORIA COMPLETA — "Vive solo… y alguien le hace fotos mientras duerme". Ficción original de un solo Short
(CRECIMIENTO.md §12-16). Formato corto del 31/12/2026: 25-30 s, 6 frases, sin presentaciones, sin el Edificio en la voz.

Álex vive solo. Cada mañana tiene en el móvil una foto nueva de él dormido, a las cuatro, tomada desde el suelo.
Cierra con llave y tapa las cámaras: llega otra. Giro: es el robot aspirador que le regalaron por Navidad; limpia a
las cuatro y fotografía cada "obstáculo" que encuentra: su mano colgando de la cama. Inquietante y lógico.

Ganchos candidatos:
  1. "Vive solo… y alguien le hace fotos mientras duerme."  <- elegido (imposible, personal, se entiende en 2 s)
  2. "Cada mañana, su móvil tiene una foto de él dormido."
  3. "A las 4:00 alguien le fotografía desde el suelo."
Bucle: acaba con el robot bajo la cama y su luz roja a las 4:00; empieza en el mismo dormitorio a las 4:00.
"""
import math
from art import person, toon
from core import ease, wt

SUBS = 27  # suscriptores del canal para la barra final

TAG = "HISTORIA COMPLETA"

LINES = [
    "Vive solo… y alguien le hace fotos mientras duerme.",
    "Cada mañana, Álex tiene una foto nueva en el móvil: él, dormido, a las cuatro.",
    "Todas desde el suelo, a ras de la cama.",
    "Cierra con llave, tapa las cámaras… y llega otra.",
    "Es el robot aspirador que le regalaron por Navidad: limpia a las cuatro y fotografía cada obstáculo. Su mano, colgando de la cama.",
    "¿Qué aparato de tu casa te vigila? Comenta. Sígueme: cada día una historia nueva.",
]

RED, GOLD, CYAN, PINK, GREEN = "#e63946", "#ffd166", "#4cc9f0", "#f72585", "#80ed99"
FONT = 'font-family="DejaVu Sans" font-weight="bold"'
MONO = 'font-family="DejaVu Sans Mono" font-weight="bold"'
ALEX = dict(skin="light", hair="short", haircol="#3b2a20", shirt="#5a6fa8", pants="#2b2d42", shoes="#111")


def alex(x, y, s=1.0, flip=False, **kw):
    return person(x, y - 430 * s, s, flip=flip, **{**ALEX, **kw})  # y = suelo


# ---------------------------------------------------------------- helpers
def text_pop(txt, x, y, k, size=120, fill=PINK):
    k = max(0.0, min(1.0, k))
    return (f'<g transform="translate({x},{y}) scale({0.6 + 0.4 * k:.2f})" opacity="{k:.2f}">'
            f'<text x="0" y="0" {FONT} font-size="{size}" fill="{fill}" stroke="#111" stroke-width="9" '
            f'paint-order="stroke" text-anchor="middle">{txt}</text></g>')


def banner(txt, y, size=150, fill=GOLD):
    """Static big sign (no fade): readable from frame 0."""
    return (f'<text x="540" y="{y}" {FONT} font-size="{size}" fill="{fill}" stroke="#111" stroke-width="12" '
            f'paint-order="stroke" text-anchor="middle">{txt}</text>')


def end_bar(t, D, subs=None, goal=50):
    """Closing card (last ~2 s): bar SUBS/50 + 'Sígueme: cada día una historia nueva'."""
    subs = SUBS if subs is None else subs
    k = ease((t - (D - 2.2)) / 0.35)
    if k <= 0:
        return ""
    fw = 780 * subs / goal * min(1.0, k * 1.3)
    return (f'<g opacity="{k:.2f}"><rect x="0" y="0" width="1080" height="1920" fill="#0b0b1a" opacity=".84"/>'
            '<rect x="140" y="890" width="800" height="100" rx="50" fill="#0d0f16" stroke="#fff" stroke-width="8"/>'
            f'<rect x="150" y="900" width="{fw:.0f}" height="80" rx="40" fill="{PINK}"/>'
            f'<text x="540" y="962" {FONT} font-size="56" fill="#fff" stroke="#111" stroke-width="3" paint-order="stroke" '
            f'text-anchor="middle">{subs} / {goal}</text>'
            f'<text x="540" y="1160" {FONT} font-size="70" fill="{GOLD}" stroke="#111" stroke-width="8" paint-order="stroke" '
            'text-anchor="middle">Sígueme: cada día</text>'
            f'<text x="540" y="1260" {FONT} font-size="70" fill="{GOLD}" stroke="#111" stroke-width="8" paint-order="stroke" '
            'text-anchor="middle">una historia nueva</text></g>')


def dust(t, n=14, seed=3):
    """Floating dust specks in the moonlight (continuous motion)."""
    o = []
    for i in range(n):
        ph = (t * 0.08 + i * 0.137 + seed * 0.05) % 1.0
        x = (i * 173 + seed * 59) % 1080 + 30 * math.sin(t * 0.7 + i)
        y = 1700 - 1500 * ph
        o.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{3 + i % 3}" fill="#dfe7fd" opacity="{0.5 * math.sin(ph * math.pi):.2f}"/>')
    return "".join(o)


# ---------------------------------------------------------------- props
def phone(x, y, s, t, screen="", label="04:00"):
    """Smartphone with gradient body, camera notch and a photo on screen."""
    return toon(f'<g transform="translate({x},{y}) scale({s})">'
                '<defs><linearGradient id="a41ph" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#3a3f4b"/>'
                '<stop offset="1" stop-color="#0d0f14"/></linearGradient>'
                '<linearGradient id="a41sc" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1c2541"/>'
                '<stop offset="1" stop-color="#0b132b"/></linearGradient></defs>'
                '<rect x="-190" y="-360" width="380" height="720" rx="50" fill="url(#a41ph)"/>'
                '<rect x="-168" y="-330" width="336" height="660" rx="26" fill="url(#a41sc)"/>'
                '<rect x="-40" y="-322" width="80" height="18" rx="9" fill="#000"/>'
                f'{screen}'
                f'<rect x="-150" y="250" width="300" height="56" rx="28" fill="#000" opacity=".55"/>'
                f'<text x="0" y="290" {MONO} font-size="40" fill="{RED if int(t * 2) % 2 == 0 else "#fff"}" '
                f'text-anchor="middle">● {label}</text>'
                '<path d="M-150 -300 L-60 -300 L-150 -160 Z" fill="#fff" opacity=".08"/></g>')


def photo_sleeping(low=False):
    """Content of the photo: Álex asleep, seen from the floor (low=True: bed edge + hanging hand)."""
    if not low:
        return ('<rect x="-168" y="-300" width="336" height="540" fill="#16213e"/>'
                '<rect x="-168" y="40" width="336" height="200" fill="#e0e1dd"/>'
                '<ellipse cx="-40" cy="20" rx="80" ry="62" fill="#f2c9a0"/>'
                '<path d="M-110 -10 Q-40 -90 30 -10" fill="#3b2a20"/>'
                '<path d="M-70 25 q12 8 24 0 M-20 25 q12 8 24 0" stroke="#222" stroke-width="5" fill="none"/>'
                '<rect x="-168" y="70" width="336" height="170" fill="#5a6fa8"/>'
                f'<text x="110" y="-250" {FONT} font-size="44" fill="#adb5bd" text-anchor="middle">Zz</text>')
    return ('<rect x="-168" y="-300" width="336" height="540" fill="#10162b"/>'
            '<rect x="-168" y="-120" width="336" height="90" fill="#cfd2cd"/>'
            '<rect x="-168" y="-40" width="336" height="40" fill="#5a6fa8"/>'
            '<path d="M-10 -20 q-14 120 4 170 q10 20 26 2 q10 -60 4 -170z" fill="#f2c9a0" stroke="#222" stroke-width="4"/>'
            '<rect x="-168" y="160" width="336" height="80" fill="#2b2118"/>')


def robot(x, y, s, t, flash=0.0):
    """Robot vacuum: gradient disc, bumper, camera lens with red eye, brushes spinning."""
    rot = (t * 360) % 360
    eye = RED if int(t * 3) % 2 == 0 else "#7a1c22"
    br = "".join(f'<line x1="0" y1="0" x2="{60 * math.cos(math.radians(rot + a)):.1f}" '
                 f'y2="{20 * math.sin(math.radians(rot + a)):.1f}" stroke="#adb5bd" stroke-width="6"/>'
                 for a in (0, 120, 240))
    g = (f'<g transform="translate({x},{y}) scale({s})">'
         '<defs><radialGradient id="a41rb" cx=".35" cy=".3" r=".8"><stop offset="0" stop-color="#6c757d"/>'
         '<stop offset=".6" stop-color="#2b2f36"/><stop offset="1" stop-color="#111"/></radialGradient></defs>'
         '<ellipse cx="0" cy="70" rx="300" ry="50" fill="rgba(0,0,0,.4)"/>'
         f'<g transform="translate(-230,40)">{br}</g>'
         '<path d="M-290 0 Q-290 -110 0 -120 Q290 -110 290 0 L290 40 Q0 90 -290 40 Z" fill="url(#a41rb)"/>'
         '<path d="M-290 0 Q0 60 290 0 L290 40 Q0 90 -290 40 Z" fill="#1b1e24"/>'
         '<ellipse cx="0" cy="-80" rx="110" ry="26" fill="#495057"/>'
         '<circle cx="-200" cy="-40" r="8" fill="#adb5bd"/><circle cx="200" cy="-40" r="8" fill="#adb5bd"/>'
         '<rect x="-70" y="-10" width="140" height="56" rx="20" fill="#0b0b0f" stroke="#6c757d" stroke-width="5"/>'
         f'<circle cx="0" cy="18" r="20" fill="{eye}"/><circle cx="-6" cy="12" r="6" fill="#fff" opacity=".8"/>'
         '<path d="M-200 -70 Q-100 -105 0 -108" stroke="#fff" stroke-width="8" fill="none" opacity=".25"/></g>')
    out = toon(g)
    if flash > 0:
        out += f'<circle cx="{x}" cy="{y + 18 * s}" r="{120 + 400 * flash:.0f}" fill="#fff" opacity="{0.7 * (1 - flash):.2f}"/>'
    return out


def door_lock(x, y, s):
    return toon(f'<g transform="translate({x},{y}) scale({s})">'
                '<defs><linearGradient id="a41dr" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#8d6748"/>'
                '<stop offset="1" stop-color="#5b3f2a"/></linearGradient></defs>'
                '<rect x="-220" y="-500" width="440" height="1000" fill="url(#a41dr)"/>'
                '<rect x="-180" y="-450" width="360" height="380" fill="none" stroke="#4a3220" stroke-width="10"/>'
                '<rect x="-180" y="30" width="360" height="380" fill="none" stroke="#4a3220" stroke-width="10"/>'
                '<circle cx="150" cy="0" r="34" fill="#e9c46a"/><rect x="138" y="40" width="24" height="60" rx="8" fill="#b08968"/>'
                '<circle cx="142" cy="-10" r="10" fill="#fff" opacity=".6"/></g>')


def laptop_taped(x, y, s):
    return toon(f'<g transform="translate({x},{y}) scale({s})">'
                '<rect x="-260" y="-200" width="520" height="340" rx="18" fill="#343a40"/>'
                '<rect x="-235" y="-175" width="470" height="290" fill="#1d3557"/>'
                '<rect x="-60" y="-215" width="120" height="44" rx="6" fill="#f4d35e" transform="rotate(-6)"/>'
                '<path d="M-300 140 L300 140 L340 190 L-340 190 Z" fill="#adb5bd"/>'
                '<rect x="-60" y="150" width="120" height="16" rx="8" fill="#6c757d"/></g>')


# ---------------------------------------------------------------- backgrounds (three planes + gradients)
def bg_bedroom(lamp=False):
    glow = '<circle cx="880" cy="1180" r="300" fill="#ffd166" opacity=".14"/>' if lamp else ""
    return ('<defs><linearGradient id="a41wl" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#11142b"/>'
            '<stop offset="1" stop-color="#2a2f55"/></linearGradient>'
            '<linearGradient id="a41fl" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3a2e3f"/>'
            '<stop offset="1" stop-color="#1a1420"/></linearGradient>'
            '<radialGradient id="a41mn" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#cfe1ff" stop-opacity=".55"/>'
            '<stop offset="1" stop-color="#cfe1ff" stop-opacity="0"/></radialGradient></defs>'
            '<rect width="1080" height="1920" fill="url(#a41wl)"/>'
            # far: window with moon and city
            '<rect x="120" y="260" width="420" height="560" fill="#0a1128" stroke="#495057" stroke-width="16"/>'
            '<circle cx="420" cy="390" r="56" fill="#fefae0"/><circle cx="420" cy="390" r="160" fill="url(#a41mn)"/>'
            + "".join(f'<rect x="{140 + i * 66}" y="{640 - (i * 37) % 120}" width="50" height="{180 + (i * 37) % 120}" '
                      f'fill="#141a33"/>' for i in range(6))
            + '<rect x="320" y="260" width="12" height="560" fill="#495057"/>'
            '<path d="M120 820 L540 820 L860 1640 L-200 1640 Z" fill="#cfe1ff" opacity=".05"/>'
            # mid: bed
            '<rect x="0" y="1560" width="1080" height="360" fill="url(#a41fl)"/>'
            '<rect x="560" y="1080" width="520" height="160" rx="20" fill="#4a3b5c"/>'
            '<rect x="540" y="1240" width="560" height="200" rx="18" fill="#e0e1dd"/>'
            '<rect x="540" y="1300" width="560" height="160" rx="18" fill="#5a6fa8"/>'
            '<path d="M560 1330 q120 -30 240 0 q120 30 280 0" stroke="#465a8c" stroke-width="10" fill="none"/>'
            '<rect x="560" y="1440" width="30" height="140" fill="#2b2118"/>'
            f'{glow}'
            # near: nightstand blurred at the edge
            '<rect x="-40" y="1500" width="220" height="420" rx="16" fill="#1a1420" opacity=".9"/>'
            '<rect x="-20" y="1540" width="180" height="20" fill="#3a2e3f"/>')


def bg_dark_room():
    return ('<defs><radialGradient id="a41dk" cx=".5" cy=".45" r=".7"><stop offset="0" stop-color="#2a2f55"/>'
            '<stop offset="1" stop-color="#07080f"/></radialGradient></defs>'
            '<rect width="1080" height="1920" fill="url(#a41dk)"/>'
            '<rect x="0" y="1600" width="1080" height="320" fill="#1a1420"/>'
            '<path d="M0 1600 L1080 1600" stroke="#3a2e3f" stroke-width="6"/>')


def bg_under_bed():
    """Floor-level view: bed edge on top, floorboards in perspective, slipper in the foreground."""
    return ('<defs><linearGradient id="a41ub" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0b0d18"/>'
            '<stop offset="1" stop-color="#2b2238"/></linearGradient></defs>'
            '<rect width="1080" height="1920" fill="url(#a41ub)"/>'
            + "".join(f'<line x1="540" y1="900" x2="{-600 + i * 230}" y2="1920" stroke="#3a2e3f" stroke-width="5"/>'
                      for i in range(11))
            + '<rect x="0" y="0" width="1080" height="420" fill="#5a6fa8"/>'
            '<path d="M0 420 q90 40 180 0 q90 40 180 0 q90 40 180 0 q90 40 180 0 q90 40 180 0 q90 40 180 0 V480 H0z" fill="#465a8c"/>'
            '<ellipse cx="130" cy="1830" rx="170" ry="70" fill="#7b2d26" opacity=".95"/>')


# ---------------------------------------------------------------- scenes
def s0(t, a, W, D):  # hook: big sign from frame 0 + phone with the photo
    return (dust(t) + phone(540, 1330, 0.62 + 0.01 * math.sin(t * 2), t, photo_sleeping())
            + banner("4:00", 560, 210, RED)
            + banner("¿QUIÉN LE HACE", 760, 104, GOLD) + banner("FOTOS DORMIDO?", 880, 104, GOLD))


def s1(t, a, W, D):  # Álex wakes up, a new photo every morning
    tp = wt(W, "cuatro", D * 0.7)
    o = [dust(t, seed=5), alex(330, 1860, 1.75, face="shock", tilt=1.5 * math.sin(t * 2)),
         phone(820, 1080, 0.55, t, photo_sleeping())]
    o.append(text_pop("CADA MAÑANA", 540, 330, ease(t / 0.3), size=104, fill=GOLD))
    if t >= tp:
        o.append(text_pop("04:00", 820, 540, ease((t - tp) / 0.3), size=120, fill=RED))
    return "".join(o)


def s2(t, a, W, D):  # all from the floor
    o = [phone(540, 1100, 0.95 + 0.02 * math.sin(t * 1.5), t, photo_sleeping(low=True)),
         text_pop("DESDE EL SUELO", 540, 330, ease(t / 0.3), size=110, fill=PINK)]
    return "".join(o)


def s3(t, a, W, D):  # locks the door, tapes the cameras… another one arrives
    to = wt(W, "otra", D * 0.75)
    o = [door_lock(250, 1150, 0.95), laptop_taped(760, 1500, 0.7),
         alex(560, 1880, 1.45, face="sad", tilt=1.2 * math.sin(t * 1.8))]
    if t >= to:
        k = ease((t - to) / 0.3)
        o.append(f'<g opacity="{k:.2f}"><rect x="120" y="260" width="840" height="170" rx="40" fill="#f8f9fa" '
                 f'stroke="#111" stroke-width="8"/><circle cx="210" cy="345" r="44" fill="{RED}"/>'
                 f'<text x="580" y="370" {FONT} font-size="64" fill="#111" text-anchor="middle">NUEVA FOTO · 04:00</text></g>')
    return "".join(o)


def s4(t, a, W, D):  # twist: the Christmas robot vacuum photographs every obstacle: his hanging hand
    tr = wt(W, "robot", 0.3)
    tf = wt(W, "fotografía", D * 0.5)
    tm = wt(W, "mano", D * 0.75)
    x = 540 + 160 * math.sin(t * 0.9)
    fl = ease((t - tf) / 0.5) if tf <= t < tf + 0.5 else 0.0
    o = ['<path d="M520 470 q-30 260 10 400 q20 40 50 4 q22 -140 8 -404z" fill="#f2c9a0" stroke="#1a1420" stroke-width="6"/>',
         robot(x, 1500, 1.35, t, fl)]
    if t >= tr:
        o.append(text_pop("ROBOT ASPIRADOR", 540, 1080, ease((t - tr) / 0.3), size=96, fill=GOLD))
        o.append(text_pop("REGALO DE NAVIDAD", 540, 1190, ease((t - tr - 0.4) / 0.3), size=70, fill="#fff"))
    if t >= tm:
        o.append(f'<g opacity="{ease((t - tm) / 0.3):.2f}"><rect x="450" y="450" width="200" height="480" rx="20" '
                 f'fill="none" stroke="{RED}" stroke-width="10"/></g>')
        o.append(text_pop("OBSTÁCULO", 830, 720, ease((t - tm) / 0.3), size=80, fill=RED))
    return "".join(o)


def s5(t, a, W, D):  # loop: robot under the bed at 4:00 + question + follow, then bar
    o = [robot(700, 1700, 0.9, t),
         text_pop("¿QUÉ APARATO", 540, 360, ease(t / 0.3), size=96, fill=GOLD),
         text_pop("TE VIGILA?", 540, 480, ease(t / 0.3), size=96, fill=GOLD),
         text_pop("COMENTA", 540, 700, ease((t - 0.4) / 0.3), size=110, fill="#fff")]
    o.append(end_bar(t, D))
    return "".join(o)


SCENES = [
    dict(bg=bg_bedroom(), fn=s0),
    dict(bg=bg_bedroom(lamp=True), fn=s1),
    dict(bg=bg_dark_room(), fn=s2),
    dict(bg=bg_bedroom(lamp=True), fn=s3),
    dict(bg=bg_under_bed(), fn=s4),
    dict(bg=bg_bedroom(), fn=s5),
]

META = dict(
    title="Vive solo… y alguien le hace fotos mientras duerme",
    thumb="FOTOS A LAS 4:00",
    description="Álex vive solo. Pero cada mañana tiene en el móvil una foto nueva de él dormido, hecha a las cuatro "
                "y desde el suelo. Cierra con llave, tapa las cámaras… y llega otra. Historia completa con giro final, "
                "en un solo vídeo. Ficción original. #shorts #misterio #historias #giroinesperado",
    tags=["historia completa", "misterio", "historias", "historia con giro final", "giro inesperado",
          "fotos mientras duermes", "robot aspirador", "misterio inquietante", "historia de misterio",
          "historias cortas", "ficción", "historias que dan escalofríos", "shorts"],
    pinned="¿Qué aparato de tu casa crees que te vigila? Te leo. "
           "Esta noche, otra historia. Comenta y tu nombre puede salir en un buzón",
    related="Vive en un 9º piso… y le escriben en la ventana",
    made_for_kids=False,
)

facts = [
    ("Ficción original: personaje inventado (Álex); sin personas ni casos reales", "—", "no requiere verificación"),
    ("Algunos robots aspiradores con cámara fotografían obstáculos para mejorar su navegación", "—",
     "hecho general conocido; se usa como recurso de ficción"),
]
