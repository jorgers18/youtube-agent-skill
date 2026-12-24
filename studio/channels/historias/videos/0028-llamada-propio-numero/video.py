"""HISTORIA COMPLETA — "La llamada de su propio número". Ficción original de un solo Short, con giro final y sin
continuación (CRECIMIENTO.md §12, idea H9 de ideas.md).

A Marta la llaman desde su número antiguo, el que tenía a los quince años. Contesta: nadie habla, solo se oye una
cocina y una tele. Devuelve la llamada y responde su propia voz de adolescente: «Hola, soy Marta, deja tu mensaje».
Giro: su madre guardó el móvil viejo en un cajón y sigue pagando la línea; cuando la echa de menos, lo enciende para oír sus audios; esta vez le dio sin querer a «llamar» al
número nuevo de Marta (por eso la llamada salía de su número antiguo, y al devolverla saltó el buzón). Marta compra un billete para volver a casa esa noche.
Humano, sin nada sobrenatural ni violento.

Ganchos candidatos:
  1. "La llamaron desde su propio número… el que tenía a los quince años."  <- elegido (imposible, 12 palabras)
  2. "Su móvil sonó. En la pantalla ponía su propio nombre."
  3. "Devolvió una llamada perdida… y le contestó su propia voz."
Bucle: acaba con el móvil viejo iluminado en el cajón; empieza con la pantalla que muestra el mismo número.
Cartel desde el fotograma 0 (sin fundido): "SU NÚMERO" + "¿QUIÉN LLAMA?".

Dibujos nuevos: Marta, móvil moderno con llamada entrante "MARTA (YO)", ondas de audio, cocina con tele de fondo,
móvil viejo de tapa en un cajón, madre (Pilar) con delantal, billete de tren.
"""
import math
import random
from art import person
from core import ease, wt

TAG = "HISTORIA COMPLETA"

LINES = [
    "La llamaron desde su propio número… el que tenía a los quince años.",
    "En la pantalla, Marta vio su nombre. Contestó. Nadie hablaba. Solo una cocina… y una tele.",
    "Devolvió la llamada. Y respondió una voz que conocía muy bien: la suya.",
    "Hola, soy Marta, deja tu mensaje. Su buzón de cuando era adolescente. Esa línea tenía que estar muerta.",
    "Llamó a su madre. Silencio. Y luego: guardé tu móvil viejo en el cajón. Sigo pagando la línea.",
    "Cuando te echo de menos, lo enciendo para oír tus audios. Hoy le di sin querer a llamarte.",
    "Marta compró un billete esa misma noche.",
    "¿Qué voz guardarías tú para siempre? Comenta. Sígueme: cada día una historia nueva.",
]

RED, GOLD, CYAN, PINK, GREEN = "#e63946", "#ffd166", "#4cc9f0", "#f72585", "#80ed99"
FONT = 'font-family="DejaVu Sans" font-weight="bold"'
HAND = 'font-family="DejaVu Sans" font-weight="bold" font-style="italic"'
MARTA = dict(skin="light", hair="slick", haircol="#1b1b1b", shirt="#7209b7", pants="#22223b", shoes="#111")
PILAR = dict(skin="light", hair="curly", haircol="#adb5bd", shirt="#2a9d8f", pants="#3d405b", shoes="#111")


# ---------------------------------------------------------------- characters
def marta(x, y, s=1.0, flip=False, **kw):
    """Marta (≈24): black hair with a ponytail, purple hoodie."""
    tr = f'translate({x},{y}) scale({-s if flip else s},{s})'
    tail = (f'<g transform="{tr}"><path d="M100 -170 Q190 -150 170 -40 Q150 -110 95 -130 Z" fill="#1b1b1b"/>'
            f'<circle cx="105" cy="-160" r="16" fill="{PINK}"/></g>')
    return person(x, y, s, flip=flip, **{**MARTA, **kw}) + tail


