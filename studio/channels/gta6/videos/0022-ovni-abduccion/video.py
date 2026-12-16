"""EASTER EGG #22 — La abducción OVNI de Leonida (juego publicado).

GTA 6 salió el 19-11-2026 (PS5 y Xbox Series X|S). Los jugadores encontraron una cadena secreta de encuentros con un
OVNI: de madrugada, en una carretera oscura (Kelly County, cerca del Starlet Motel según varias guías) hay un coche
parado con las puertas abiertas y las luces puestas; siguiendo la luz azul hacia el bosque, el OVNI te abduce y
despiertas días después. Después llega un sueño con un acertijo y un código, y con ese código entras en una base
secreta para liberar a un extraterrestre. Premio: suben para siempre la salud, la resistencia y la concentración, y se
desbloquea el logro "The Truth Is Out There". Rockstar no lo ha comentado.
Prensa: VGC (videogameschronicle.com/guide/gta-6-full-alien-ufo-questline-walkthrough), Vandal
(vandal.elespanol.com/guias/guia-grand-theft-auto-vi-trucos-consejos-y-secretos/abduccion-alienigena); también Vice,
Aftermath, Dexerto, Gfinity, PowerPyx, Noobfeed.
Fuera: ubicación exacta del coche y de la base (difiere entre medios), hora exacta, código de la puerta, capítulo
mínimo, cuántos días pasan.

Own art only: a GENERIC flying saucer, a generic green alien drawn by us, generic car and hosts (0007-0021).
No screenshot, game character, logo or real person.
"""
import math
from art import person, car, bg_neon_city, bg_beach_sunset
from core import ease, wt

TAG = "EASTER EGG"

LINES = [
    # Fonética: "Ge te a seis" = GTA 6; "Rocstar" = Rockstar; "OVNI" tal cual.
    "En Ge te a seis te puede secuestrar un OVNI. Y no es un truco: está dentro del juego.",
    "Lo descubrieron los jugadores: de madrugada, en una carretera oscura de Leonida, aparece un coche parado con las puertas abiertas.",
    "Sigue la luz azul hacia el bosque y, de repente, el OVNI te abduce. Te despiertas días después.",
    "Luego llega un sueño muy raro con un acertijo y un código secreto. Con él entras en una base escondida y liberas a un extraterrestre.",
    "¿El premio? Más salud, más resistencia y más concentración para siempre, y un logro secreto. Rocstar no ha dicho nada.",
    "¿Tú lo has encontrado ya? Cuéntamelo en comentarios. ¡Sígueme para más secretos de Leonida!",
]

GUY = dict(skin="tan", hair="short", haircol="#111", shirt="#4df3ff", pants="#1d3557")
GIRL = dict(skin="dark", hair="curly", haircol="#1b1b1b", shirt="#ffd60a", pants="#3a0ca3", glasses=True)
PINK, CYAN, GOLD, LIME = "#ff4fd8", "#4df3ff", "#ffd60a", "#80ffdb"
FONT = 'font-family="DejaVu Sans" font-weight="bold"'


def badge(x, y, s, txt, fill=GOLD, ink="#111", rot=0.0, fs=72):
    if s <= 0:
        return ""
    w = max(380, fs * 0.72 * len(txt) + 90)
    return (f'<g transform="translate({x},{y}) rotate({rot:.1f}) scale({s:.2f})">'
            f'<rect x="{-w / 2}" y="-70" width="{w}" height="140" rx="70" fill="{fill}" stroke="#111" stroke-width="8"/>'
            f'<text y="{fs // 3}" {FONT} font-size="{fs}" text-anchor="middle" fill="{ink}">{txt}</text></g>')


