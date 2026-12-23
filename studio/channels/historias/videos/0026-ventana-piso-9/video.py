"""HISTORIA COMPLETA — "La ventana del noveno". Ficción original de un solo Short, con giro final y sin continuación.

Formato nuevo del canal (CRECIMIENTO.md §12): historia completa de 35-45 s, gancho = situación imposible en la primera
frase (al estilo de "Su edificio tiene 12 plantas… y el ascensor marcó la 13").
Daniel se muda a un noveno piso; cada mañana, al empañarse el cristal, aparece un mensaje escrito con el dedo
("HOLA", "¿JUGAMOS?", "MIRA DEBAJO"). Bajo la ventana, una tabla suelta y una lata con dibujos y una nota: las letras
las escribió una niña con el dedo y salen cuando hace frío; firma "Carmen, 9 años". Giro: Carmen es su madre: sin
saberlo, ha alquilado el piso donde ella creció. Explicación humana (la grasa del dedo marca el cristal y reaparece con
el vaho), nada sobrenatural ni violento.

Ganchos candidatos:
  1. "Vive en un noveno piso… y cada mañana alguien le escribe en la ventana."  <- elegido (imposible, 13 palabras)
  2. "Cada mañana, en su ventana empañada, aparecía un mensaje nuevo."
  3. "Nadie podía llegar a su ventana. Y alguien le escribía cada día."
Bucle: acaba con el cristal empañado y su propio mensaje; empieza con el mismo cristal y "HOLA".
Cartel desde el fotograma 0 (sin fundido): "PISO 9" + "¿QUIÉN ESCRIBE?".

Dibujos nuevos: Daniel, edificio de noche con la ventana del 9 encendida, ventana empañada con letras de dedo,
tabla suelta del suelo, lata oxidada con dibujos infantiles, nota, móvil con llamada "MAMÁ", Carmen de niña (foto).
"""
import math
import random
from art import person
from core import ease, wt

TAG = "HISTORIA COMPLETA"

LINES = [
    "Vive en un noveno piso… y cada mañana alguien le escribe en la ventana.",
    "Daniel acababa de mudarse. Con el primer frío, el cristal se empañó y apareció una palabra: hola.",
    "La borró. Al día siguiente, otra: ¿jugamos? Y luego: mira debajo.",
    "Bajo la ventana había una tabla suelta. Dentro, una lata oxidada llena de dibujos.",
    "Y una nota: las letras las escribí con el dedo; salen cuando hace frío. Firmado: Carmen, nueve años.",
    "Daniel se quedó helado. Carmen es el nombre de su madre.",
    "La llamó. Ella se emocionó: ese era mi cuarto… ¿todavía se ven mis letras?",
    "¿Qué mensaje dejarías tú en el cristal? Comenta. Sígueme: cada día una historia nueva.",
]

RED, GOLD, CYAN, PINK, AMBER = "#e63946", "#ffd166", "#4cc9f0", "#f72585", "#ff9f1c"
FONT = 'font-family="DejaVu Sans" font-weight="bold"'
HAND = 'font-family="DejaVu Sans" font-weight="bold" font-style="italic"'
DANIEL = dict(skin="light", hair="slick", haircol="#3d2b1f", shirt="#3a86ff", pants="#22223b", shoes="#111")
CARMEN = dict(skin="light", hair="curly", haircol="#6f4e37", shirt="#ff8fab", pants="#5a189a", shoes="#111")


# ---------------------------------------------------------------- characters
def daniel(x, y, s=1.0, flip=False, **kw):
    """Daniel (≈28): dark slick hair, blue jumper with a grey collar."""
    tr = f'translate({x},{y}) scale({-s if flip else s},{s})'
    collar = f'<g transform="{tr}"><path d="M-60 10 L0 60 L60 10 Z" fill="#adb5bd"/></g>'
    return person(x, y, s, flip=flip, **{**DANIEL, **kw}) + collar


def carmen_kid(x, y, s=1.0, flip=False, **kw):
    """Carmen at 9 (in an old photo): curly brown hair with a yellow bow, pink jumper."""
    tr = f'translate({x},{y}) scale({-s if flip else s},{s})'
    bow = (f'<g transform="{tr}"><path d="M60 -200 L110 -230 L110 -170 Z M60 -200 L10 -230 L10 -170 Z" fill="{GOLD}"/>'
           '<circle cx="60" cy="-200" r="14" fill="#f4a261"/></g>')
    return person(x, y, s, flip=flip, **{**CARMEN, **kw}) + bow