def pilar(x, y, s=1.0, flip=False, **kw):
    """Pilar, her mother (≈60): grey curly hair, teal jumper, yellow apron."""
    tr = f'translate({x},{y}) scale({-s if flip else s},{s})'
    apron = (f'<g transform="{tr}"><path d="M-70 20 L70 20 L90 260 L-90 260 Z" fill="{GOLD}" stroke="#111" '
             'stroke-width="5"/><rect x="-40" y="120" width="80" height="50" rx="8" fill="#f4a261"/></g>')
    return person(x, y, s, flip=flip, **{**PILAR, **kw}) + apron


# ---------------------------------------------------------------- props
def text_pop(txt, x, y, k, size=120, fill=PINK):
    return (f'<g transform="translate({x},{y}) scale({0.6 + 0.4 * k:.2f})" opacity="{k:.2f}">'
            f'<text x="0" y="0" {FONT} font-size="{size}" fill="{fill}" stroke="#111" stroke-width="9" '
            f'paint-order="stroke" text-anchor="middle">{txt}</text></g>')


def banner(txt, y, size=150, fill=GOLD):
    """Static big sign (no fade): readable from frame 0."""
    return (f'<text x="540" y="{y}" {FONT} font-size="{size}" fill="{fill}" stroke="#111" stroke-width="12" '
            f'paint-order="stroke" text-anchor="middle">{txt}</text>')


def phone(x, y, s=1.0, t=0.0, name="MARTA (YO)", sub="llamada entrante", ring=True, col="#1b4332"):
    """Modern phone with an incoming call and pulsing rings."""
    pr = (t * 1.2) % 1.0
    o = [f'<g transform="translate({x},{y}) scale({s}) rotate({4 * math.sin(t * 30) if ring else 0:.1f})">']
    if ring:
        o.append(f'<circle r="{220 + 170 * pr:.0f}" fill="none" stroke="{GREEN}" stroke-width="10" opacity="{1 - pr:.2f}"/>')
    o.append('<rect x="-170" y="-320" width="340" height="640" rx="46" fill="#212529" stroke="#495057" stroke-width="10"/>'
             f'<rect x="-145" y="-280" width="290" height="560" rx="18" fill="{col}"/>'
             '<circle cx="0" cy="-140" r="72" fill="#c77dff"/>'
             f'<text x="0" y="0" {FONT} font-size="50" fill="#fff" text-anchor="middle">{name}</text>'
             f'<text x="0" y="60" {FONT} font-size="30" fill="#d8f3dc" text-anchor="middle">{sub}</text>'
             '<circle cx="-70" cy="200" r="42" fill="#e63946"/><circle cx="70" cy="200" r="42" fill="#2dc653"/></g>')
    return "".join(o)


def wave(x, y, t, col=CYAN, w=700, k=1.0):
    """Audio waveform bars."""
    o = [f'<g transform="translate({x},{y})" opacity="{k:.2f}">']
    n = 28
    for i in range(n):
        h = 20 + 120 * abs(math.sin(t * 6 + i * 0.7)) * (0.4 + 0.6 * math.sin(math.pi * i / (n - 1)))
        bx = -w / 2 + i * w / (n - 1)
        o.append(f'<rect x="{bx - 9:.0f}" y="{-h / 2:.0f}" width="18" height="{h:.0f}" rx="9" fill="{col}"/>')
    o.append('</g>')
    return "".join(o)