def night_road(t):
    """Night sky, stars, pine silhouettes and an empty road (our drawing)."""
    stars = "".join(f'<circle cx="{(i * 137) % 1080}" cy="{(i * 251) % 900}" r="{3 + i % 3}" fill="#fff" '
                    f'opacity="{0.4 + 0.5 * abs(math.sin(t * 2 + i)):.2f}"/>' for i in range(40))
    pines = "".join(f'<polygon points="{x - 90},1250 {x},{900 + (x * 7) % 200} {x + 90},1250" fill="#0b2b26"/>'
                    for x in range(0, 1200, 150))
    return (f'<rect width="1080" height="1920" fill="#0d1b2a"/>{stars}{pines}'
            f'<rect y="1250" width="1080" height="670" fill="#1b263b"/>'
            f'<polygon points="380,1250 700,1250 1080,1920 0,1920" fill="#2b2d42"/>'
            + "".join(f'<rect x="530" y="{1300 + i * 140}" width="20" height="70" fill="{GOLD}"/>' for i in range(5)))


def ufo(x, y, s, t, beam=0.0):
    """Generic flying saucer (our drawing)."""
    if s <= 0:
        return ""
    bob = 12 * math.sin(t * 3)
    lights = "".join(f'<circle cx="{-180 + i * 90}" cy="10" r="16" fill="{(CYAN, PINK, GOLD)[(i + int(t * 6)) % 3]}"/>'
                     for i in range(5))
    b = (f'<polygon points="-90,40 90,40 330,900 -330,900" fill="{CYAN}" opacity="{0.35 * beam:.2f}"/>'
         if beam > 0 else "")
    return (f'<g transform="translate({x},{y + bob:.0f}) scale({s:.2f})">{b}'
            f'<ellipse cx="0" cy="-40" rx="110" ry="80" fill="{LIME}" opacity="0.8" stroke="#111" stroke-width="8"/>'
            f'<ellipse cx="0" cy="10" rx="260" ry="60" fill="#adb5bd" stroke="#111" stroke-width="10"/>{lights}</g>')


def alien(x, y, s, t, happy=True):
    """Generic little green alien (our drawing, not from the game)."""
    if s <= 0:
        return ""
    wave = 20 * math.sin(t * 8)
    mouth = ('<path d="M-30 30 Q0 60 30 30" stroke="#111" stroke-width="8" fill="none"/>' if happy
             else '<ellipse cx="0" cy="40" rx="16" ry="20" fill="#111"/>')
    return (f'<g transform="translate({x},{y}) scale({s:.2f})">'
            f'<rect x="-70" y="110" width="140" height="200" rx="60" fill="#70e000" stroke="#111" stroke-width="8"/>'
            f'<line x1="-60" y1="150" x2="-150" y2="{60 + wave:.0f}" stroke="#70e000" stroke-width="30" stroke-linecap="round"/>'
            f'<line x1="60" y1="150" x2="150" y2="230" stroke="#70e000" stroke-width="30" stroke-linecap="round"/>'
            f'<ellipse cx="0" cy="0" rx="120" ry="130" fill="#70e000" stroke="#111" stroke-width="8"/>'
            f'<ellipse cx="-50" cy="-20" rx="34" ry="48" fill="#111"/><ellipse cx="50" cy="-20" rx="34" ry="48" fill="#111"/>'
            f'<line x1="-40" y1="-120" x2="-70" y2="-200" stroke="#111" stroke-width="8"/>'
            f'<line x1="40" y1="-120" x2="70" y2="-200" stroke="#111" stroke-width="8"/>'
            f'<circle cx="-70" cy="-200" r="16" fill="{PINK}"/><circle cx="70" cy="-200" r="16" fill="{PINK}"/>'
            f'{mouth}</g>')


def stat_bar(x, y, label, k, col):
    w = 520 * k
    return (f'<g transform="translate({x},{y})">'
            f'<text x="0" y="-20" {FONT} font-size="46" fill="#fff">{label}</text>'
            f'<rect x="0" y="0" width="520" height="56" rx="28" fill="#222" stroke="#111" stroke-width="6"/>'
            f'<rect x="0" y="0" width="{w:.0f}" height="56" rx="28" fill="{col}"/></g>')


