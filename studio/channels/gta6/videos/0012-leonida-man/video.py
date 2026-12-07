"""EASTER EGG #12 — El "Leonida Man" del tráiler 1. En el primer tráiler de GTA 6 (05-12-2023), hacia el 1:07, un
telediario lleva un rótulo de noticias que dice "Leonida man sucked up in waterspout demands the city buy him a new
suit" (un hombre de Leonida absorbido por una tromba marina exige que la ciudad le compre un traje nuevo). Los fans y la
prensa (Kotaku, GamesRadar) lo leyeron como guiño al meme "Florida Man". Rockstar no lo ha explicado: se dice en voz que
lo vieron los fans y que es la lectura de la prensa.

Own art only: a generic TV with our own news set and a scrolling ticker written by us (in Spanish), a generic phone
with a pause icon, our own drawn waterspout over the sea with a tiny generic man, a torn-shirt generic man pointing
at a suit on a hanger, and two badges "FLORIDA MAN" -> "LEONIDA MAN". The narrators are the channel's generic hosts
(same as 0007-0011). No game character, logo or screenshot; no real people.
"""
import math
from art import person, car, bg_neon_city, bg_beach_sunset
from core import ease, wt

TAG = "EASTER EGG"

LINES = [
    # Fonética: "Ge te a seis" = GTA 6; "Flórida Man" = Florida Man. En pantalla y META, bien escrito.
    "¡En el primer tráiler de Ge te a seis hay una noticia que casi nadie llegó a leer!",
    "Pasado el primer minuto sale un telediario, y abajo corre un rótulo con titulares.",
    "Los fans pausaron el vídeo y leyeron esto: un hombre de Leonida, absorbido por una tromba marina...",
    "...exige que la ciudad le pague un traje nuevo. ¡Sobrevive, y lo que le preocupa es el traje!",
    "La prensa lo ve como un guiño al meme del «Flórida Man», los titulares más locos de Florida.",
    "¿Qué titular loco te gustaría leer en el juego? Cuéntamelo. ¡Sígueme para más de Leonida!",
]

GUY = dict(skin="tan", hair="short", haircol="#111", shirt="#4df3ff", pants="#1d3557", cap="#ff4fd8")
GIRL = dict(skin="dark", hair="curly", haircol="#1b1b1b", shirt="#ffd60a", pants="#3a0ca3", glasses=True)
ANCHOR = dict(skin="light", hair="slick", haircol="#3d2b1f", shirt="#264653", pants="#264653")
MAN = dict(skin="brown", hair="buzz", haircol="#222", shirt="#adb5bd", pants="#6c757d")
PINK, CYAN, GOLD, RED, GREEN = "#ff4fd8", "#4df3ff", "#ffd60a", "#e63946", "#2dc653"
FONT = 'font-family="DejaVu Sans" font-weight="bold"'
TICKER = "ÚLTIMA HORA · HOMBRE DE LEONIDA ABSORBIDO POR UNA TROMBA MARINA EXIGE UN TRAJE NUEVO · "


def tv(x, y, s, inner="", t=0.0):
    """Generic TV on a cabinet; inner is drawn in a 760x520 screen centred at (0,0)."""
    if s <= 0:
        return ""
    return (f'<g transform="translate({x},{y}) scale({s:.2f})">'
            f'<rect x="-460" y="-340" width="920" height="680" rx="40" fill="#343a40"/>'
            f'<rect x="-380" y="-260" width="760" height="520" rx="18" fill="#0b2545"/>'
            f'<svg x="-380" y="-260" width="760" height="520" viewBox="-380 -260 760 520">{inner}</svg>'
            f'<circle cx="400" cy="300" r="14" fill="{RED}" opacity="{0.5 + 0.5 * math.sin(t * 6):.2f}"/>'
            f'<rect x="-300" y="340" width="600" height="60" fill="#6c3b1e"/></g>')


def news(t, a=0.0, speed=260):
    """Our own generic news set with a scrolling ticker (text written by us, in Spanish)."""
    off = -((t * speed) % 2600)
    return (f'<rect x="-380" y="-260" width="760" height="520" fill="#1d3557"/>'
            f'<rect x="-380" y="-260" width="760" height="70" fill="{RED}"/>'
            f'<text x="-350" y="-210" {FONT} font-size="40" fill="#fff">NOTICIAS 24H</text>'
            + person(-120, 30, 0.42, face="smile", mouth=a, **ANCHOR)
            + f'<rect x="80" y="-150" width="260" height="180" rx="12" fill="#457b9d"/>'
            f'<path d="M150 20 Q180 -60 210 -130 Q240 -60 270 20 Z" fill="#adb5bd" opacity=".8"/>'
            f'<rect x="-380" y="150" width="760" height="110" fill="{GOLD}"/>'
            f'<text x="{-360 + off:.0f}" y="222" {FONT} font-size="48" fill="#111">{TICKER * 2}</text>')