def kitchen_tv(x, y, s=1.0, t=0.0):
    """Blurry kitchen with a small flickering TV (what she hears on the line)."""
    fl = 0.6 + 0.4 * abs(math.sin(t * 7))
    return (f'<g transform="translate({x},{y}) scale({s})" opacity=".9">'
            '<rect x="-420" y="0" width="840" height="200" fill="#bc6c25"/>'
            '<rect x="-420" y="-40" width="840" height="40" fill="#dda15e"/>'
            '<rect x="-380" y="-320" width="200" height="160" fill="#e9edc9" stroke="#606c38" stroke-width="6"/>'
            '<rect x="120" y="-300" width="260" height="190" rx="14" fill="#333" stroke="#111" stroke-width="6"/>'
            f'<rect x="138" y="-284" width="224" height="158" rx="8" fill="#4cc9f0" opacity="{fl:.2f}"/>'
            '<path d="M-60 -40 L-60 -140 Q-60 -170 -20 -170 L40 -170 Q60 -170 60 -140 L60 -40 Z" fill="#adb5bd" stroke="#111" stroke-width="5"/>'
            f'<path d="M-20 -190 q10 -30 0 -60 M20 -190 q10 -30 0 -60" stroke="#fff" stroke-width="6" fill="none" opacity="{fl:.2f}"/></g>')


def flip_phone(x, y, s=1.0, t=0.0, lit=True):
    """Old flip phone (2010-ish), stickers, small glowing screen."""
    g = 0.7 + 0.3 * math.sin(t * 4)
    return (f'<g transform="translate({x},{y}) scale({s})">'
            '<rect x="-110" y="-260" width="220" height="250" rx="30" fill="#f72585" stroke="#111" stroke-width="8"/>'
            f'<rect x="-80" y="-230" width="160" height="180" rx="10" fill="{"#a9def9" if lit else "#222"}" opacity="{g if lit else 1:.2f}"/>'
            f'<text x="0" y="-130" {FONT} font-size="30" fill="#1d3557" text-anchor="middle">{"MARTA" if lit else ""}</text>'
            '<rect x="-110" y="0" width="220" height="260" rx="30" fill="#f72585" stroke="#111" stroke-width="8"/>'
            + "".join(f'<rect x="{-75 + c * 55}" y="{40 + r * 50}" width="40" height="34" rx="8" fill="#ffc8dd"/>'
                      for r in range(4) for c in range(3))
            + '<circle cx="70" cy="-200" r="20" fill="#ffd166"/><path d="M-90 -40 L-60 -60 L-50 -30 Z" fill="#80ed99"/></g>')


def drawer(x, y, s=1.0, open_=1.0):
    """Kitchen drawer pulled open (seen from above-front)."""
    d = 160 * open_
    return (f'<g transform="translate({x},{y}) scale({s})">'
            '<rect x="-460" y="-300" width="920" height="600" fill="#99582a" stroke="#582f0e" stroke-width="10"/>'
            f'<rect x="-420" y="{-260 + d:.0f}" width="840" height="420" fill="#6f4518" stroke="#432818" stroke-width="10"/>'
            f'<rect x="-400" y="{-240 + d:.0f}" width="800" height="300" fill="#3a2410"/>'
            f'<rect x="-80" y="{140 + d:.0f}" width="160" height="30" rx="14" fill="#adb5bd"/></g>')


def ticket(x, y, s=1.0, k=1.0):
    return (f'<g transform="translate({x},{y}) rotate(-5) scale({s * (0.6 + 0.4 * k):.2f})" opacity="{k:.2f}">'
            '<rect x="-330" y="-150" width="660" height="300" rx="24" fill="#fefae0" stroke="#111" stroke-width="8"/>'
            '<rect x="-330" y="-150" width="660" height="80" rx="24" fill="#e63946"/>'
            f'<text x="0" y="-95" {FONT} font-size="48" fill="#fff" text-anchor="middle">BILLETE</text>'
            f'<text x="0" y="20" {FONT} font-size="64" fill="#1d3557" text-anchor="middle">→ CASA</text>'
            f'<text x="0" y="100" {FONT} font-size="40" fill="#6c757d" text-anchor="middle">IDA · ESTA NOCHE</text>'
            '<line x1="180" y1="-70" x2="180" y2="150" stroke="#adb5bd" stroke-width="6" stroke-dasharray="14 12"/></g>')


