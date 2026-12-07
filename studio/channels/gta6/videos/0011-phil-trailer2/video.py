"""EASTER EGG #11 — ¿Vuelve Phil Cassidy? En el segundo tráiler de GTA 6 (06-05-2025), Jason ve en la tele un anuncio
de una tienda llamada "Phil's Ammu-Nation" (hacia el 2:10). Los fans y la prensa (Kotaku, GamesRadar, PC Gamer) vieron
que el dueño se parece a Phil Cassidy, personaje de GTA Vice City (2002). Pega: en Vice City Phil pierde un brazo y el
del anuncio tiene los dos (GamesRadar). Teorías de fans: un hijo o un sucesor. Rockstar NO lo ha confirmado: se dice
en voz.

Own art only: a generic living room TV with our own generic "ad" (a generic salesman of our hosts' rig, a shop front
reading only "PHIL'S", no game logo, no weapons drawn), a generic phone with a pause icon, a magnifying glass, a
"1 vs 2" arm counter drawn by us and a generic father/son pair. The narrators are the channel's generic hosts (same
as 0007-0010); no game character is drawn or imitated (the salesman has no beard, cap or outfit of the original).
No screenshots, no real people.
"""
import math
from art import person, car, bg_neon_city, bg_beach_sunset
from core import ease, wt

TAG = "EASTER EGG"

LINES = [
    # Fonética: "Ge te a seis" = GTA 6; "Ge te a Vais Síti" = GTA Vice City; "Fil Cásidi" = Phil Cassidy;
    # "Fils" = Phil's. En pantalla y META, bien escrito.
    "¡En el segundo tráiler de Ge te a seis podría volver un personaje de hace más de veinte años!",
    "Casi al final, Jason ve en la tele el anuncio de una tienda de armas llamada «Fils».",
    "Los fans pausaron el vídeo y vieron al dueño: es clavado a Fil Cásidi, del Ge te a Vais Síti de dos mil dos.",
    "Pero hay un problema: en aquel juego Fil pierde un brazo, y el hombre del anuncio tiene los dos.",
    "Por eso muchos fans creen que es su hijo. Ojo: Rockstar no ha confirmado quién es.",
    "¿Tú qué crees, es Fil o es su hijo? Cuéntamelo en comentarios. ¡Sígueme para más de Leonida!",
]

GUY = dict(skin="tan", hair="short", haircol="#111", shirt="#4df3ff", pants="#1d3557", cap="#ff4fd8")
GIRL = dict(skin="dark", hair="curly", haircol="#1b1b1b", shirt="#ffd60a", pants="#3a0ca3", glasses=True)
SELLER = dict(skin="light", hair="short", haircol="#6c584c", shirt="#e76f51", pants="#264653")
PINK, CYAN, GOLD, RED, GREEN = "#ff4fd8", "#4df3ff", "#ffd60a", "#e63946", "#2dc653"
FONT = 'font-family="DejaVu Sans" font-weight="bold"'


def tv(x, y, s, inner="", t=0.0):
    """Generic old CRT-ish TV on a cabinet; inner is drawn in a 760x520 screen centred at (0,0)."""
    if s <= 0:
        return ""
    scan = "".join(f'<rect x="-380" y="{-260 + i * 26}" width="760" height="4" fill="#000" opacity=".12"/>' for i in range(20))
    return (f'<g transform="translate({x},{y}) scale({s:.2f})">'
            f'<rect x="-460" y="-340" width="920" height="680" rx="40" fill="#343a40"/>'
            f'<rect x="-380" y="-260" width="760" height="520" rx="18" fill="#0b2545"/>'
            f'<svg x="-380" y="-260" width="760" height="520" viewBox="-380 -260 760 520">{inner}</svg>{scan}'
            f'<circle cx="400" cy="300" r="14" fill="{RED}" opacity="{0.5 + 0.5 * math.sin(t * 6):.2f}"/>'
            f'<rect x="-300" y="340" width="600" height="60" fill="#6c3b1e"/></g>')