# ---------------------------------------------------------------- props
def text_pop(txt, x, y, k, size=120, fill=PINK):
    return (f'<g transform="translate({x},{y}) scale({0.6 + 0.4 * k:.2f})" opacity="{k:.2f}">'
            f'<text x="0" y="0" {FONT} font-size="{size}" fill="{fill}" stroke="#111" stroke-width="9" '
            f'paint-order="stroke" text-anchor="middle">{txt}</text></g>')


def banner(txt, y, size=150, fill=GOLD):
    """Static big sign (no fade): readable from frame 0."""
    return (f'<text x="540" y="{y}" {FONT} font-size="{size}" fill="{fill}" stroke="#111" stroke-width="12" '
            f'paint-order="stroke" text-anchor="middle">{txt}</text>')


def foggy_window(x, y, s=1.0, word="", k=1.0, fog=1.0, size=150):
    """Window seen from inside: frame, cross bar, city lights behind, grey fog with finger-written word."""
    random.seed(4)
    o = [f'<g transform="translate({x},{y}) scale({s})">',
         '<rect x="-400" y="-520" width="800" height="1040" rx="16" fill="#0b132b"/>']
    for _ in range(40):
        o.append(f'<rect x="{random.randint(-380, 360)}" y="{random.randint(-100, 480)}" width="18" height="24" '
                 f'fill="#ffd166" opacity="{random.choice((.4, .6, .8))}"/>')
    o.append(f'<rect x="-400" y="-520" width="800" height="1040" rx="16" fill="#dee2e6" opacity="{0.75 * fog:.2f}"/>')
    for i in range(18):
        dx = -380 + i * 44
        o.append(f'<path d="M{dx} 380 q6 60 0 140" stroke="#adb5bd" stroke-width="6" fill="none" opacity="{0.5 * fog:.2f}"/>')
    if word:
        o.append(f'<text x="0" y="40" {HAND} font-size="{size}" fill="#0b132b" opacity="{0.85 * k:.2f}" '
                 f'text-anchor="middle" letter-spacing="6">{word}</text>')
    o.append('<rect x="-420" y="-540" width="840" height="1080" rx="20" fill="none" stroke="#f8f9fa" stroke-width="40"/>'
             '<rect x="-12" y="-520" width="24" height="1040" fill="#f8f9fa"/>'
             '<rect x="-460" y="530" width="920" height="60" fill="#e9ecef"/></g>')
    return "".join(o)


def finger(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) rotate(-25) scale({s})">'
            '<rect x="-34" y="0" width="68" height="220" rx="34" fill="#f1c27d" stroke="#111" stroke-width="5"/>'
            '<rect x="-70" y="180" width="140" height="160" rx="50" fill="#f1c27d" stroke="#111" stroke-width="5"/></g>')


def building(x, y, s=1.0, lit_floor=9):
    """Tall block of flats at night, 10 floors; only the 9th-floor window is glowing."""
    o = [f'<g transform="translate({x},{y}) scale({s})">',
         '<rect x="-260" y="-1100" width="520" height="1100" fill="#3c4a5c" stroke="#1d2633" stroke-width="10"/>']
    for f in range(10):
        fy = -60 - f * 105
        for c in range(3):
            lit = (f + 1 == lit_floor and c == 1)
            o.append(f'<rect x="{-210 + c * 150}" y="{fy - 70}" width="110" height="70" '
                     f'fill="{"#fff3b0" if lit else "#1d2633"}"/>')
        o.append(f'<text x="-300" y="{fy - 25}" {FONT} font-size="70" fill="#ffd166" text-anchor="end" '
                 f'opacity="{1 if f + 1 == lit_floor else 0}">9</text>')
    o.append(f'<circle cx="0" cy="{-60 - 8 * 105 - 35}" r="110" fill="#fff3b0" opacity=".25"/></g>')
    return "".join(o)


def floorboard(x, y, s=1.0, open_=0.0):
    """Wooden floor under the window; one board lifts to reveal a dark hollow."""
    o = [f'<g transform="translate({x},{y}) scale({s})">']
    for i in range(6):
        o.append(f'<rect x="-480" y="{-200 + i * 70}" width="960" height="66" fill="#a47148" stroke="#6f4518" stroke-width="4"/>')
    o.append('<rect x="-180" y="-60" width="360" height="66" fill="#1b1b1b"/>'
             f'<g transform="rotate({-35 * open_:.0f} -180 -60)"><rect x="-180" y="-60" width="360" height="66" '
             'fill="#bc8a5f" stroke="#6f4518" stroke-width="4"/></g></g>')
    return "".join(o)