# ---------------------------------------------------------------- backgrounds
def bg_night():
    random.seed(21)
    o = ['<defs><linearGradient id="nB" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#03071e"/>'
         '<stop offset="1" stop-color="#3c096c"/></linearGradient></defs>', '<rect width="1080" height="1920" fill="url(#nB)"/>']
    for _ in range(60):
        o.append(f'<circle cx="{random.randint(0, 1080)}" cy="{random.randint(0, 1920)}" r="{random.choice((2, 3))}" '
                 'fill="#fff" opacity=".5"/>')
    return "".join(o)


def bg_flat():
    """Marta's small rented room: dark wall, window with city, desk lamp."""
    return ('<rect width="1080" height="1920" fill="#2b2d42"/>'
            '<rect x="620" y="300" width="360" height="460" fill="#14213d" stroke="#8d99ae" stroke-width="16"/>'
            '<rect x="660" y="560" width="60" height="200" fill="#3d405b"/><rect x="760" y="480" width="80" height="280" fill="#3d405b"/>'
            '<rect x="0" y="1500" width="1080" height="420" fill="#4a4e69"/>')


def bg_kitchen():
    return ('<rect width="1080" height="1920" fill="#fefae0"/>'
            '<rect x="0" y="0" width="1080" height="1920" fill="#ff9f1c" opacity=".08"/>'
            '<rect x="0" y="1500" width="1080" height="420" fill="#bc6c25"/>'
            + "".join(f'<rect x="{i * 120}" y="1000" width="118" height="118" fill="none" stroke="#e9c46a" stroke-width="3"/>'
                      for i in range(9)))


def bg_warm():
    return ('<rect width="1080" height="1920" fill="#3d2618"/>'
            '<circle cx="540" cy="1100" r="700" fill="#ff9f1c" opacity=".12"/>')


# ---------------------------------------------------------------- scenes
def s0(t, a, W, D):  # hook: her own number calling — big sign from frame 0
    return (phone(540, 1250, 1.1, t) + banner("SU NÚMERO", 560, 150, GOLD)
            + banner("¿QUIÉN LLAMA?", 700, 90, "#fff"))


def s1(t, a, W, D):  # she answers: silence, a kitchen, a TV
    ta = wt(W, "Contestó", D * 0.35)
    tk = wt(W, "cocina", D * 0.7)
    o = [marta(260, 1600, 0.5, face="shock")]
    if t < ta:
        o.append(phone(720, 1150, 0.75, t))
    else:
        o.append(phone(720, 1150, 0.75, t, sub="00:0" + str(min(9, int(t - ta))), ring=False))
        o.append(text_pop("SILENCIO", 540, 560, ease((t - ta) / 0.3), size=110, fill="#fff"))
    if t >= tk:
        o.append(kitchen_tv(540, 1780, 0.55, t))
    return "".join(o)


def s2(t, a, W, D):  # she calls back... and her own voice answers
    ts = wt(W, "suya", D * 0.8)
    o = [phone(540, 1150, 0.9, t, name="MARTA (YO)", sub="llamando…", ring=True, col="#3c096c")]
    if t >= ts:
        o.append(banner("SU PROPIA VOZ", 560, 120, RED))
        o.append(wave(540, 1680, t, PINK))
    return "".join(o)


def s3(t, a, W, D):  # the teenage voicemail greeting
    tm = wt(W, "muerta", D * 0.85)
    o = [wave(540, 1000, t, PINK, 800),
         text_pop("«HOLA, SOY MARTA…»", 540, 700, ease(t / 0.3), size=84, fill="#fff"),
         text_pop("BUZÓN DE VOZ · 15 AÑOS", 540, 1300, ease((t - 0.8) / 0.3), size=60, fill=CYAN)]
    if t >= tm:
        o.append(text_pop("¿LÍNEA MUERTA?", 540, 1550, ease((t - tm) / 0.3), size=110, fill=GOLD))
    return "".join(o)


