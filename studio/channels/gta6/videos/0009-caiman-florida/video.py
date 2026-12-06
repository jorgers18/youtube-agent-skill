"""EASTER EGG #9 — El caimán que entra en una tienda en el primer tráiler de GTA 6 (5-12-2023): la prensa y los fans
lo relacionaron con vídeos virales reales de Florida ("Florida Man"). Rockstar NO lo ha confirmado: se dice en voz.

Own art only: a generic cartoon alligator, a generic convenience store with automatic doors seen from a "security
camera" (our own REC overlay), a generic phone with "likes". The narrators are the channel's generic hosts (same as
0007-0008); no game character is drawn. No logos, no screenshots, no real people.
"""
import math
from art import person, car, bg_neon_city, bg_beach_sunset
from core import ease, wt

TAG = "EASTER EGG"

LINES = [
    # Fonética: "Ge te a seis" = GTA 6. "Florida Man" se lee "Flórida Man". En pantalla y META, bien escrito.
    "¡En el primer tráiler de Ge te a seis hay un caimán que entra solo en una tienda!",
    "Sale en una cámara de seguridad: las puertas automáticas se abren y el bicho pasa tan tranquilo.",
    "Los fans y la prensa lo vieron enseguida: parece un guiño a vídeos virales reales de Flórida.",
    "Allí hay casos de caimanes en tiendas y piscinas, y el tráiler está lleno de clips de ese estilo.",
    "Ojo: lo descubrieron los fans. Rockstar no ha confirmado qué vídeo exacto inspiró la escena.",
    "¿Qué otro guiño has visto tú? Cuéntamelo en comentarios. ¡Sígueme para más de Leonida!",
]

GUY = dict(skin="tan", hair="short", haircol="#111", shirt="#4df3ff", pants="#1d3557", cap="#ff4fd8")
GIRL = dict(skin="dark", hair="curly", haircol="#1b1b1b", shirt="#ffd60a", pants="#3a0ca3", glasses=True)
PINK, CYAN, GOLD, RED, GREEN = "#ff4fd8", "#4df3ff", "#ffd60a", "#e63946", "#2dc653"
FONT = 'font-family="DejaVu Sans" font-weight="bold"'


def gator(x, y, s, t=0.0, flip=False, mouth=0.0):
    """Generic cartoon alligator, side view, walking (legs and tail swing)."""
    if s <= 0:
        return ""
    sw = 14 * math.sin(t * 8)
    tail = 12 * math.sin(t * 5)
    jaw = 6 + 30 * mouth
    legs = "".join(f'<rect x="{lx - 18}" y="20" width="36" height="{70 + (sw if i % 2 else -sw):.0f}" rx="16" fill="#2d6a4f"/>'
                   for i, lx in enumerate((-150, -80, 90, 160)))
    scutes = "".join(f'<path d="M{-200 + i * 50} -58 l20 -26 l20 26 Z" fill="#1b4332"/>' for i in range(9))
    return (f'<g transform="translate({x},{y}) scale({-s if flip else s},{s})">'
            f'<ellipse cx="0" cy="110" rx="300" ry="20" fill="rgba(0,0,0,.3)"/>{legs}'
            f'<g transform="rotate({tail:.1f} -230 0)"><path d="M-230 -50 Q-420 -40 -520 30 Q-400 10 -230 40 Z" fill="#40916c"/></g>'
            f'<rect x="-240" y="-60" width="460" height="110" rx="55" fill="#40916c"/>{scutes}'
            f'<rect x="-200" y="10" width="380" height="30" rx="15" fill="#b7e4c7"/>'
            f'<path d="M200 -50 L400 -30 Q420 -12 400 -6 L210 -2 Z" fill="#52b788"/>'
            f'<g transform="rotate({jaw:.1f} 210 0)"><path d="M210 0 L395 4 Q410 20 390 26 L210 40 Z" fill="#40916c"/></g>'
            + "".join(f'<path d="M{260 + i * 32} -4 l10 16 l10 -16 Z" fill="#fff"/>' for i in range(4))
            + f'<circle cx="240" cy="-62" r="26" fill="#fff"/><circle cx="248" cy="-62" r="12" fill="#111"/></g>')


def store(x, y, s, door=0.0):
    """Generic convenience store front with automatic sliding doors (door 0 = closed, 1 = open)."""
    d = 150 * door
    return (f'<g transform="translate({x},{y}) scale({s:.2f})">'
            f'<rect x="-480" y="-420" width="960" height="620" fill="#e9ecef"/>'
            f'<rect x="-480" y="-420" width="960" height="120" fill="{RED}"/>'
            f'<text y="-340" {FONT} font-size="74" text-anchor="middle" fill="#fff">24 H · TIENDA</text>'
            f'<rect x="-300" y="-250" width="600" height="450" fill="#1b263b"/>'
            f'<rect x="{-300 - d:.0f}" y="-250" width="300" height="450" fill="#a8dadc" opacity=".75" stroke="#adb5bd" stroke-width="10"/>'
            f'<rect x="{0 + d:.0f}" y="-250" width="300" height="450" fill="#a8dadc" opacity=".75" stroke="#adb5bd" stroke-width="10"/>'
            f'<rect x="-460" y="-230" width="140" height="200" fill="#ffd166"/><rect x="320" y="-230" width="140" height="200" fill="#06d6a0"/>'
            f'</g>')