def ad(t, a=0.0):
    """Our own generic TV ad: shop front 'PHIL'S' and a generic salesman."""
    return (f'<rect x="-380" y="-260" width="760" height="520" fill="#ffb703"/>'
            f'<rect x="-330" y="-230" width="660" height="130" fill="{RED}"/>'
            f'<text y="-140" {FONT} font-size="96" text-anchor="middle" fill="#fff">PHIL\'S</text>'
            f'<text x="200" y="40" {FONT} font-size="54" text-anchor="middle" fill="#111" '
            f'transform="rotate({-8 + 4 * math.sin(t * 4):.1f} 200 40)">¡HOY!</text>'
            + person(-150, 60, 0.45, face="joy", mouth=a, hands=((-150, -80), (190, -160)), **SELLER))


def phone(x, y, s, inner="", label=""):
    if s <= 0:
        return ""
    return (f'<g transform="translate({x},{y}) scale({s:.2f})">'
            f'<rect x="-200" y="-360" width="400" height="720" rx="50" fill="#111" stroke="{CYAN}" stroke-width="10"/>'
            f'<rect x="-170" y="-310" width="340" height="560" rx="20" fill="#0b2545"/>'
            f'<svg x="-170" y="-310" width="340" height="560" viewBox="-170 -310 340 560">{inner}</svg>'
            f'<text y="320" {FONT} font-size="48" text-anchor="middle" fill="{PINK}">{label}</text></g>')


def lens(x, y, s):
    if s <= 0:
        return ""
    return (f'<g transform="translate({x},{y}) scale({s:.2f})">'
            f'<rect x="90" y="90" width="60" height="230" rx="24" fill="#6c3b1e" transform="rotate(-45 120 120)"/>'
            f'<circle r="150" fill="rgba(255,255,255,.18)" stroke="{GOLD}" stroke-width="24"/></g>')


def badge(x, y, s, txt, fill=GOLD, ink="#111", rot=0.0):
    if s <= 0:
        return ""
    w = max(380, 46 * len(txt) + 80)
    return (f'<g transform="translate({x},{y}) rotate({rot:.1f}) scale({s:.2f})">'
            f'<rect x="{-w / 2}" y="-70" width="{w}" height="140" rx="70" fill="{fill}" stroke="#111" stroke-width="8"/>'
            f'<text y="24" {FONT} font-size="72" text-anchor="middle" fill="{ink}">{txt}</text></g>')


def arm(x, y, s, col="#c68642"):
    """Simple flexed arm icon drawn by us."""
    if s <= 0:
        return ""
    return (f'<g transform="translate({x},{y}) scale({s:.2f})">'
            f'<path d="M-90 80 L-90 -10 Q-90 -60 -40 -60 L20 -60 L20 -120 Q20 -160 60 -160 Q100 -160 100 -120 '
            f'L100 -20 Q100 80 0 80 Z" fill="{col}" stroke="#111" stroke-width="10"/>'
            f'<rect x="-110" y="70" width="60" height="70" fill="#4df3ff" stroke="#111" stroke-width="10"/></g>')


def s0(t, a, W, D):  # hook: hosts on the neon street, a TV drops in with "?" and "20 AÑOS"
    k = ease((t - wt(W, "personaje", D * 0.45)) / 0.5)
    q = (f'<text y="80" {FONT} font-size="300" text-anchor="middle" fill="{GOLD}" '
         f'opacity="{0.6 + 0.4 * math.sin(t * 5):.2f}">?</text>')
    return (tv(540, 1000 - 400 * (1 - k), 0.75 * k, q, t)
            + badge(820, 640, ease((t - wt(W, "veinte", D * 0.75)) / 0.3), "+20 AÑOS", rot=8)
            + person(250, 1720, 0.42, face="shock" if k > 0.5 else "smile", mouth=a if a > 0.05 else None, **GUY)
            + person(830, 1720, 0.42, flip=True, face="smile", **GIRL))


def s1(t, a, W, D):  # living room: the TV ad plays, a host watches from the sofa
    z = ease(t / 0.6)
    return (f'<rect x="0" y="1380" width="1080" height="540" fill="#3d2c2e"/>'
            + tv(540, 980, 0.8 + 0.1 * z, ad(t, 0.4 + 0.4 * abs(math.sin(t * 7))), t)
            + f'<rect x="120" y="1560" width="840" height="200" rx="60" fill="#7b2cbf"/>'
            + person(860, 1760, 0.38, flip=True, mouth=a if a > 0.05 else None, **GIRL))


