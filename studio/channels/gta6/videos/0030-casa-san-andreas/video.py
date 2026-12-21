"""EASTER EGG #30 — La casa de GTA 6 que ya salía en San Andreas remasterizado (2021) (juego publicado).

GTA 6 salió el 19-11-2026 (PS5 y Xbox Series X|S). En 2021, en GTA San Andreas de "GTA Trilogy: The Definitive
Edition", un bar con temática de ovnis tenía colgada la foto de una casa que no existía en el mapa de San Andreas; los
fans pensaron que era la primera imagen de GTA 6. Tras el lanzamiento, los jugadores (un miembro de la comunidad que
mapea GTA 6) han encontrado esa misma casa en Leonida: coincide hasta en las plantas y los árboles del jardín. Se entra
por el garaje y dentro hay una pared de conspiraciones con hilos rojos y el mensaje de que todo es "una simulación".
Rockstar no lo ha confirmado.
Prensa seria:
  - Foto en San Andreas DE (2021): GameSpot ("GTA 6 Rumors Are Flying Again, All Because Of This GTA Trilogy
    Photo"), Kotaku ("GTA Trilogy Fans Say They've Found A Clue About GTA 6"), GamesRadar ("GTA fans think this San
    Andreas easter egg is their first look at GTA 6").
  - Casa encontrada en GTA 6: Kotaku ("Turns Out GTA San Andreas Remastered Was Teasing GTA 6 Back In 2021"), VGC
    ("GTA 6 players discover our real first look at the game was likely hidden in a 2021 remaster"), PC Gamer ("The
    5 year-long mystery of the UFO house has finally been solved in GTA 6..."), Game Rant, SVG; también Dexerto,
    Complex.
  - Garaje con pared de conspiraciones / "simulación": PC Gamer ("one NPC knows too much"), Game Rant, SVG
    ("conspiracy theorist's den"), Complex, Dexerto, Keengamer.
Por resúmenes de búsqueda (pcgamer.com, videogameschronicle.com, gamespot.com, gamerant.com no accesibles).
Fuera de la voz: barrio (Belville, Leonard County: lo dan varios, pero no lo pude leer en las dos fuentes serias),
nombre del bar (Lil' Probe'Inn), nombre del descubridor, guiño a "Pepe Silvia" de "Colgados en Filadelfia" (solo
Game Rant como seria), "140 personas idénticas", "dark secret" de Dexerto (tono), si el estudio lo hizo a propósito.

Ganchos (CRECIMIENTO.md §1):
  1. "Esta casa de Ge te a seis ya salía en 2021."           <- ELEGIDO (contradicción temporal, promesa entera)
  2. "La primera imagen de Ge te a seis estaba en otro juego." (más larga, 10 palabras)
  3. "¿Ge te a seis escondido dentro de San Andreas?"          (pregunta, menos concreta)
Bucle: la última frase acaba en "porque" y enlaza con "Esta casa de Ge te a seis ya salía en 2021."

Own art only: a GENERIC cartoon bungalow, a framed photo on a bar wall, a generic flying saucer sign and a cork board
with red strings, all drawn by us. No screenshot, no game character, no logo, no real person.
"""
import math
from art import person, bg_neon_city, bg_beach_sunset
from core import ease, wt

TAG = "EASTER EGG #30"

LINES = [
    # Fonética: "Ge te a seis" = GTA 6; "San Andreas" tal cual; "Rocstar" = Rockstar.
    "Esta casa de Ge te a seis ya salía en 2021.",
    "En San Andreas remasterizado, un bar de ovnis tenía la foto de una casa que no estaba en ese mapa.",
    "Los fans dijeron que era Ge te a seis, y ahora los jugadores la han encontrado en Leonida, igualita.",
    "Y dentro hay sorpresa: en el garaje, una pared de conspiraciones que dice que todo es una simulación.",
    "Rocstar no lo ha confirmado, pero coincide hasta en las plantas del jardín.",
    "¿Qué otro juego esconde una pista? Comenta y sígueme, porque",
]

