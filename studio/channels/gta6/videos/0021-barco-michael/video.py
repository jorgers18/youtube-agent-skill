"""EASTER EGG #21 — El barco de la casa de Jason con el GPS de Los Santos (guiño a GTA V) (juego publicado).

GTA 6 salió el 19-11-2026 (PS5 y Xbox Series X|S). Los jugadores se fijaron en el velero tipo Marquis aparcado junto a
la casa de Jason en los Leonida Keys (Key Lento): si subes a la popa y miras el timón, la pantalla del GPS muestra el
mapa de Los Santos (GTA V) en vez de Leonida. La prensa lo lee como guiño al barco que le roban a Michael De Santa en
la misión "Father/Son" de GTA V. Rockstar no lo ha confirmado.
Prensa: GameRant (grand-theft-auto-6-gta-5-easter-egg-michael-boat), Comicbook (gta-6-michaels-boat-gta-5-easter-egg);
también Keengamer, Analytics Insight, EGW, GameGPU, Cut.Pro, guías (theclick.gg).
Fuera: reacción del actor de Michael (persona real), teorías de que Michael sale en el juego, cómo llegó el barco,
capítulo exacto en que la casa está disponible.

Own art only: a GENERIC white sailboat with blue stripes and a dashboard screen with a generic drawn map labelled
"LOS SANTOS"; stilt house; generic hosts (0007-0020). No screenshot, game character, logo or real person.
"""
import math
from art import person, car, bg_neon_city, bg_beach_sunset
from core import ease, wt

TAG = "EASTER EGG"

LINES = [
    # Fonética: "Ge te a seis" = GTA 6; "ge pe ese" = GPS; "Máikel" = Michael; "Ge te a cinco" = GTA V; "Rocstar" = Rockstar; "Los Santos" tal cual.
    "En Ge te a seis hay un barco que esconde un guiño a Ge te a cinco. ¿Lo sabías?",
    "Lo descubrieron los jugadores junto a la casa de Jason, en los cayos de Leonida: un velero blanco aparcado en el jardín.",
    "Sube a la parte de atrás, acércate al timón y mira la pantalla del ge pe ese.",
    "No sale el mapa de Leonida: sale Los Santos, la ciudad de Ge te a cinco.",
    "Por eso muchos creen que es el barco que le roban a Máikel en Ge te a cinco. Rocstar no lo ha confirmado.",
    "¿Crees que es el mismo barco? Cuéntamelo en comentarios. ¡Sígueme para más secretos de Leonida!",
]

GUY = dict(skin="tan", hair="short", haircol="#111", shirt="#4df3ff", pants="#1d3557")
GIRL = dict(skin="dark", hair="curly", haircol="#1b1b1b", shirt="#ffd60a", pants="#3a0ca3", glasses=True)
PINK, CYAN, GOLD, SEA, SAND = "#ff4fd8", "#4df3ff", "#ffd60a", "#0077b6", "#e9c46a"
FONT = 'font-family="DejaVu Sans" font-weight="bold"'


def badge(x, y, s, txt, fill=GOLD, ink="#111", rot=0.0, fs=72):
    if s <= 0:
        return ""
    w = max(380, fs * 0.72 * len(txt) + 90)
    return (f'<g transform="translate({x},{y}) rotate({rot:.1f}) scale({s:.2f})">'
            f'<rect x="{-w / 2}" y="-70" width="{w}" height="140" rx="70" fill="{fill}" stroke="#111" stroke-width="8"/>'
            f'<text y="{fs // 3}" {FONT} font-size="{fs}" text-anchor="middle" fill="{ink}">{txt}</text></g>')


def keys_yard():
    """Sky, sea, sandy yard and a stilt house (our drawing)."""
    stilts = "".join(f'<rect x="{x}" y="700" width="26" height="420" fill="#6c584c"/>' for x in (640, 760, 880, 1000))
    return (f'<rect width="1080" height="1920" fill="#a8dadc"/>'
            f'<rect y="1100" width="1080" height="820" fill="{SEA}"/>'
            f'<path d="M0 1300 Q540 1220 1080 1320 L1080 1920 L0 1920 Z" fill="{SAND}"/>'
            f'{stilts}<rect x="610" y="480" width="450" height="240" fill="#f1faee" stroke="#111" stroke-width="8"/>'
            f'<polygon points="590,490 835,330 1080,490" fill="#e76f51" stroke="#111" stroke-width="8"/>'
            f'<rect x="700" y="560" width="90" height="90" fill="{CYAN}" stroke="#111" stroke-width="6"/>')