def s2(t, a, W, D):  # fans: phone paused on the ad, lens on the face, "2002" retro badge
    k = ease(t / 0.4)
    p = ease((t - wt(W, "pausaron", D * 0.2)) / 0.3)
    inner = (f'<rect x="-170" y="-310" width="340" height="560" fill="#ffb703"/>'
             + person(0, 40, 0.45, face="smile", **SELLER)
             + (f'<g opacity="{p:.2f}"><rect x="-140" y="-290" width="30" height="80" fill="#fff"/>'
                f'<rect x="-95" y="-290" width="30" height="80" fill="#fff"/></g>'))
    lx = 470 + 50 * math.sin(t * 2.2)
    b = ease((t - wt(W, "dos", D * 0.75)) / 0.4)
    return (phone(470, 1040, 1.0 * k, inner, "PAUSA" if p > 0.5 else "") + lens(lx, 930, 0.8 * p)
            + badge(800, 620, b, "¿2002?", fill=PINK, ink="#fff", rot=-6)
            + person(860, 1760, 0.38, flip=True, mouth=a if a > 0.05 else None, **GIRL))


def s3(t, a, W, D):  # the problem: 1 arm vs 2 arms
    k1 = ease((t - wt(W, "pierde", D * 0.4)) / 0.4)
    k2 = ease((t - wt(W, "dos", D * 0.8)) / 0.4)
    return (f'<rect x="80" y="560" width="440" height="760" rx="30" fill="#1b263b" stroke="{PINK}" stroke-width="8"/>'
            f'<rect x="560" y="560" width="440" height="760" rx="30" fill="#1b263b" stroke="{CYAN}" stroke-width="8"/>'
            f'<text x="300" y="660" {FONT} font-size="54" text-anchor="middle" fill="{PINK}">EN 2002</text>'
            f'<text x="780" y="660" {FONT} font-size="54" text-anchor="middle" fill="{CYAN}">EL ANUNCIO</text>'
            + arm(300, 980, 1.1 * k1)
            + f'<text x="300" y="1240" {FONT} font-size="120" text-anchor="middle" fill="#fff" opacity="{k1:.2f}">1</text>'
            + arm(700, 980, 0.9 * k2) + f'<g transform="translate(1560,0) scale(-1,1)">{arm(700, 980, 0.9 * k2)}</g>'
            + f'<text x="780" y="1240" {FONT} font-size="120" text-anchor="middle" fill="#fff" opacity="{k2:.2f}">2</text>'
            + person(540, 1780, 0.34, face="shock" if k2 > 0.5 else "smile", mouth=a if a > 0.05 else None, **GUY))


def s4(t, a, W, D):  # theory: father and son, "?" between them; then the "no confirmado" stamp
    k = ease(t / 0.5)
    st = ease((t - wt(W, "confirmado", D * 0.7)) / 0.3)
    old = dict(SELLER, haircol="#ced4da", shirt="#6d597a")
    return (person(330, 1450, 0.5 * k, face="smile", **old)
            + person(760, 1500, 0.45 * k, flip=True, face="joy", **SELLER)
            + f'<text x="545" y="980" {FONT} font-size="200" text-anchor="middle" fill="{GOLD}">?</text>'
            + f'<text x="540" y="700" {FONT} font-size="80" text-anchor="middle" fill="#fff" opacity="{k:.2f}">¿PADRE E HIJO?</text>'
            + badge(540, 1660, st, "SIN CONFIRMAR", fill=RED, ink="#fff", rot=-6)
            + person(160, 1800, 0.3, mouth=a if a > 0.05 else None, **GIRL))


def s5(t, a, W, D):  # beach CTA: car drives by, hosts wave
    return (car(-300 + 1680 * ((t * 0.25) % 1), 1830, 0.55, color=PINK, wheel_rot=-t * 600)
            + badge(540, 1150, 1.0, "¿PADRE O HIJO?", rot=4 * math.sin(t * 2))
            + person(220, 1600, 0.6, hands=((-170, -60), (170, -60)), **GUY)
            + person(860, 1600, 0.6, flip=True, face="joy", mouth=a if a > 0.05 else None,
                     hands=((-150, 240), (170 + 20 * math.sin(t * 12), -120)), **GIRL))