def phone(x, y, s, inner="", label=""):
    if s <= 0:
        return ""
    return (f'<g transform="translate({x},{y}) scale({s:.2f})">'
            f'<rect x="-200" y="-360" width="400" height="720" rx="50" fill="#111" stroke="{CYAN}" stroke-width="10"/>'
            f'<rect x="-170" y="-310" width="340" height="560" rx="20" fill="#0b2545"/>'
            f'<svg x="-170" y="-310" width="340" height="560" viewBox="-170 -310 340 560">{inner}</svg>'
            f'<text y="320" {FONT} font-size="48" text-anchor="middle" fill="{PINK}">{label}</text></g>')


def badge(x, y, s, txt, fill=GOLD, ink="#111", rot=0.0, fs=72):
    if s <= 0:
        return ""
    w = max(380, fs * 0.72 * len(txt) + 90)
    return (f'<g transform="translate({x},{y}) rotate({rot:.1f}) scale({s:.2f})">'
            f'<rect x="{-w / 2}" y="-70" width="{w}" height="140" rx="70" fill="{fill}" stroke="#111" stroke-width="8"/>'
            f'<text y="{fs // 3}" {FONT} font-size="{fs}" text-anchor="middle" fill="{ink}">{txt}</text></g>')


def spout(x, y, s, t):
    """Our own drawn waterspout: stacked swirling ellipses over the sea."""
    if s <= 0:
        return ""
    rings = "".join(
        f'<ellipse cx="{12 * math.sin(t * 5 + i):.1f}" cy="{-i * 70}" rx="{40 + i * 22}" ry="{14 + i * 3}" '
        f'fill="none" stroke="#e9ecef" stroke-width="12" opacity="{0.5 + 0.04 * i:.2f}"/>' for i in range(12))
    return (f'<g transform="translate({x},{y}) scale({s:.2f})">'
            f'<path d="M-40 0 Q-120 -400 -300 -820 L300 -820 Q120 -400 40 0 Z" fill="#ced4da" opacity=".35"/>'
            f'{rings}<ellipse cy="10" rx="160" ry="30" fill="#fff" opacity=".6"/></g>')


def suit(x, y, s):
    """A suit on a hanger, drawn by us."""
    if s <= 0:
        return ""
    return (f'<g transform="translate({x},{y}) scale({s:.2f})">'
            f'<path d="M0 -200 L0 -170 M-140 -120 L0 -170 L140 -120" stroke="#adb5bd" stroke-width="12" fill="none"/>'
            f'<path d="M-140 -120 L-170 220 L170 220 L140 -120 L40 -150 L0 -40 L-40 -150 Z" fill="#212529"/>'
            f'<path d="M-40 -150 L0 -40 L40 -150 Z" fill="#fff"/>'
            f'<path d="M-12 -120 L12 -120 L8 40 L0 60 L-8 40 Z" fill="{RED}"/>'
            f'<circle cy="90" r="10" fill="{GOLD}"/><circle cy="150" r="10" fill="{GOLD}"/></g>')


def s0(t, a, W, D):  # hook: hosts on the neon street, a TV drops in with a "?" and "ÚLTIMA HORA"
    k = ease((t - wt(W, "noticia", D * 0.5)) / 0.5)
    q = (f'<text y="80" {FONT} font-size="300" text-anchor="middle" fill="{GOLD}" '
         f'opacity="{0.6 + 0.4 * math.sin(t * 5):.2f}">?</text>')
    return (tv(540, 1000 - 400 * (1 - k), 0.75 * k, q, t)
            + badge(780, 600, ease((t - wt(W, "nadie", D * 0.75)) / 0.3), "ÚLTIMA HORA", fill=RED, ink="#fff", rot=7)
            + person(250, 1720, 0.42, face="shock" if k > 0.5 else "smile", mouth=a if a > 0.05 else None, **GUY)
            + person(830, 1720, 0.42, flip=True, face="smile", **GIRL))


