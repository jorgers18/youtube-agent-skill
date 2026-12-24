"""EASTER EGG #35 — GTA 6 vende «remasters de los remakes» (juego publicado).

GTA 6 salió el 19-11-2026 (PS5 y Xbox Series X|S). En la estantería de una tienda de videojuegos del juego hay un
juego inventado, "We Came Together", clavado a The Last of Us, en una colección llamada "Remasters of the Remakes".
La prensa lo lee como una pulla a las reediciones de The Last of Us (remaster, remake de la Parte I, Parte II
Remastered...). Es un objeto de decorado: no se juega. Rockstar no lo comenta.
Prensa seria (por resúmenes de búsqueda; gamespot.com y gamesradar.com no accesibles desde el entorno):
  - Kotaku, "Grand Theft Auto 6 Roasts Naughty Dog For Constantly Repackaging The Last Of Us" (2001000427).
  - GameSpot, "Even GTA 6 Is Poking Fun At Naughty Dog's Lack Of New Games".
  - También VGTimes, BozokMedia, NewsMinimalist (noviembre 2026).
Fuera de la voz: nombre de la tienda y ciudad (Game Horde / Port Gellhorn: solo webs menores), el subtítulo distinto
de la filtración de agosto (filtración: prohibido), número exacto de reediciones, logotipos o portadas reales.

Ganchos (CRECIMIENTO.md §1 y §11):
  1. "Ge te a seis vende remásters de los rimeiks."              <- ELEGIDO (absurdo, 7 palabras, título en voz)
  2. "Ge te a seis se ríe de The Last of Us."                     (más claro, pero sin nada imposible)
  3. "En Ge te a seis hay un juego remasterizado... otra vez."    (largo, flojo en miniatura)
Bucle: la última frase acaba en "porque" y enlaza con "Ge te a seis vende remásters de los rimeiks."

Own art only: generic game boxes with our own text (no real cover, no logo), a shop shelf, generic cartoon people.
"""
import math
from art import person, bg_neon_city, bg_beach_sunset
from core import ease, wt

TAG = "EASTER EGG #35"

LINES = [
    # Fonética: "Ge te a seis" = GTA 6; "remásters" / "rimeiks" = remasters / remakes; "De Last of As"; "Rocstar".
    "Ge te a seis vende remásters de los rimeiks.",
    "En la estantería de una tienda de videojuegos del juego hay un juego inventado clavado a De Last of As.",
    "Y su colección se llama, literalmente, remásters de los rimeiks.",
    "La prensa lo ve como una broma a tantas reediciones, y lo encontraron los jugadores.",
    "¿Comprarías otra versión más? Comenta y sígueme, porque",
]

GUY = dict(skin="light", hair="short", haircol="#5a3825", shirt="#ffd60a", pants="#1d3557")
GIRL = dict(skin="tan", hair="curly", haircol="#111", shirt="#4df3ff", pants="#3a0ca3")
PINK, CYAN, GOLD, LIME, RED = "#ff4fd8", "#4df3ff", "#ffd60a", "#80ffdb", "#e63946"
FONT = 'font-family="DejaVu Sans" font-weight="bold"'


def badge(x, y, s, txt, fill=GOLD, ink="#111", rot=0.0, fs=72):
    if s <= 0:
        return ""
    w = max(380, fs * 0.72 * len(txt) + 90)
    return (f'<g transform="translate({x},{y}) rotate({rot:.1f}) scale({s:.2f})">'
            f'<rect x="{-w / 2}" y="-70" width="{w}" height="140" rx="70" fill="{fill}" stroke="#111" stroke-width="8"/>'
            f'<text y="{fs // 3}" {FONT} font-size="{fs}" text-anchor="middle" fill="{ink}">{txt}</text></g>')