SCENES = [
    dict(bg=bg_neon_city(37), fn=s0, big="📺", h="¿Ha vuelto?", sub="Easter egg de GTA 6"),
    dict(bg='<rect width="1080" height="1920" fill="#22223b"/>', fn=s1, h="Un anuncio en la tele", sub="Segundo tráiler (2025)"),
    dict(bg='<rect width="1080" height="1920" fill="#0b2545"/>', fn=s2, h="Lo vieron los fans", sub="¿Phil Cassidy?"),
    dict(bg='<rect width="1080" height="1920" fill="#1a0533"/>', fn=s3, h="El problema", sub="Le falta un brazo… o no"),
    dict(bg='<rect width="1080" height="1920" fill="#2b0a3d"/>', fn=s4, h="La teoría de los fans", sub="Rockstar no lo confirma"),
    dict(bg=bg_beach_sunset(), fn=s5, h="¿Tú qué crees?", sub="Sígueme: más de Leonida"),
]

META = dict(
    title="¿Phil Cassidy vuelve en GTA 6? El detalle del tráiler 2 #shorts",
    thumb="¿HA VUELTO?",
    description="En el segundo tráiler de Grand Theft Auto VI (mayo de 2025), Jason ve en la tele el anuncio de una "
                "tienda llamada \"Phil's Ammu-Nation\". Los fans pausaron el vídeo y vieron que el dueño se parece "
                "muchísimo a Phil Cassidy, personaje de GTA Vice City (2002). El problema: en Vice City Phil pierde un "
                "brazo, y el hombre del anuncio tiene los dos; por eso muchos fans creen que es su hijo o un sucesor. "
                "Lo recogió la prensa de videojuegos (Kotaku, GamesRadar, PC Gamer). Rockstar Games no ha confirmado "
                "quién es. ¿Tú qué crees? Arte propio, sin capturas ni personajes del juego. "
                "#gta6 #gtavi #eastereggs #vicecity #leonida",
    tags=["GTA 6", "GTA VI", "GTA 6 easter egg", "Phil Cassidy", "Phil Cassidy GTA 6", "GTA 6 tráiler 2",
          "GTA Vice City", "easter eggs GTA 6", "secretos GTA 6", "detalles GTA 6", "Leonida", "GTA 6 curiosidades"],
    made_for_kids=False,
)

facts = [
    ("Segundo tráiler de GTA 6 publicado por Rockstar el 06-05-2025; hacia el 2:10 aparece en una tele un anuncio de "
     "'Phil's Ammu-Nation' cuyo dueño se parece a Phil Cassidy de GTA Vice City",
     "GamesRadar, 'Is that Phil Cassidy? New GTA 6 trailer seems to resurrect a fan-favorite GTA 3D loser...' "
     "(gamesradar.com/games/action/is-that-phil-cassidy-new-gta-6-trailer-seems-to-resurrect-a-fan-favorite-gta-3d-"
     "loser-years-after-he-disappeared-from-the-franchise) y Kotaku, 'GTA 6 trailer 2: everything spotted' "
     "(kotaku.com/gta-6-trailer-2-everything-spotted-round-up-easter-eggs-1851779329/14). También PC Gamer, LADbible",
     "consultado 2026-12-07 por resúmenes de búsqueda (gamesradar/pcgamer no accesibles desde la red del estudio)"),
    ("Pega: Phil Cassidy es manco en los juegos de la era 3D (pierde el brazo en Vice City) y el hombre del anuncio "
     "tiene los dos brazos; teorías de fans: hijo o sucesor",
     "GamesRadar (misma pieza); también Sportskeeda y The Nerd Stash", "consultado 2026-12-07 por resúmenes de búsqueda"),
    ("PC Gamer lo califica de especulativo; Rockstar no ha confirmado la identidad del personaje",
     "PC Gamer, 'The details and takeaways you might've missed in the new GTA 6 trailer'; Kotaku",
     "consultado 2026-12-07"),
    ("GTA Vice City salió en 2002", "dato conocido, citado por GamesRadar/LADbible", "consultado 2026-12-07"),
    ("NO usados: el eslogan del anuncio (armas), la supuesta mansión de Tommy Vercetti en el tráiler 2 (solo Dexerto/"
     "multiplayer.it, los fans no se ponen de acuerdo), si Phil aparece en el juego final, estado de lanzamiento",
     "prensa", "descartado"),
]