def tin(x, y, s=1.0, open_=1.0, k=1.0):
    """Rusty biscuit tin, lid open, children's drawings sticking out."""
    o = [f'<g transform="translate({x},{y}) scale({s})" opacity="{k:.2f}">',
         '<rect x="-260" y="-120" width="520" height="240" rx="30" fill="#9c6644" stroke="#583101" stroke-width="10"/>',
         '<circle cx="-150" cy="40" r="30" fill="#bb3e03" opacity=".7"/><circle cx="140" cy="-20" r="22" fill="#bb3e03" opacity=".6"/>']
    if open_:
        for i, (dx, rot, col) in enumerate(((-150, -14, "#fff"), (0, 4, "#fefae0"), (150, 16, "#fff"))):
            o.append(f'<g transform="translate({dx},-150) rotate({rot})"><rect x="-90" y="-130" width="180" height="150" '
                     f'fill="{col}" stroke="#adb5bd" stroke-width="4"/>'
                     + ('<circle cx="40" cy="-90" r="24" fill="#ffd60a"/><path d="M-70 0 L-20 -70 L30 0 Z" fill="#ef476f"/>' if i == 0 else
                        '<path d="M-60 -10 L0 -90 L60 -10 Z" fill="#06d6a0"/><rect x="-10" y="-10" width="20" height="20" fill="#8d6e63"/>' if i == 1 else
                        '<circle cx="-30" cy="-60" r="26" fill="#118ab2"/><circle cx="30" cy="-60" r="26" fill="#ef476f"/>')
                     + '</g>')
        o.append(f'<g transform="translate(0,-130) rotate({-30 * open_:.0f} -260 0)"><rect x="-270" y="-40" width="540" height="40" '
                 'rx="16" fill="#7f5539" stroke="#583101" stroke-width="8"/></g>')
    o.append('</g>')
    return "".join(o)


def note(x, y, s=1.0, k=1.0, t=0.0, sign=False):
    """Child's note on squared paper, signed 'Carmen, 9 años'."""
    fy = 8 * math.sin(t * 2)
    o = [f'<g transform="translate({x},{y + fy:.0f}) rotate(-3) scale({s * (0.6 + 0.4 * k):.2f})" opacity="{k:.2f}">',
         '<rect x="-320" y="-260" width="640" height="520" fill="#fdfdfd" stroke="#adb5bd" stroke-width="6"/>']
    for i in range(1, 13):
        o.append(f'<line x1="-320" y1="{-260 + i * 40}" x2="320" y2="{-260 + i * 40}" stroke="#a2d2ff" stroke-width="2"/>')
    o.append(f'<text x="0" y="-150" {HAND} font-size="50" fill="#1d3557" text-anchor="middle">LAS LETRAS SALEN</text>'
             f'<text x="0" y="-80" {HAND} font-size="50" fill="#1d3557" text-anchor="middle">CUANDO HACE FRÍO</text>'
             f'<text x="0" y="-10" {HAND} font-size="50" fill="#1d3557" text-anchor="middle">(CON EL DEDO)</text>')
    if sign:
        o.append(f'<text x="250" y="180" {HAND} font-size="64" fill="{RED}" text-anchor="end">Carmen, 9 años</text>')
    o.append('</g>')
    return "".join(o)


def phone_call(x, y, s=1.0, k=1.0, t=0.0):
    """Phone screen with an active call to 'MAMÁ' and pulsing rings."""
    pr = (t * 1.2) % 1.0
    return (f'<g transform="translate({x},{y}) scale({s})" opacity="{k:.2f}">'
            f'<circle r="{200 + 160 * pr:.0f}" fill="none" stroke="#80ed99" stroke-width="10" opacity="{1 - pr:.2f}"/>'
            '<rect x="-160" y="-300" width="320" height="600" rx="44" fill="#212529" stroke="#495057" stroke-width="10"/>'
            '<rect x="-135" y="-260" width="270" height="520" rx="16" fill="#1b4332"/>'
            '<circle cx="0" cy="-120" r="70" fill="#ff8fab"/>'
            f'<text x="0" y="20" {FONT} font-size="64" fill="#fff" text-anchor="middle">MAMÁ</text>'
            f'<text x="0" y="90" {FONT} font-size="34" fill="#b7e4c7" text-anchor="middle">llamando…</text>'
            '<circle cx="0" cy="190" r="44" fill="#e63946"/></g>')