def s4(t, a, W, D):  # twist: the drawer, the old phone, the mother still pays
    tc = wt(W, "cajón", D * 0.5)
    tp = wt(W, "pagando", D * 0.85)
    o = [pilar(220, 1550, 0.45, face="sad")]
    p = ease((t - tc) / 0.5) if t >= tc else 0.0
    o.append(drawer(640, 1250, 0.75, p))
    if t >= tc:
        o.append(flip_phone(640, 1260 + 120 * p, 0.6 * (0.7 + 0.3 * p), t, lit=True))
        o.append(banner("SU MÓVIL VIEJO", 560, 110, RED))
    if t >= tp:
        o.append(text_pop("SIGUE PAGANDO", 540, 720, ease((t - tp) / 0.3), size=90, fill=GOLD))
    return "".join(o)


def s5(t, a, W, D):  # "when I miss you, I call to hear your voice"
    tv = wt(W, "voz", D * 0.5)
    o = [pilar(320, 1580, 0.5, face="joy"), flip_phone(780, 1250, 0.7, t, lit=True)]
    if t >= tv:
        o.append(wave(540, 820, t, PINK, 640, ease((t - tv) / 0.3)))
        o.append(text_pop("PARA OÍR SU VOZ", 540, 620, ease((t - tv) / 0.3), size=90, fill=GOLD))
    return "".join(o)


def s6(t, a, W, D):  # Marta buys a ticket home that same night
    return ticket(540, 1050, 1.1, ease(t / 0.4)) + marta(540, 1700, 0.35, face="joy")


def s7(t, a, W, D):  # loop: old phone glowing in the drawer + question + follow
    return (drawer(540, 1250, 0.8, 1.0) + flip_phone(540, 1380, 0.6, t)
            + text_pop("¿QUÉ VOZ GUARDARÍAS?", 540, 560, ease(t / 0.3), size=80, fill=GOLD)
            + text_pop("COMENTA", 540, 680, ease((t - 0.5) / 0.3), size=90, fill="#fff")
            + text_pop("CADA DÍA UNA HISTORIA", 540, 1830, ease((t - 1.0) / 0.3), size=64, fill=PINK))


SCENES = [
    dict(bg=bg_night(), fn=s0),
    dict(bg=bg_flat(), fn=s1, h="Contestó"),
    dict(bg=bg_night(), fn=s2, h="Devolvió la llamada"),
    dict(bg=bg_night(), fn=s3, h="El buzón"),
    dict(bg=bg_kitchen(), fn=s4, h="Su madre"),
    dict(bg=bg_kitchen(), fn=s5),
    dict(bg=bg_warm(), fn=s6, h="Esa noche"),
    dict(bg=bg_kitchen(), fn=s7),
]

META = dict(
    title="La llamaron desde su propio número",
    thumb="SU NÚMERO",
    description="A Marta la llaman desde su propio número: el que tenía a los quince años. Contesta y nadie habla. "
                "Devuelve la llamada… y le responde su propia voz. Lo que hay detrás lo cambia todo. Historia completa "
                "de misterio con giro final, en un solo vídeo. Ficción original. #shorts #misterio #historias "
                "#giroinesperado",
    tags=["historia completa", "misterio", "historias", "historia con giro final", "giro inesperado", "llamada",
          "propio número", "buzón de voz", "historia de misterio", "historias cortas", "historia emotiva", "madre",
          "suspense", "ficción", "shorts"],
    pinned="¿Qué voz guardarías tú para siempre? Te leo en comentarios. Sígueme: cada día una historia nueva.",
    related="Nieva cada noche… y su coche amanece sin nieve (historia completa, 0027-coche-sin-nieve)",
    made_for_kids=False,
)

facts = [
    ("Ficción original: personajes inventados (Marta, Pilar); sin personas ni casos reales", "—",
     "no requiere verificación de datos"),
]