def rec(t):
    """Our own 'security camera' overlay."""
    on = 1 if (t * 2) % 2 < 1.3 else 0
    return (f'<rect x="60" y="560" width="960" height="960" fill="none" stroke="#fff" stroke-width="6" stroke-dasharray="60 900"/>'
            f'<circle cx="130" cy="630" r="22" fill="{RED}" opacity="{on}"/>'
            f'<text x="170" y="648" {FONT} font-size="50" fill="#fff">REC</text>'
            f'<text x="1000" y="648" {FONT} font-size="44" text-anchor="end" fill="#fff">CAM 02 · 03:14</text>')


def phone(x, y, s, inner="", likes=""):
    if s <= 0:
        return ""
    return (f'<g transform="translate({x},{y}) scale({s:.2f})">'
            f'<rect x="-200" y="-360" width="400" height="720" rx="50" fill="#111" stroke="{CYAN}" stroke-width="10"/>'
            f'<rect x="-170" y="-310" width="340" height="560" rx="20" fill="#0b2545"/>{inner}'
            f'<text y="320" {FONT} font-size="48" text-anchor="middle" fill="{PINK}">{likes}</text></g>')


def s0(t, a, W, D):  # hook: gator walks across the neon street towards the hosts, who jump
    gx = 1500 - 1000 * ease(t / (D * 0.8))
    j = ease((t - wt(W, "caimán", D * 0.5)) / 0.3)
    return (gator(gx, 1380, 0.75, t, flip=True, mouth=abs(math.sin(t * 3)))
            + person(250, 1720 - 60 * j * abs(math.sin(t * 9)), 0.42, face="shock" if j > 0.3 else "smile",
                     mouth=a if a > 0.05 else None, **GUY)
            + person(830, 1720, 0.42, flip=True, face="shock" if j > 0.3 else "smile", **GIRL))


def s1(t, a, W, D):  # security cam: doors open, gator strolls in
    o = ease((t - wt(W, "puertas", D * 0.4)) / 0.5)
    g = ease((t - wt(W, "bicho", D * 0.6)) / (D * 0.35))
    return (store(540, 1080, 1.0, o) + gator(1300 - 760 * g, 1200, 0.55, t, flip=True) + rec(t)
            + person(900, 1760, 0.38, flip=True, mouth=a if a > 0.05 else None, **GIRL))


def s2(t, a, W, D):  # fans: phone with the clip, hearts pop
    k = ease(t / 0.4)
    h = ease((t - wt(W, "virales", D * 0.6)) / 0.4)
    inner = gator(0, 0, 0.3, t, flip=True)
    hearts = "".join(f'<text x="{x}" y="{y - 120 * ((t * 0.6 + i * 0.3) % 1):.0f}" font-size="70" fill="{PINK}" '
                     f'opacity="{h * (1 - (t * 0.6 + i * 0.3) % 1):.2f}">♥</text>'
                     for i, (x, y) in enumerate(((760, 1100), (840, 1250), (700, 1350), (880, 1000))))
    return (phone(470, 1080, 1.0 * k, inner, "VIRAL" if h > 0.5 else "") + hearts
            + person(200, 1740, 0.38, mouth=a if a > 0.05 else None, **GUY))


def s3(t, a, W, D):  # Florida: store + pool with gator floating, palm, map pin
    k = ease(t / 0.4)
    p = ease((t - wt(W, "piscinas", D * 0.45)) / 0.4)
    pool = (f'<g transform="translate(540,1400) scale({p:.2f})"><ellipse rx="380" ry="130" fill="#48cae4" stroke="#fff" stroke-width="12"/>'
            f'<path d="M-200 -10 q40 -20 80 0 t80 0" stroke="#caf0f8" stroke-width="8" fill="none"/></g>') if p > 0 else ""
    return (store(540, 860, 0.55 * k, 0.6)
            + gator(560, 760, 0.25 * k, t, flip=True)
            + pool + gator(560 + 40 * math.sin(t), 1390, 0.35 * p, t * 0.2)
            + person(910, 1760, 0.38, flip=True, mouth=a if a > 0.05 else None, **GIRL))