def s1(t, a, W, D):  # living room: the news with the ticker running too fast to read
    z = ease(t / 0.6)
    return (f'<rect x="0" y="1380" width="1080" height="540" fill="#3d2c2e"/>'
            + tv(540, 980, 0.8 + 0.1 * z, news(t, 0.4 + 0.4 * abs(math.sin(t * 7)), speed=700), t)
            + badge(540, 470, ease((t - wt(W, "rótulo", D * 0.6)) / 0.3), "¡DEMASIADO RÁPIDO!", fs=60, rot=-4)
            + f'<rect x="120" y="1560" width="840" height="200" rx="60" fill="#7b2cbf"/>'
            + person(860, 1760, 0.38, flip=True, mouth=a if a > 0.05 else None, **GIRL))


def s2(t, a, W, D):  # fans pause: phone frozen on the ticker; then the waterspout lifts a tiny man
    k = ease(t / 0.4)
    p = ease((t - wt(W, "pausaron", D * 0.2)) / 0.3)
    w = ease((t - wt(W, "tromba", D * 0.7)) / 0.5)
    inner = (f'<rect x="-170" y="-310" width="340" height="560" fill="{GOLD}"/>'
             f'<text x="0" y="-180" {FONT} font-size="40" text-anchor="middle" fill="#111">HOMBRE DE</text>'
             f'<text x="0" y="-130" {FONT} font-size="40" text-anchor="middle" fill="#111">LEONIDA</text>'
             f'<text x="0" y="-80" {FONT} font-size="40" text-anchor="middle" fill="#111">ABSORBIDO</text>'
             f'<text x="0" y="-30" {FONT} font-size="40" text-anchor="middle" fill="#111">POR UNA</text>'
             f'<text x="0" y="20" {FONT} font-size="40" text-anchor="middle" fill="{RED}">TROMBA…</text>'
             + (f'<g opacity="{p:.2f}"><rect x="-30" y="90" width="24" height="70" fill="#111"/>'
                f'<rect x="10" y="90" width="24" height="70" fill="#111"/></g>'))
    lift = 900 - 260 * w
    return (f'<rect x="0" y="1350" width="1080" height="570" fill="#1f6f8b"/>'
            + spout(760, 1360, 1.0 * w, t)
            + (person(760 + 60 * math.sin(t * 6), lift + 300, 0.22 * w, face="shock", tilt=40 * math.sin(t * 4),
                      hands=((-185, -110), (185, -110)), **MAN) if w > 0 else "")
            + phone(300, 900, 0.85 * k, inner, "PAUSA" if p > 0.5 else "")
            + person(200, 1780, 0.3, face="shock" if w > 0.5 else "smile", mouth=a if a > 0.05 else None, **GUY))


def s3(t, a, W, D):  # the man, ruffled, points at a suit: "¡QUIERO UN TRAJE NUEVO!"
    k = ease(t / 0.4)
    s = ease((t - wt(W, "traje", D * 0.3)) / 0.4)
    b = ease((t - wt(W, "sobrevive", D * 0.6)) / 0.3)
    return (f'<rect x="0" y="1500" width="1080" height="420" fill="#2b2d42"/>'
            + person(330, 1300, 0.6 * k, face="sad", hands=((-150, 240), (200 + 15 * math.sin(t * 8), -60)), tilt=-4,
                     **dict(MAN, shirt="#6c757d"))
            + suit(780, 1050, 1.0 * s)
            + badge(540, 660, s, "¡QUIERO UN TRAJE NUEVO!", fs=56, rot=-4)
            + badge(720, 1500, b, "¿EN SERIO?", fill=PINK, ink="#fff", rot=6)
            + person(900, 1820, 0.28, flip=True, face="joy", mouth=a if a > 0.05 else None, **GIRL))


def s4(t, a, W, D):  # Florida Man -> Leonida Man
    k1 = ease(t / 0.4)
    k2 = ease((t - wt(W, "guiño", D * 0.3)) / 0.4)
    return (badge(540, 720, k1, "FLORIDA MAN", fill=CYAN, rot=-5)
            + f'<text x="540" y="1000" {FONT} font-size="160" text-anchor="middle" fill="{GOLD}" opacity="{k2:.2f}">↓</text>'
            + badge(540, 1200, k2, "LEONIDA MAN", fill=PINK, ink="#fff", rot=4)
            + f'<text x="540" y="1420" {FONT} font-size="54" text-anchor="middle" fill="#fff" opacity="{k2:.2f}">'
              f'Leonida = la Florida del juego</text>'
            + person(220, 1800, 0.32, face="joy", mouth=a if a > 0.05 else None, **GUY)
            + person(860, 1800, 0.32, flip=True, face="joy", **GIRL))