GUY = dict(skin="dark", hair="short", haircol="#111", shirt="#ffd60a", pants="#1d3557")
GIRL = dict(skin="light", hair="curly", haircol="#6f4518", shirt="#4df3ff", pants="#3a0ca3")
PINK, CYAN, GOLD, LIME, RED = "#ff4fd8", "#4df3ff", "#ffd60a", "#80ffdb", "#e63946"
FONT = 'font-family="DejaVu Sans" font-weight="bold"'


def badge(x, y, s, txt, fill=GOLD, ink="#111", rot=0.0, fs=72):
    if s <= 0:
        return ""
    w = max(380, fs * 0.72 * len(txt) + 90)
    return (f'<g transform="translate({x},{y}) rotate({rot:.1f}) scale({s:.2f})">'
            f'<rect x="{-w / 2}" y="-70" width="{w}" height="140" rx="70" fill="{fill}" stroke="#111" stroke-width="8"/>'
            f'<text y="{fs // 3}" {FONT} font-size="{fs}" text-anchor="middle" fill="{ink}">{txt}</text></g>')


def palm(x, y, s):
    return (f'<g transform="translate({x},{y}) scale({s:.2f})"><path d="M0 0 Q20 -200 -10 -400" stroke="#8d6e63" '
            f'stroke-width="30" fill="none"/><path d="M-10 -400 q-140 -30 -190 60 M-10 -400 q140 -30 190 60 '
            f'M-10 -400 q-60 -110 -170 -90 M-10 -400 q60 -110 170 -90" stroke="#2d6a4f" stroke-width="34" '
            f'fill="none" stroke-linecap="round"/></g>')


def bungalow(x, y, s, garage_open=0.0, sepia=False):
    """Generic cream bungalow with garage, two palms and bushes (our drawing). (x, y) = ground centre."""
    if s <= 0:
        return ""
    wall, roof = ("#e9d8a6", "#9c6644") if sepia else ("#fefae0", "#bc6c25")
    dh = 260 * (1 - garage_open)
    return (f'<g transform="translate({x},{y}) scale({s:.2f})">'
            f'<rect x="-420" y="0" width="840" height="40" fill="{"#b5a07a" if sepia else "#74c69d"}"/>'
            f'<rect x="-360" y="-330" width="720" height="330" fill="{wall}" stroke="#111" stroke-width="8"/>'
            f'<polygon points="-400,-320 0,-470 400,-320" fill="{roof}" stroke="#111" stroke-width="8"/>'
            f'<rect x="-300" y="-240" width="140" height="110" fill="{CYAN if not sepia else "#a3b18a"}" '
            f'stroke="#111" stroke-width="6"/><rect x="-110" y="-250" width="90" height="250" fill="#6f4518" '
            f'stroke="#111" stroke-width="6"/>'
            f'<rect x="40" y="-260" width="290" height="260" fill="#343a40" stroke="#111" stroke-width="6"/>'
            f'<rect x="40" y="-260" width="290" height="{dh:.0f}" fill="#e9ecef" stroke="#111" stroke-width="6"/>'
            + "".join(f'<line x1="40" y1="{-260 + i * 52}" x2="330" y2="{-260 + i * 52}" stroke="#adb5bd" '
                      f'stroke-width="5"/>' for i in range(1, 5) if i * 52 < dh)
            + "".join(f'<ellipse cx="{bx}" cy="-20" rx="60" ry="40" fill="{"#606c38" if sepia else "#2d6a4f"}" '
                      f'stroke="#111" stroke-width="5"/>' for bx in (-330, -200, 380))
            + palm(-470, 20, 1.0) + palm(470, 20, 1.0) + '</g>')


def frame(x, y, s, t=0.0, sepia=True):
    """Framed photo of the bungalow (our drawing)."""
    if s <= 0:
        return ""
    return (f'<g transform="translate({x},{y}) scale({s:.2f}) rotate({2 * math.sin(t * 2):.1f})">'
            f'<rect x="-300" y="-230" width="600" height="460" fill="#6f4518" stroke="#111" stroke-width="10"/>'
            f'<rect x="-260" y="-190" width="520" height="380" fill="{"#f2e8cf" if sepia else "#bde0fe"}"/>'
            f'<g transform="translate(0,150) scale(0.42)">{bungalow(0, 0, 1.0, sepia=sepia)}</g></g>')