def s0(t, a, W, D):  # hook: neon city, UFO
    k = ease((t - wt(W, "OVNI", D * 0.3)) / 0.5)
    return (ufo(540, 1000, 1.0 * k, t, beam=k)
            + badge(540, 1500, ease((t - wt(W, "dentro", D * 0.7)) / 0.4), "¡DENTRO DEL JUEGO!", fs=60, rot=-4)
            + person(860, 1740, 0.45, flip=True, face="shock" if k > 0.5 else "smile",
                     mouth=a if a > 0.05 else None, **GIRL))


def s1(t, a, W, D):  # dark road, parked car with doors open
    k = ease((t - wt(W, "coche", D * 0.5)) / 0.5)
    blink = int(t * 4) % 2 == 0
    return (night_road(t)
            + car(560, 1560, 0.9 * k, color="#6c757d", lights=blink)
            + badge(540, 1000, ease((t - wt(W, "madrugada", D * 0.3)) / 0.4), "DE MADRUGADA", fill=CYAN, fs=56,
                    rot=-3)
            + person(900, 1700, 0.42, flip=True, face="shock", mouth=a if a > 0.05 else None,
                     hands=((-150, -120), (150, -120)), **GUY))


def s2(t, a, W, D):  # blue light, abduction
    k = ease((t - wt(W, "abduce", D * 0.5)) / 0.6)
    lift = 450 * k
    return (night_road(t)
            + ufo(540, 900, 1.0, t, beam=1.0)
            + person(540, 1700 - lift, 0.45, face="shock", hands=((-170, -120), (170, -120)), tilt=10 * k, **GIRL)
            + badge(540, 1780, ease((t - wt(W, "despiertas", D * 0.8)) / 0.4), "...DÍAS DESPUÉS", fill="#fff",
                    fs=56, rot=3))


def s3(t, a, W, D):  # dream code -> secret base -> free the alien
    c = ease((t - wt(W, "código", D * 0.3)) / 0.4)
    al = ease((t - wt(W, "extraterrestre", D * 0.7)) / 0.5)
    digits = "".join(f'<rect x="{-250 + i * 130}" y="-70" width="110" height="140" rx="16" fill="#222" '
                     f'stroke="{CYAN}" stroke-width="6"/><text x="{-195 + i * 130}" y="30" {FONT} font-size="80" '
                     f'text-anchor="middle" fill="{CYAN}">?</text>' for i in range(4))
    return (f'<g transform="translate(540,1000) scale({c:.2f})">{digits}</g>'
            + badge(540, 1220, c, "CÓDIGO DEL SUEÑO", fill=PINK, ink="#fff", fs=52, rot=-2)
            + alien(540, 1560, 0.8 * al, t)
            + badge(540, 1840, al, "¡LIBÉRALO!", fill=GOLD, fs=64, rot=3))


def s4(t, a, W, D):  # reward + Rockstar silent
    k = ease((t - wt(W, "premio", D * 0.15)) / 0.8)
    r = ease((t - wt(W, "Rocstar", D * 0.8)) / 0.4)
    return (stat_bar(280, 960, "SALUD", 0.5 + 0.5 * k, "#e63946")
            + stat_bar(280, 1120, "RESISTENCIA", 0.45 + 0.55 * k, "#4cc9f0")
            + stat_bar(280, 1280, "CONCENTRACIÓN", 0.4 + 0.6 * k, GOLD)
            + badge(540, 1480, ease((t - wt(W, "logro", D * 0.6)) / 0.4), "+ LOGRO SECRETO", fill=LIME, fs=56,
                    rot=-2)
            + badge(540, 1660, r, "ROCKSTAR NO LO COMENTA", fill="#fff", fs=46, rot=2)
            + badge(540, 1830, r, "LO HALLARON LOS FANS", fill=PINK, ink="#fff", fs=50, rot=-3))


def s5(t, a, W, D):  # beach CTA
    return (car(-300 + 1680 * ((t * 0.25) % 1), 1830, 0.55, color=PINK, wheel_rot=-t * 600)
            + ufo(540, 960, 0.5, t)
            + badge(540, 1150, 1.0, "¿LO HAS ENCONTRADO?", fs=56, rot=4 * math.sin(t * 2))
            + person(220, 1600, 0.6, hands=((-170, -60), (170, -60)), **GUY)
            + person(860, 1600, 0.6, flip=True, face="joy", mouth=a if a > 0.05 else None,
                     hands=((-150, 240), (170 + 20 * math.sin(t * 12), -120)), **GIRL))