def s5(t, a, W, D):  # beach CTA: car drives by, hosts wave
    return (car(-300 + 1680 * ((t * 0.25) % 1), 1830, 0.55, color=PINK, wheel_rot=-t * 600)
            + badge(540, 1150, 1.0, "¿TU TITULAR?", rot=4 * math.sin(t * 2))
            + person(220, 1600, 0.6, hands=((-170, -60), (170, -60)), **GUY)
            + person(860, 1600, 0.6, flip=True, face="joy", mouth=a if a > 0.05 else None,
                     hands=((-150, 240), (170 + 20 * math.sin(t * 12), -120)), **GIRL))


SCENES = [
    dict(bg=bg_neon_city(41), fn=s0, big="📰", h="La noticia escondida", sub="Easter egg de GTA 6"),
    dict(bg='<rect width="1080" height="1920" fill="#22223b"/>', fn=s1, h="Un telediario", sub="Primer tráiler (2023)"),
    dict(bg='<rect width="1080" height="1920" fill="#0b2545"/>', fn=s2, h="Lo pausaron los fans", sub="Una tromba marina…"),
    dict(bg='<rect width="1080" height="1920" fill="#1a0533"/>', fn=s3, h="…y quiere un traje", sub="Prioridades"),
    dict(bg='<rect width="1080" height="1920" fill="#2b0a3d"/>', fn=s4, h="El guiño", sub="Según la prensa"),
    dict(bg=bg_beach_sunset(), fn=s5, h="¿Y el tuyo?", sub="Sígueme: más de Leonida"),
]

META = dict(
    title="La noticia más loca escondida en el tráiler de GTA 6 #shorts",
    thumb="¿QUIERE UN TRAJE?",
    description="En el primer tráiler de Grand Theft Auto VI (diciembre de 2023), pasado el primer minuto, un "
                "telediario lleva un rótulo con titulares. Los fans lo pausaron y leyeron: \"Leonida man sucked up in "
                "waterspout demands the city buy him a new suit\" (un hombre de Leonida absorbido por una tromba marina "
                "exige que la ciudad le compre un traje nuevo). La prensa de videojuegos (Kotaku, GamesRadar) lo ve como "
                "un guiño al meme \"Florida Man\": Leonida es la versión de Florida del juego. Rockstar Games no lo ha "
                "comentado. ¿Qué titular loco te gustaría leer en el juego? Arte propio, sin capturas ni personajes del "
                "juego. #gta6 #gtavi #eastereggs #floridaman #leonida",
    tags=["GTA 6", "GTA VI", "GTA 6 easter egg", "Leonida Man", "Florida Man GTA 6", "GTA 6 tráiler 1",
          "easter eggs GTA 6", "secretos GTA 6", "detalles GTA 6", "Leonida", "GTA 6 curiosidades", "Florida Man"],
    made_for_kids=False,
)

facts = [
    ("Primer tráiler de GTA 6 publicado por Rockstar el 05-12-2023; hacia el 1:07 un rótulo de noticias dice "
     "'Leonida man sucked up in waterspout demands the city buy him a new suit'",
     "Kotaku, 'Leonida man and absurd news ticker' (kotaku.com/grand-theft-auto-gta-6-vi-trailer-jokes-florida-"
     "1851074373/5) y GamesRadar, 'Looks like Leonida in GTA 6 is exactly what San Andreas was to GTA 5' "
     "(gamesradar.com/looks-like-leonida-in-gta-6-is-exactly-what-san-andreas-was-to-gta-5), que sitúa el titular "
     "hacia el 1:07",
     "consultado 2026-12-07 por resúmenes de búsqueda (kotaku/gamesradar no accesibles desde la red del estudio)"),
    ("La prensa lo lee como guiño al meme 'Florida Man'; Leonida es la Florida ficticia del juego",
     "Kotaku (misma pieza); GamesRadar, 'GTA 6 trailer breakdown - 12 things you might have missed' "
     "(gamesradar.com/gta-6-trailer-1-breakdown-things-you-missed)", "consultado 2026-12-07"),
    ("Rockstar no ha comentado el titular; 'lo vieron los fans' = lo recogieron los resúmenes de fans y prensa tras "
     "el tráiler", "Kotaku, GamesRadar", "consultado 2026-12-07"),
    ("NO usados: el 'Florida Joker' (persona real), la cuenta 'PlanetLeonidaMan', si hay trombas jugables, estado de "
     "lanzamiento", "prensa", "descartado"),
]