def photo(x, y, s=1.0, k=1.0, label="1994"):
    """Old polaroid photo of little Carmen at the same window."""
    return (f'<g transform="translate({x},{y}) rotate(6) scale({s})" opacity="{k:.2f}">'
            '<rect x="-220" y="-260" width="440" height="520" fill="#fdfdfd" stroke="#adb5bd" stroke-width="6"/>'
            '<rect x="-190" y="-230" width="380" height="380" fill="#ffe8d6"/>'
            '<rect x="-150" y="-200" width="300" height="220" fill="#cfd8dc" stroke="#fff" stroke-width="12"/>'
            f'<text x="0" y="-70" {HAND} font-size="60" fill="#0b132b" text-anchor="middle" opacity=".7">HOLA</text>'
            + carmen_kid(0, 60, 0.35, face="joy")
            + f'<text x="0" y="220" {HAND} font-size="44" fill="#495057" text-anchor="middle">{label}</text></g>')


# ---------------------------------------------------------------- backgrounds
def bg_city(seed=7):
    """Night city with stars; ground and a lamp."""
    random.seed(seed)
    o = ['<defs><linearGradient id="cityN" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#03071e"/>'
         '<stop offset="1" stop-color="#3a0ca3"/></linearGradient></defs>', '<rect width="1080" height="1920" fill="url(#cityN)"/>']
    for _ in range(70):
        o.append(f'<circle cx="{random.randint(0, 1080)}" cy="{random.randint(0, 900)}" r="{random.choice((2, 3))}" fill="#fff" opacity=".7"/>')
    for bx, bh in ((0, 520), (140, 380), (840, 460), (960, 600)):
        o.append(f'<rect x="{bx}" y="{1700 - bh}" width="140" height="{bh}" fill="#240046"/>')
    o.append('<rect x="0" y="1700" width="1080" height="220" fill="#10002b"/>')
    return "".join(o)


def bg_room():
    """Daniel's bare new room: moving boxes, pale wall, wooden floor."""
    return ('<rect width="1080" height="1920" fill="#cdb4db"/>'
            '<rect x="0" y="1380" width="1080" height="540" fill="#a47148"/>'
            '<rect x="40" y="1180" width="260" height="220" fill="#d4a373" stroke="#9c6644" stroke-width="8"/>'
            '<rect x="40" y="1270" width="260" height="20" fill="#e9c46a"/>'
            '<rect x="780" y="1220" width="240" height="180" fill="#d4a373" stroke="#9c6644" stroke-width="8"/>'
            '<rect x="780" y="1300" width="240" height="20" fill="#e9c46a"/>')


def bg_floor():
    return '<rect width="1080" height="1920" fill="#7f5539"/><rect x="0" y="0" width="1080" height="500" fill="#cdb4db"/>'


def bg_warm():
    return ('<rect width="1080" height="1920" fill="#3d2618"/>'
            '<circle cx="540" cy="1100" r="700" fill="#ff9f1c" opacity=".12"/>')


# ---------------------------------------------------------------- scenes
def s0(t, a, W, D):  # hook: 9th floor, messages on the window — big sign from frame 0
    return (building(540, 1840, 0.85, 9)
            + banner("PISO 9", 560, 200, GOLD)
            + banner("¿QUIÉN LE ESCRIBE?", 700, 80, "#fff"))


def s1(t, a, W, D):  # first cold morning: the fog shows HOLA
    th = wt(W, "hola", D * 0.75)
    k = ease((t - th) / 0.5) if t >= th else 0.0
    return (foggy_window(540, 1000, 0.8, "HOLA", k, 1.0, 200)
            + daniel(880, 1600, 0.5, flip=True, face="shock"))


def s2(t, a, W, D):  # he wipes it; next day ¿JUGAMOS?; then MIRA DEBAJO
    tj = wt(W, "jugamos", D * 0.4)
    tm = wt(W, "debajo", D * 0.8)
    word, size = ("", 150)
    if t >= tm:
        word, size = ("MIRA DEBAJO", 90)
    elif t >= tj:
        word, size = ("¿JUGAMOS?", 110)
    k = 1.0 if word else 0.0
    o = [foggy_window(540, 1000, 0.8, word, k, 1.0, size)]
    if not word:
        o.append(finger(540 + 160 * math.sin(t * 6), 1000, 0.8))
    if t >= tm:
        o.append(text_pop("↓", 540, 1620, ease((t - tm) / 0.3), size=200, fill=GOLD))
    return "".join(o)