SCENES = [
    dict(bg=bg_neon_city(64), fn=s0, big="🛸", h="Abducción OVNI", sub="Easter egg del juego"),
    dict(bg='<rect width="1080" height="1920" fill="#0d1b2a"/>', fn=s1, h="Carretera oscura",
         sub="Lo hallaron los jugadores"),
    dict(bg='<rect width="1080" height="1920" fill="#0d1b2a"/>', fn=s2, h="La luz azul", sub="Te abduce"),
    dict(bg='<rect width="1080" height="1920" fill="#240046"/>', fn=s3, h="Base secreta", sub="Libera al alien"),
    dict(bg='<rect width="1080" height="1920" fill="#10002b"/>', fn=s4, h="El premio",
         sub="Rockstar no lo comenta"),
    dict(bg=bg_beach_sunset(), fn=s5, h="¿Lo has encontrado?", sub="Sígueme: más de Leonida"),
]

META = dict(
    title="En GTA 6 te puede abducir un OVNI #shorts",
    thumb="¡ME ABDUJO UN OVNI!",
    description="Los jugadores de Grand Theft Auto VI han encontrado un secreto con OVNI: de madrugada, en una "
                "carretera oscura de Leonida, un coche parado y una luz azul en el bosque llevan a una abducción, un "
                "sueño con un código y una base secreta donde liberas a un extraterrestre. El premio: más salud, "
                "resistencia y concentración para siempre y un logro. Rockstar Games no lo ha comentado. Lo cuentan "
                "medios como VGC y Vandal. Sin spoilers de la historia. Arte propio, sin capturas ni personajes del "
                "juego. #gta6 #gtavi #eastereggs #ovni #leonida",
    tags=["GTA 6", "GTA VI", "GTA 6 easter egg", "GTA 6 OVNI", "GTA 6 UFO", "GTA 6 alien", "GTA 6 abducción",
          "GTA 6 secretos", "easter eggs GTA 6", "Leonida"],
    made_for_kids=False,
)

facts = [
    ("GTA 6 salió el 19-11-2026 en PS5 y Xbox Series X|S (sin PC anunciado)",
     "ideas.md #2 (Take-Two, resultados 09-11-2026); 0016-0021", "consultado 2026-12-16"),
    ("Cadena secreta OVNI en el juego publicado: de madrugada, coche parado con puertas abiertas y luces en una "
     "carretera oscura; luz azul en el bosque; abducción; despiertas días después; sueño con acertijo y código; base "
     "secreta donde liberas a un extraterrestre",
     "VGC (videogameschronicle.com/guide/gta-6-full-alien-ufo-questline-walkthrough); Vandal "
     "(vandal.elespanol.com/guias/guia-grand-theft-auto-vi-trucos-consejos-y-secretos/abduccion-alienigena); también "
     "Vice, Aftermath, Dexerto, Gfinity, PowerPyx",
     "consultado 2026-12-16 por resúmenes de búsqueda (webs no abiertas desde la sesión)"),
    ("Premio: suben para siempre salud, resistencia y concentración (Health, Stamina, Focus); logro/trofeo "
     "'The Truth Is Out There'",
     "VGC, Gfinity, PowerPyx, Player.One (resúmenes de búsqueda)", "consultado 2026-12-16; en voz solo 'un logro secreto'"),
    ("Lo encontraron los jugadores; Rockstar no lo ha comentado", "ningún comunicado de Rockstar en las búsquedas",
     "consultado 2026-12-16"),
    ("NO usados: ubicación exacta del coche (Starlet Motel / Port Gellhorn, Kelly County) y de la base (South Point "
     "Airfield / Mariana County / sur de Hamlet), hora exacta, código de la puerta, capítulo mínimo, nº de días",
     "guías (difieren entre sí)", "descartado: datos que no coinciden entre fuentes"),
]