def saucer(x, y, s, t=0.0):
    """Generic flying saucer (our drawing)."""
    if s <= 0:
        return ""
    return (f'<g transform="translate({x},{y + 12 * math.sin(t * 3):.0f}) scale({s:.2f})">'
            f'<ellipse cx="0" cy="-40" rx="90" ry="70" fill="{CYAN}" opacity=".85" stroke="#111" stroke-width="6"/>'
            f'<ellipse cx="0" cy="0" rx="220" ry="60" fill="#adb5bd" stroke="#111" stroke-width="8"/>'
            + "".join(f'<circle cx="{c}" cy="5" r="16" fill="{LIME if (i + int(t * 6)) % 2 else GOLD}"/>'
                      for i, c in enumerate((-150, -75, 0, 75, 150)))
            + '</g>')


def year(x, y, s, txt, fill=PINK):
    if s <= 0:
        return ""
    return (f'<g transform="translate({x},{y}) scale({s:.2f})"><rect x="-200" y="-90" width="400" height="180" rx="26" '
            f'fill="{fill}" stroke="#111" stroke-width="8"/><text y="45" {FONT} font-size="130" text-anchor="middle" '
            f'fill="#fff">{txt}</text></g>')


def board(x, y, s, t=0.0, k=1.0):
    """Cork board with notes, photos and red strings (our drawing)."""
    if s <= 0:
        return ""
    pins = [(-260, -180), (-40, -220), (220, -170), (-200, 60), (60, 10), (250, 120), (-60, 190)]
    notes = "".join(f'<rect x="{px - 55}" y="{py - 40}" width="110" height="80" fill="{c}" stroke="#111" '
                    f'stroke-width="4" transform="rotate({(i * 7) % 15 - 7} {px} {py})"/>'
                    for i, ((px, py), c) in enumerate(zip(pins, ("#fff", GOLD, "#fff", LIME, "#fff", PINK, "#fff"))))
    n = int(len(pins) * k)
    strings = "".join(f'<line x1="{pins[i][0]}" y1="{pins[i][1]}" x2="{pins[(i * 3 + 2) % 7][0]}" '
                      f'y2="{pins[(i * 3 + 2) % 7][1]}" stroke="{RED}" stroke-width="6"/>' for i in range(n))
    dots = "".join(f'<circle cx="{px}" cy="{py}" r="12" fill="{RED}" stroke="#111" stroke-width="3"/>'
                   for px, py in pins)
    return (f'<g transform="translate({x},{y}) scale({s:.2f})">'
            f'<rect x="-380" y="-300" width="760" height="600" rx="12" fill="#bc8a5f" stroke="#6f4518" '
            f'stroke-width="18"/>{notes}{strings}{dots}</g>')


def s0(t, a, W, D):  # hook: framed photo + "2021"
    k = ease((t - wt(W, "2021", D * 0.6)) / 0.5)
    return (frame(540, 1150, 1.15, t, sepia=True)
            + year(540, 1520, k, "2021")
            + badge(540, 1720, ease((t - wt(W, "casa", D * 0.2)) / 0.4), "¿LA CASA DE GTA 6?", fs=58, rot=-4)
            + person(900, 1900, 0.32, flip=True, face="shock" if k > 0.5 else "smile",
                     mouth=a if a > 0.05 else None, hands=((-160, -140), (160, -140)), **GIRL))


def s1(t, a, W, D):  # UFO bar in the 2021 remaster, photo on the wall
    k = ease((t - wt(W, "foto", D * 0.5)) / 0.5)
    m = ease((t - wt(W, "mapa", D * 0.85)) / 0.4)
    wall = ('<rect y="560" width="1080" height="1000" fill="#3c096c"/>'
            '<rect y="1560" width="1080" height="360" fill="#6f4518"/>'
            '<rect x="60" y="1500" width="960" height="70" fill="#9c6644" stroke="#111" stroke-width="8"/>')
    return (wall + saucer(300, 820, 0.8 * ease((t - wt(W, "ovnis", D * 0.3)) / 0.4), t)
            + frame(700, 1150, 0.6 + 0.15 * k, t, sepia=True)
            + badge(540, 700, ease((t - wt(W, "San", D * 0.05)) / 0.4), "SAN ANDREAS REMASTER", fill="#fff",
                    fs=46, rot=2)
            + badge(540, 1700, m, "¡NO ESTABA EN EL MAPA!", fill=GOLD, fs=52, rot=-3))