def boat(x, y, s, t, rock=True):
    """Generic white sailboat with blue stripes on a trailer (not a real model)."""
    if s <= 0:
        return ""
    r = 2.5 * math.sin(t * 2) if rock else 0
    return (f'<g transform="translate({x},{y}) rotate({r:.1f}) scale({s:.2f})">'
            f'<line x1="0" y1="-120" x2="0" y2="-620" stroke="#111" stroke-width="14"/>'
            f'<polygon points="10,-600 10,-160 260,-160" fill="#fff" stroke="#111" stroke-width="6"/>'
            f'<polygon points="-10,-560 -10,-160 -200,-160" fill="#f1faee" stroke="#111" stroke-width="6"/>'
            f'<path d="M-380 -120 L380 -120 L300 60 L-300 60 Z" fill="#fff" stroke="#111" stroke-width="10"/>'
            f'<rect x="-340" y="-80" width="640" height="22" fill="#1d4ed8"/>'
            f'<rect x="-320" y="-40" width="600" height="14" fill="#1d4ed8"/>'
            f'<rect x="-120" y="-200" width="200" height="80" rx="12" fill="#f1faee" stroke="#111" stroke-width="6"/>'
            f'</g>')


def gps(x, y, s, t, mode="ls"):
    """Generic dashboard screen with a hand-drawn map (no real map or logo)."""
    if s <= 0:
        return ""
    blink = 0.5 + 0.5 * math.sin(t * 8)
    if mode == "ls":
        land = ('<path d="M-230 -150 L120 -170 L200 -40 L150 130 L-60 160 L-210 60 Z" fill="#b7e4c7"/>'
                '<path d="M-150 -60 L120 -60 M-150 20 L140 20 M-40 -150 L-40 150 M60 -160 L60 140" '
                'stroke="#ffd166" stroke-width="10"/>')
        label = "LOS SANTOS"
    else:
        land = '<path d="M-60 -170 L60 -170 L80 80 L20 170 L-40 120 Z" fill="#b7e4c7"/>'
        label = "LEONIDA"
    return (f'<g transform="translate({x},{y}) scale({s:.2f})">'
            f'<rect x="-300" y="-260" width="600" height="520" rx="40" fill="#222" stroke="#111" stroke-width="10"/>'
            f'<rect x="-260" y="-220" width="520" height="400" rx="16" fill="#48cae4"/>{land}'
            f'<circle cx="20" cy="0" r="18" fill="{PINK}" opacity="{blink:.2f}"/>'
            f'<text y="235" {FONT} font-size="40" text-anchor="middle" fill="#fff">{label}</text></g>')


def s0(t, a, W, D):  # hook: neon city, boat appears
    k = ease((t - wt(W, "barco", D * 0.3)) / 0.5)
    return (boat(540, 1250, 0.9 * k, t)
            + badge(540, 1480, ease((t - wt(W, "guiño", D * 0.6)) / 0.4), "¡GUIÑO A GTA V!", fs=60, rot=-4)
            + person(860, 1740, 0.45, flip=True, face="shock" if k > 0.5 else "smile",
                     mouth=a if a > 0.05 else None, **GIRL))


def s1(t, a, W, D):  # Jason's yard in the Keys
    k = ease((t - wt(W, "velero", D * 0.5)) / 0.5)
    return (keys_yard()
            + boat(380, 1420, 0.75 * k, t, rock=False)
            + badge(540, 1000, ease((t - wt(W, "cayos", D * 0.4)) / 0.4), "LOS CAYOS DE LEONIDA", fill=CYAN, fs=52,
                    rot=-3)
            + person(900, 1800, 0.45, flip=True, face="smile", mouth=a if a > 0.05 else None,
                     hands=((-170, -80), (170, -80)), **GUY))


def s2(t, a, W, D):  # climb to the helm
    z = ease((t - wt(W, "timón", D * 0.4)) / 0.6)
    return (keys_yard()
            + boat(540, 1450, 0.75 + 0.5 * z, t, rock=False)
            + badge(540, 1620, ease((t - wt(W, "pantalla", D * 0.7)) / 0.4), "MIRA EL GPS", fill=GOLD, fs=60, rot=3)
            + person(180, 1800, 0.45, face="shock", hands=((-150, -120), (150, -120)), **GIRL))


def s3(t, a, W, D):  # GPS: not Leonida -> Los Santos
    sw = (t - wt(W, "Santos", D * 0.4))
    mode = "ls" if sw > 0 else "leo"
    pop = 1.0 + 0.12 * math.sin(math.pi * min(max(sw, 0) / 0.4, 1))
    return (gps(540, 860, 1.4 * pop, t, mode=mode)
            + badge(540, 1380, ease(sw / 0.4), "¡LOS SANTOS!", fill=PINK, ink="#fff", fs=72, rot=-3)
            + badge(540, 1580, ease((t - wt(W, "cinco", D * 0.7)) / 0.4), "LA CIUDAD DE GTA V", fill="#fff", fs=52,
                    rot=2))