def gamebox(x, y, s=1.0, label="REMASTER", col="#2d6a4f", rot=0.0):
    """Generic game case with our own text (no real cover art)."""
    if s <= 0:
        return ""
    return (f'<g transform="translate({x},{y}) rotate({rot:.1f}) scale({s:.2f})">'
            f'<rect x="-130" y="-180" width="260" height="360" rx="16" fill="{col}" stroke="#111" stroke-width="8"/>'
            f'<rect x="-130" y="-180" width="260" height="60" rx="10" fill="#111"/>'
            f'<text y="-138" {FONT} font-size="30" text-anchor="middle" fill="#fff">VIDEOJUEGO</text>'
            f'<circle cx="0" cy="10" r="70" fill="rgba(255,255,255,.18)"/>'
            f'<path d="M-40 40 Q0 -60 40 40Z" fill="{LIME}" opacity=".8"/>'
            f'<rect x="-115" y="105" width="230" height="56" rx="10" fill="{GOLD}"/>'
            f'<text y="145" {FONT} font-size="{min(40, int(380 / max(1, len(label))))}" text-anchor="middle" '
            f'fill="#111">{label}</text></g>')


def shelf(y):
    return (f'<rect x="60" y="{y}" width="960" height="34" fill="#8d5524" stroke="#111" stroke-width="6"/>'
            f'<rect x="80" y="{y + 34}" width="24" height="60" fill="#5c3317"/>'
            f'<rect x="976" y="{y + 34}" width="24" height="60" fill="#5c3317"/>')


def stack(x, y, n, t):
    out = ""
    labels = ["ORIGINAL", "REMASTER", "REMAKE", "REMASTER²", "¿OTRO?"]
    cols = ["#2d6a4f", "#1d3557", "#6a040f", "#3a0ca3", "#e76f51"]
    for i in range(n):
        out += gamebox(x + 20 * math.sin(t * 2 + i), y - i * 120, 0.62, labels[i % 5], cols[i % 5], rot=(-1) ** i * 4)
    return out


def s0(t, a, W, D):  # hook: tower of re-releases from frame 0
    n = 3 + min(1, int(t * 1.5))
    return (stack(540, 1720, n, t)
            + person(160, 1700, 0.42, face="shock", hands=((-160, -140), (160, -140)), **GIRL)
            + person(920, 1700, 0.42, flip=True, face="shock", mouth=a if a > 0.05 else None,
                     hands=((-160, -140), (160, -140)), **GUY))


def s1(t, a, W, D):  # shop shelf with an invented game that looks like a famous one
    k = ease((t - wt(W, "inventado", D * 0.55)) / 0.4)
    return (shelf(1000) + gamebox(230, 820, 0.7, "PUZLE", "#457b9d") + gamebox(850, 820, 0.7, "CARRERAS", "#e63946")
            + gamebox(540, 800 - 40 * k, 0.75 + 0.15 * k, "¿TE SUENA?", "#2d6a4f")
            + badge(540, 1300, k, "JUEGO INVENTADO", fill=CYAN, fs=56, rot=-3)
            + person(540, 1760, 0.34, face="smile", mouth=a if a > 0.05 else None, **GUY))


def s2(t, a, W, D):  # the collection name
    k = ease((t - wt(W, "literalmente", D * 0.4)) / 0.4)
    return (gamebox(540, 1000, 1.25, "COLECCIÓN", "#3a0ca3", rot=2 * math.sin(t * 3))
            + badge(540, 1430, k, "REMASTERS", fill=GOLD, fs=80, rot=-3)
            + badge(540, 1600, k, "DE LOS REMAKES", fill=PINK, ink="#fff", fs=64, rot=3))


def s3(t, a, W, D):  # press reads it as a joke; players found it
    k = ease((t - wt(W, "broma", D * 0.4)) / 0.4)
    j = ease((t - wt(W, "jugadores", D * 0.8)) / 0.4)
    return (stack(540, 1300, 5, t)
            + badge(540, 620, k, "¿UNA BROMA?", fill=LIME, fs=64, rot=-4)
            + badge(540, 1560, j, "LO ENCONTRARON LOS JUGADORES", fill="#fff", fs=40, rot=2)
            + person(180, 1760, 0.34, face="joy", **GIRL))