def s2(t, a, W, D):  # photo vs real house in Leonida: identical
    k = ease((t - wt(W, "encontrado", D * 0.5)) / 0.6)
    eq = ease((t - wt(W, "igualita", D * 0.85)) / 0.4)
    return (frame(540, 900, 0.7, t, sepia=True)
            + (f'<text x="540" y="1290" {FONT} font-size="150" text-anchor="middle" fill="{LIME}" '
               f'stroke="#111" stroke-width="6" opacity="{eq:.2f}">=</text>' if eq > 0 else "")
            + bungalow(540, 1640, 0.62 * k)
            + badge(540, 1820, ease((t - wt(W, "Leonida", D * 0.6)) / 0.4), "¡ENCONTRADA EN LEONIDA!", fill=PINK,
                    ink="#fff", fs=50, rot=3)
            + badge(540, 1380, eq, "IGUALITA", fill=GOLD, fs=62, rot=-3))


def s3(t, a, W, D):  # garage opens -> conspiracy board "simulation"
    g = ease((t - wt(W, "garaje", D * 0.4)) / 0.6)
    b = ease((t - wt(W, "conspiraciones", D * 0.55)) / 0.5)
    sim = ease((t - wt(W, "simulación", D * 0.8)) / 0.4)
    return (bungalow(540, 1060, 0.7, garage_open=g)
            + board(540, 1400, 0.8 * b, t, k=b)
            + badge(540, 640, ease((t - wt(W, "sorpresa", D * 0.1)) / 0.4), "¡SORPRESA EN EL GARAJE!", fill=LIME,
                    fs=48, rot=-3)
            + badge(540, 1760, sim, "«TODO ES UNA SIMULACIÓN»", fill=RED, ink="#fff", fs=44, rot=2))


def s4(t, a, W, D):  # Rockstar silent, matches down to the plants
    r = ease((t - wt(W, "Rocstar", D * 0.1)) / 0.4)
    p = ease((t - wt(W, "plantas", D * 0.7)) / 0.4)
    ticks = "".join(f'<g transform="translate({cx},{cy}) scale({p:.2f})"><circle r="46" fill="{LIME}" stroke="#111" '
                    f'stroke-width="6"/><path d="M-22 0 l15 18 l30 -36" stroke="#111" stroke-width="12" '
                    f'fill="none"/></g>' for cx, cy in ((180, 1060), (900, 1060), (330, 1300)) if p > 0)
    return (frame(540, 1120, 0.9, t, sepia=False) + ticks
            + badge(540, 700, r, "PERO ENCAJA...", fill="#fff", fs=56, rot=-2)
            + badge(540, 1620, p, "HASTA LAS PLANTAS", fill=GOLD, fs=56, rot=3)
            + person(540, 1830, 0.3, face="smile", mouth=a if a > 0.05 else None, **GUY))


def s5(t, a, W, D):  # CTA, loops back to the hook image (framed photo)
    return (frame(540, 1060, 0.7, t, sepia=True)
            + badge(540, 740, 1.0, "¿QUÉ OTRA PISTA?", fs=58, rot=4 * math.sin(t * 2))
            + person(220, 1600, 0.6, hands=((-170, -60), (170, -60)), **GUY)
            + person(860, 1600, 0.6, flip=True, face="joy", mouth=a if a > 0.05 else None,
                     hands=((-150, 240), (170 + 20 * math.sin(t * 12), -120)), **GIRL))


SCENES = [
    dict(bg=bg_neon_city(30), fn=s0, big="#30", h="Una foto de 2021", sub="Easter egg del juego"),
    dict(bg='<rect width="1080" height="1920" fill="#240046"/>', fn=s1, h="Un bar de ovnis",
         sub="En San Andreas (2021)"),
    dict(bg='<rect width="1080" height="1920" fill="#48cae4"/>', fn=s2, h="Cinco años después", sub="En Leonida"),
    dict(bg='<rect width="1080" height="1920" fill="#3a0ca3"/>', fn=s3, h="El garaje", sub="Pared de conspiraciones"),
    dict(bg='<rect width="1080" height="1920" fill="#10002b"/>', fn=s4, h="¿Oficial?", sub="Rockstar no lo confirma"),
    dict(bg=bg_beach_sunset(), fn=s5, h="¿Qué otra pista?", sub="Comenta y sígueme"),
]