def s3(t, a, W, D):  # loose floorboard, a rusty tin full of drawings
    tl = wt(W, "Dentro", D * 0.5)
    p = ease(t / 0.6)
    o = [floorboard(540, 1500, 1.0, p)]
    if t >= tl:
        o.append(tin(540, 1050, 1.1, 1.0, ease((t - tl) / 0.4)))
        o.append(text_pop("DIBUJOS", 540, 700, ease((t - tl) / 0.3), size=110, fill=GOLD))
    return "".join(o)


def s4(t, a, W, D):  # the note, signed Carmen, 9
    tc = wt(W, "Carmen", D * 0.75)
    return (note(540, 1080, 1.1, ease(t / 0.4), t, sign=t >= tc)
            + (text_pop("CARMEN, 9", 540, 650, ease((t - tc) / 0.25), size=120, fill=RED) if t >= tc else ""))


def s5(t, a, W, D):  # twist: Carmen is his mother's name
    tm = wt(W, "madre", D * 0.75)
    o = [daniel(300, 1560, 0.55, face="shock"), photo(760, 1150, 0.8, 1.0)]
    if t >= tm:
        o.append(banner("ES SU MADRE", 720, 130, RED))
    return "".join(o)


def s6(t, a, W, D):  # phone call: "that was my room… can you still see my letters?"
    tc = wt(W, "cuarto", D * 0.5)
    o = [phone_call(380, 1250, 0.85, 1.0, t), daniel(830, 1600, 0.45, flip=True, face="joy")]
    if t >= tc:
        o.append(text_pop("ERA SU CUARTO", 540, 680, ease((t - tc) / 0.3), size=100, fill=GOLD))
    return "".join(o)


def s7(t, a, W, D):  # loop: his own message on the foggy glass + question + follow
    k = ease(t / 0.6)
    return (foggy_window(540, 1150, 0.7, "HOLA, MAMÁ", k, 1.0, 90)
            + text_pop("¿QUÉ ESCRIBIRÍAS TÚ?", 540, 560, ease(t / 0.3), size=80, fill=GOLD)
            + text_pop("COMENTA", 540, 680, ease((t - 0.5) / 0.3), size=90, fill="#fff")
            + text_pop("CADA DÍA UNA HISTORIA", 540, 1830, ease((t - 1.0) / 0.3), size=64, fill=PINK))


SCENES = [
    dict(bg=bg_city(), fn=s0),
    dict(bg=bg_room(), fn=s1, h="El primer frío"),
    dict(bg=bg_room(), fn=s2, h="Cada mañana, otra"),
    dict(bg=bg_floor(), fn=s3, h="Una tabla suelta"),
    dict(bg=bg_warm(), fn=s4, h="La nota"),
    dict(bg=bg_warm(), fn=s5),
    dict(bg=bg_room(), fn=s6, h="La llamada"),
    dict(bg=bg_room(), fn=s7),
]

META = dict(
    title="Vive en un 9º piso… y le escriben en la ventana",
    thumb="PISO 9",
    description="Daniel se muda a un noveno piso. Nadie puede llegar a su ventana… pero cada mañana, cuando el cristal "
                "se empaña, aparece un mensaje nuevo: «HOLA», «¿JUGAMOS?», «MIRA DEBAJO». Lo que encuentra bajo la "
                "ventana lo cambia todo. Historia completa de misterio con giro final, en un solo vídeo. Ficción "
                "original. #shorts #misterio #historias #giroinesperado",
    tags=["historia completa", "misterio", "historias", "historia con giro final", "giro inesperado", "ventana",
          "mensajes en la ventana", "noveno piso", "historia de misterio", "historias cortas", "suspense",
          "historia emotiva", "madre", "ficción", "shorts"],
    pinned="¿Qué mensaje dejarías tú en el cristal para el próximo que viva en tu casa? Te leo en comentarios. "
           "Sígueme: cada día una historia nueva.",
    related="Perdieron el tren… y subieron a uno de 1975 (historia completa, 0025-ultimo-tren-final)",
    made_for_kids=False,
)

facts = [
    ("Ficción original: personajes inventados (Daniel, Carmen); sin personas ni casos reales", "—",
     "no requiere verificación de datos"),
    ("Las marcas de grasa de un dedo en un cristal se hacen visibles cuando se empaña (vaho)", "fenómeno físico común",
     "solo como base verosímil de la ficción"),
]