def s4(t, a, W, D):  # theory + Rockstar silent
    m = ease((t - wt(W, "Máikel", D * 0.3)) / 0.4)
    r = ease((t - wt(W, "Rocstar", D * 0.7)) / 0.4)
    return (boat(540, 1000, 0.7, t)
            + badge(540, 1150, m, "¿EL BARCO DE MICHAEL?", fill=GOLD, fs=52, rot=-2)
            + badge(540, 1350, r, "ROCKSTAR NO LO CONFIRMA", fill="#fff", fs=46, rot=2)
            + badge(540, 1550, r, "LO HALLARON LOS FANS", fill=PINK, ink="#fff", fs=50, rot=-3))


def s5(t, a, W, D):  # beach CTA
    return (car(-300 + 1680 * ((t * 0.25) % 1), 1830, 0.55, color=PINK, wheel_rot=-t * 600)
            + badge(540, 1150, 1.0, "¿ES EL MISMO BARCO?", fs=56, rot=4 * math.sin(t * 2))
            + gps(540, 720, 0.6, t)
            + person(220, 1600, 0.6, hands=((-170, -60), (170, -60)), **GUY)
            + person(860, 1600, 0.6, flip=True, face="joy", mouth=a if a > 0.05 else None,
                     hands=((-150, 240), (170 + 20 * math.sin(t * 12), -120)), **GIRL))


SCENES = [
    dict(bg=bg_neon_city(62), fn=s0, big="⛵", h="Guiño a GTA V", sub="Easter egg del juego"),
    dict(bg='<rect width="1080" height="1920" fill="#a8dadc"/>', fn=s1, h="Casa de Jason",
         sub="Lo hallaron los jugadores"),
    dict(bg='<rect width="1080" height="1920" fill="#a8dadc"/>', fn=s2, h="Sube al timón", sub="Mira el GPS"),
    dict(bg='<rect width="1080" height="1920" fill="#240046"/>', fn=s3, h="Sale Los Santos", sub="No Leonida"),
    dict(bg=bg_beach_sunset(), fn=s4, h="¿El barco de Michael?", sub="Rockstar no lo confirma"),
    dict(bg=bg_beach_sunset(), fn=s5, h="¿Es el mismo barco?", sub="Sígueme: más de Leonida"),
]

META = dict(
    title="El barco de GTA 6 que tiene el GPS de GTA V #shorts",
    thumb="¡GPS DE LOS SANTOS!",
    description="Los jugadores de Grand Theft Auto VI se han fijado en el velero que hay junto a la casa de Jason, en "
                "los cayos de Leonida: la pantalla de su GPS muestra el mapa de Los Santos, la ciudad de GTA V, en vez de "
                "Leonida. Muchos creen que es el barco que le roban a Michael en GTA V. Rockstar Games no lo ha "
                "confirmado. Lo cuentan medios como GameRant y Comicbook. Sin spoilers. Arte propio, sin capturas ni "
                "personajes del juego. #gta6 #gtavi #eastereggs #secretos #leonida",
    tags=["GTA 6", "GTA VI", "GTA 6 easter egg", "GTA 6 GTA 5", "GTA 6 barco Michael", "GTA 6 Los Santos",
          "GTA 6 secretos", "easter eggs GTA 6", "Leonida", "GTA 6 curiosidades"],
    made_for_kids=False,
)

facts = [
    ("GTA 6 salió el 19-11-2026 en PS5 y Xbox Series X|S (sin PC anunciado)",
     "ideas.md #2 (Take-Two, resultados 09-11-2026); 0016-0020", "consultado 2026-12-15"),
    ("Junto a la casa de Jason en los Leonida Keys (Key Lento) hay un velero tipo Marquis (blanco, rayas azules); "
     "en la pantalla del GPS del timón sale el mapa de Los Santos en vez de Leonida",
     "GameRant (gamerant.com/grand-theft-auto-6-gta-5-easter-egg-michael-boat); Comicbook "
     "(comicbook.com/gaming/news/gta-6-michaels-boat-gta-5-easter-egg); también Keengamer, Analytics Insight, EGW, "
     "GameGPU, Cut.Pro, theclick.gg (guía)",
     "consultado 2026-12-15 por resúmenes de búsqueda (webs no accesibles desde la sesión)"),
    ("Lectura de prensa/fans: es el barco que le roban a Michael De Santa en la misión 'Father/Son' de GTA V; "
     "Rockstar no lo ha confirmado",
     "GameRant, Comicbook (resúmenes de búsqueda)", "consultado 2026-12-15; en voz como 'muchos creen'"),
    ("NO usados: reacción del actor de Michael (persona real), teorías de que Michael sale en GTA 6, cómo llegó el "
     "barco a Leonida, capítulo en que la casa está disponible, quién lo halló primero",
     "guías y prensa menor", "descartado: especulación, persona real o posible spoiler"),
]