META = dict(
    title="GTA 6: la casa que ya salía en San Andreas en 2021",
    thumb="#30 ¿UNA FOTO DE 2021?",
    description="GTA 6 tiene una casa que ya salía en 2021: una foto colgada en un bar de ovnis de GTA San Andreas "
                "remasterizado (Trilogy Definitive Edition). Los jugadores de Grand Theft Auto VI la han encontrado en "
                "Leonida, igual hasta en las plantas, y en su garaje hay una pared de conspiraciones que dice que todo "
                "es una simulación. Rockstar Games no lo ha confirmado. Lo cuentan Kotaku, VGC y PC Gamer. Easter egg "
                "#30 de la serie. Sin spoilers de la historia. Arte propio, sin capturas ni personajes del juego.\n"
                "#shorts #gta6 #sanandreas #eastereggs #gtavi",
    tags=["GTA 6", "GTA VI", "GTA 6 easter egg", "GTA San Andreas", "GTA Trilogy Definitive Edition",
          "casa GTA 6 San Andreas", "GTA 6 secretos", "easter eggs GTA 6", "Leonida", "GTA 6 simulación"],
    made_for_kids=False,
    pinned="¿Qué otro juego de Rockstar crees que esconde una pista? Te leo. Mañana, el #31. Y si te gustan los "
           "viajes a otros GTA, mira el #15: el portal al Vice City de 2002.",
    related="Easter egg #15: el portal a Vice City (0015-portal-vice-city), otro puente con un GTA anterior",
)

facts = [
    ("GTA 6 salió el 19-11-2026 en PS5 y Xbox Series X|S (sin PC anunciado)",
     "ideas.md #2 (Take-Two, resultados 09-11-2026); 0016-0029", "consultado 2026-12-21"),
    ("En 2021, en GTA San Andreas de la Trilogy Definitive Edition, un bar con temática de ovnis tenía colgada la foto "
     "de una casa que no existía en San Andreas; los fans pensaron que era GTA 6",
     "GameSpot (gamespot.com/articles/gta-6-rumors-are-flying-again-all-because-of-this-gta-trilogy-photo/"
     "1100-6498217/); Kotaku (kotaku.com/gta-trilogy-fans-say-theyve-found-a-clue-about-gta-6-1848091863); GamesRadar "
     "(gamesradar.com/gta-fans-think-this-san-andreas-easter-egg-is-their-first-look-at-gta-6/)",
     "consultado 2026-12-21 por resúmenes de búsqueda"),
    ("Tras el lanzamiento, los jugadores encontraron esa casa en Leonida; coincide hasta en plantas y árboles",
     "Kotaku (kotaku.com/turns-out-gta-san-andreas-remastered-was-teasing-gta-6-back-in-2021-2000758132); VGC "
     "(videogameschronicle.com/news/gta-6-players-discover-our-real-first-look-at-the-game-was-likely-hidden-in-a-2021-"
     "remaster/); PC Gamer; Game Rant; SVG; también Dexerto, Complex",
     "consultado 2026-12-21 por resúmenes de búsqueda (webs no accesibles desde el entorno)"),
    ("En el garaje hay una pared de conspiraciones con hilos rojos y el mensaje de que todo es una simulación",
     "PC Gamer ('one NPC knows too much'); Game Rant; SVG ('conspiracy theorist's den'); Complex; Dexerto; Keengamer",
     "consultado 2026-12-21 por resúmenes de búsqueda"),
    ("Rockstar no lo ha confirmado", "ninguna confirmación en las búsquedas", "consultado 2026-12-21"),
    ("NO usados: barrio (Belville), nombre del bar, descubridor, Pepe Silvia, '140 personas idénticas', intención",
     "una sola fuente seria o fan", "descartado"),
]