def s4(t, a, W, D):  # CTA, loops back to the tower of boxes
    return (stack(540, 1250, 4, t)
            + badge(540, 640, 1.0, "¿OTRA VERSIÓN MÁS?", fs=52, rot=4 * math.sin(t * 2))
            + person(190, 1680, 0.5, hands=((-170, -60), (170, -60)), **GUY)
            + person(890, 1680, 0.5, flip=True, face="joy", mouth=a if a > 0.05 else None,
                     hands=((-150, 240), (170 + 20 * math.sin(t * 12), -120)), **GIRL))


SCENES = [
    dict(bg=bg_neon_city(35), fn=s0, big="¿OTRA VEZ?", h="GTA 6 vende «remasters de los remakes»",
         sub="Easter egg del juego"),
    dict(bg='<rect width="1080" height="1920" fill="#1d3557"/>', fn=s1, h="Una tienda de Leonida",
         sub="Un juego que te suena"),
    dict(bg='<rect width="1080" height="1920" fill="#10002b"/>', fn=s2, h="El nombre lo dice todo",
         sub="«Remasters of the Remakes»"),
    dict(bg='<rect width="1080" height="1920" fill="#2d6a4f"/>', fn=s3, h="¿Una pulla?", sub="Rockstar no lo comenta"),
    dict(bg=bg_beach_sunset(), fn=s4, h="¿Lo comprarías?", sub="Comenta y sígueme"),
]

META = dict(
    title="GTA 6 vende «remasters de los remakes»",
    thumb="#35 ¿OTRA VEZ?",
    description="GTA 6 vende remasters de los remakes: en la estantería de una tienda de videojuegos del juego hay "
                "un juego inventado clavado a The Last of Us, en una colección llamada \"Remasters of the Remakes\". "
                "La prensa lo ve como una broma a sus muchas reediciones. Es solo decorado: no se puede jugar. Lo "
                "cuentan Kotaku y GameSpot; Rockstar no lo comenta. Easter egg #35 de la serie. Sin spoilers. Arte "
                "propio, sin capturas ni personajes del juego.\n#shorts #gta6 #eastereggs #gtavi #thelastofus",
    tags=["GTA 6", "GTA VI", "GTA 6 easter egg", "The Last of Us", "Remasters of the Remakes", "Naughty Dog",
          "GTA 6 secretos", "easter eggs GTA 6", "Rockstar Games", "remaster"],
    made_for_kids=False,
    pinned="¿Comprarías otra versión? Sí o no en los comentarios. Esta noche, el #36. Y si te gustan las bromas de "
           "Rockstar, mira el #32: los memes de GTA 6 que se ríen de GTA 7.",
    related="Easter egg #32: el meme de GTA 7 (0032-meme-gta-7), otra broma de Rockstar escondida en el juego",
)

facts = [
    ("GTA 6 salió el 19-11-2026 en PS5 y Xbox Series X|S (sin PC anunciado)",
     "ideas.md #2 (Take-Two, resultados 09-11-2026); 0016-0034", "consultado 2026-12-24"),
    ("En una tienda de videojuegos del juego hay un juego inventado ('We Came Together') que parodia The Last of Us",
     "Kotaku (kotaku.com/grand-theft-auto-6-last-of-us-reference-easter-egg-2001000427); GameSpot "
     "(gamespot.com/articles/even-gta-6-is-poking-fun-at-naughty-dogs-lack-of-new-games/); también VGTimes, "
     "BozokMedia", "consultado 2026-12-24 por resúmenes de búsqueda (noviembre 2026)"),
    ("La colección se llama 'Remasters of the Remakes'",
     "Kotaku; GameSpot; VGTimes (titular)", "consultado 2026-12-24"),
    ("Se lee como broma a las reediciones de The Last of Us; es decorado, no jugable; Rockstar no lo comenta",
     "Kotaku ('roasts Naughty Dog for constantly repackaging'); GameSpot ('poking fun')", "consultado 2026-12-24"),
    ("NO usados: tienda/ciudad (Game Horde, Port Gellhorn), subtítulo de la filtración de agosto, número exacto de "
     "reediciones, portadas o logotipos reales", "fuentes menores, filtración o marca", "descartado"),
]