def s4(t, a, W, D):  # warning: big "?" badge, "fans" vs "no confirmado"
    k = ease(t / 0.4)
    c = ease((t - wt(W, "confirmado", D * 0.5)) / 0.4)
    badge = (f'<g transform="translate(540,1000) scale({k:.2f})">'
             f'<circle r="230" fill="#14002b" stroke="{GOLD}" stroke-width="16"/>'
             f'<text y="90" {FONT} font-size="280" text-anchor="middle" fill="{GOLD}">?</text></g>')
    stamp = (f'<g transform="translate(540,1330) rotate(-8) scale({c:.2f})">'
             f'<rect x="-400" y="-70" width="800" height="140" rx="20" fill="none" stroke="{RED}" stroke-width="12"/>'
             f'<text y="28" {FONT} font-size="70" text-anchor="middle" fill="{RED}">SIN CONFIRMAR</text></g>') if c > 0 else ""
    return (badge + stamp
            + person(250, 1740, 0.4, face="smile", mouth=a if a > 0.05 else None, **GUY)
            + person(830, 1740, 0.4, flip=True, face="smile", **GIRL))


def s5(t, a, W, D):  # beach CTA: car drives by, gator sunbathes, hosts wave
    return (car(-300 + 1680 * ((t * 0.25) % 1), 1830, 0.55, color=PINK, wheel_rot=-t * 600)
            + gator(540, 1380, 0.45, t * 0.3, mouth=0.5 + 0.5 * math.sin(t * 2))
            + person(220, 1600, 0.6, hands=((-170, -60), (170, -60)), **GUY)
            + person(860, 1600, 0.6, flip=True, face="joy", mouth=a if a > 0.05 else None,
                     hands=((-150, 240), (170 + 20 * math.sin(t * 12), -120)), **GIRL))


SCENES = [
    dict(bg=bg_neon_city(29), fn=s0, big="🐊", h="El caimán del tráiler", sub="Easter egg de GTA 6"),
    dict(bg='<rect width="1080" height="1920" fill="#22223b"/>', fn=s1, h="Cámara de seguridad", sub="Entra él solo"),
    dict(bg='<rect width="1080" height="1920" fill="#1a0533"/>', fn=s2, h="Lo vieron los fans", sub="Guiño a vídeos virales"),
    dict(bg='<rect width="1080" height="1920" fill="#0b2545"/>', fn=s3, h="Puro Florida Man", sub="Tiendas, piscinas…"),
    dict(bg='<rect width="1080" height="1920" fill="#2b0a3d"/>', fn=s4, h="Ojo: no confirmado", sub="Rockstar no lo ha dicho"),
    dict(bg=bg_beach_sunset(), fn=s5, h="¿Qué guiño has visto?", sub="Sígueme: más de Leonida"),
]

META = dict(
    title="El caimán escondido en el tráiler de GTA 6 #shorts",
    thumb="¿UN CAIMÁN?",
    description="En el primer tráiler de Grand Theft Auto VI (diciembre de 2023) hay un plano de cámara de seguridad "
                "en el que un caimán entra solo en una tienda. Los fans y la prensa lo relacionaron enseguida con los "
                "vídeos virales reales de Florida, el famoso \"Florida Man\": caimanes en tiendas, en piscinas... "
                "Ojo: lo descubrieron los fans; Rockstar Games no ha confirmado qué caso exacto inspiró la escena. "
                "¿Qué otro guiño has visto tú? Arte propio, sin capturas ni personajes del juego. "
                "#gta6 #gtavi #eastereggs #floridaman #leonida",
    tags=["GTA 6", "GTA VI", "GTA 6 easter egg", "easter eggs GTA 6", "GTA 6 caimán", "GTA 6 tráiler",
          "Florida Man GTA 6", "secretos GTA 6", "Leonida", "Vice City", "GTA 6 curiosidades"],
    made_for_kids=False,
)

facts = [
    ("Primer tráiler de GTA 6 (05-12-2023): plano estilo cámara de seguridad de un caimán entrando por las puertas "
     "automáticas de una tienda",
     "Kotaku, 'GTA 6 Florida Man real life references' (kotaku.com/grand-theft-auto-6-gta-florida-man-real-life-"
     "references-1851077498, diapositiva 'An alligator strolls into a shop') y SVG (svg.com/1462690/gta-6-trailer-"
     "inspired-by-real-florida-man-events)",
     "consultado 2026-12-06 por resúmenes de búsqueda (kotaku.com no accesible desde la red del estudio)"),
    ("La prensa y los fans relacionan varias escenas del tráiler con sucesos virales reales de Florida (caimanes en "
     "tiendas y en piscinas); Rockstar no lo ha confirmado",
     "Kotaku (misma pieza), SVG, Gamepressure ('GTA 6 vs. Reality', gamepressure.com/newsroom/gta-6-vs-reality-"
     "trailer-brought-numerous-florida-vibes/z2652e), PC Gamer (pcgamer.com/uk/gta-6-reactions), Sportskeeda",
     "consultado 2026-12-06 por resúmenes de búsqueda"),
    ("NO usados: qué caso real exacto lo inspiró (las fuentes no coinciden: Wawa de Lakewood Ranch 2018, Jacksonville "
     "o un Walmart), el 'Florida Joker' (persona real), estado de lanzamiento/ventas del juego",
     "prensa", "descartado"),
]
