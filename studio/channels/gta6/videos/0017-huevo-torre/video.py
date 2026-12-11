"""EASTER EGG #17 — Un Easter egg que es literalmente un huevo: el nido en lo alto de la torre (juego publicado).

GTA 6 salió el 19-11-2026 (PS5 y Xbox Series X|S). Los jugadores encontraron en lo alto de una torre de radio/TV de
Vice-Dale County (Leonida) un nido con huevos de colores; si coges uno y lo lanzas desde la torre salta una escena
corta en la que el huevo cae sobre un coche que circula por debajo. Prensa: IBTimes UK ("GTA 6 Easter Egg Is Literally
an Egg, and Throwing It From a Tower Unlocks a Secret Cutscene"), Insider Gaming; también Gfinity, Dexerto (wiki),
Noobfeed, Kami Labs. Guiño: en GTA Vice City (2002) había un huevo de Pascua de chocolate en una sala secreta del
centro (GamesRadar, Sportskeeda; Creative Bloq lo relaciona). Rockstar no lo ha comentado: se dice en voz que lo
encontraron los jugadores. Sin spoilers. Ubicación exacta y qué coche/conductor exacto: fuera (difieren entre medios).

Own art only: a generic lattice tower drawn by us, a nest with coloured eggs, a generic car, a chocolate egg on a
pedestal, generic hosts (0007-0016). No logo, screenshot, game character or real person. Nobody gets hurt: only a
splat on a windscreen.
"""
import math
from art import person, car, bg_neon_city, bg_beach_sunset
from core import ease, wt

TAG = "EASTER EGG"

LINES = [
    # Fonética: "Ge te a seis" = GTA 6; "Rocstar" = Rockstar; "Vais Síti" = Vice City.
    "¡En Ge te a seis hay un huevo de Pascua... que es literalmente un huevo!",
    "Lo encontraron los jugadores: en lo alto de una torre de radio de Leonida hay un nido con huevos de colores.",
    "Subes hasta arriba del todo, coges un huevo... y lo lanzas al vacío.",
    "Y salta una escena secreta: el huevo cae, y cae... ¡y se estampa contra un coche que pasa por debajo!",
    "La prensa lo ve como un guiño: en el Vais Síti de 2002 ya había un huevo de Pascua de chocolate en una sala secreta. "
    "Rocstar no ha dicho nada.",
    "¿Tú lo has lanzado ya? Cuéntamelo en comentarios. ¡Sígueme para más secretos de Leonida!",
]

GUY = dict(skin="tan", hair="short", haircol="#111", shirt="#4df3ff", pants="#1d3557", cap="#ff4fd8")
GIRL = dict(skin="dark", hair="curly", haircol="#1b1b1b", shirt="#ffd60a", pants="#3a0ca3", glasses=True)
PINK, CYAN, GOLD, RED, GREEN, BLUE = "#ff4fd8", "#4df3ff", "#ffd60a", "#e63946", "#2dc653", "#3a86ff"
EGGS = (PINK, CYAN, GOLD, GREEN, BLUE)
FONT = 'font-family="DejaVu Sans" font-weight="bold"'


def badge(x, y, s, txt, fill=GOLD, ink="#111", rot=0.0, fs=72):
    if s <= 0:
        return ""
    w = max(380, fs * 0.72 * len(txt) + 90)
    return (f'<g transform="translate({x},{y}) rotate({rot:.1f}) scale({s:.2f})">'
            f'<rect x="{-w / 2}" y="-70" width="{w}" height="140" rx="70" fill="{fill}" stroke="#111" stroke-width="8"/>'
            f'<text y="{fs // 3}" {FONT} font-size="{fs}" text-anchor="middle" fill="{ink}">{txt}</text></g>')


def egg(x, y, s, col, rot=0.0, choc=False):
    """Simple egg (coloured with stripes, or chocolate)."""
    if s <= 0:
        return ""
    fill = "#6f3b1d" if choc else col
    deco = ('<path d="M-60 -10 q60 -30 120 0" stroke="#8b4a26" stroke-width="10" fill="none"/>' if choc else
            '<path d="M-58 0 l20 -18 l20 18 l20 -18 l20 18 l20 -18 l18 16" stroke="#fff" stroke-width="9" fill="none"/>')
    return (f'<g transform="translate({x},{y}) rotate({rot:.1f}) scale({s:.2f})">'
            f'<ellipse cx="0" cy="0" rx="62" ry="82" fill="{fill}" stroke="#111" stroke-width="6"/>{deco}'
            f'<ellipse cx="-22" cy="-35" rx="12" ry="20" fill="#fff" opacity=".45"/></g>')


def nest(x, y, s, n=5, t=0.0):
    if s <= 0:
        return ""
    eggs = "".join(egg(-110 + i * 55, -40 - 10 * (i % 2), 0.55, EGGS[i % 5], rot=8 * math.sin(t * 3 + i))
                   for i in range(n))
    twigs = "".join(f'<path d="M{-170 + i * 30} {-20 + (i % 3) * 12} q90 {20 - (i % 4) * 12} 180 0" '
                    f'stroke="#7f5539" stroke-width="9" fill="none"/>' for i in range(12))
    return (f'<g transform="translate({x},{y}) scale({s:.2f})">{eggs}'
            f'<ellipse cx="0" cy="10" rx="190" ry="60" fill="#9c6644"/>{twigs}</g>')


def tower(x, top, bottom, w=220, k=1.0):
    """Generic lattice radio tower with a red light (our drawing)."""
    o = [f'<g opacity="{k:.2f}">']
    o.append(f'<path d="M{x - w / 2} {bottom} L{x - 30} {top} L{x + 30} {top} L{x + w / 2} {bottom}" '
             f'fill="none" stroke="#adb5bd" stroke-width="12"/>')
    n = 10
    for i in range(n):
        y1 = bottom - (bottom - top) * i / n
        y2 = bottom - (bottom - top) * (i + 1) / n
        h1 = (w / 2) - (w / 2 - 30) * i / n
        h2 = (w / 2) - (w / 2 - 30) * (i + 1) / n
        o.append(f'<path d="M{x - h1:.0f} {y1:.0f} L{x + h2:.0f} {y2:.0f} M{x + h1:.0f} {y1:.0f} L{x - h2:.0f} {y2:.0f}" '
                 f'stroke="#6c757d" stroke-width="6"/>')
    o.append(f'<rect x="{x - 90}" y="{top - 20}" width="180" height="22" fill="#adb5bd"/>'
             f'<line x1="{x}" y1="{top - 20}" x2="{x}" y2="{top - 160}" stroke="#adb5bd" stroke-width="10"/>'
             f'<circle cx="{x}" cy="{top - 165}" r="16" fill="{RED}"/></g>')
    return "".join(o)


def splat(x, y, s):
    if s <= 0:
        return ""
    drops = "".join(f'<circle cx="{120 * math.cos(i * 1.1):.0f}" cy="{60 * math.sin(i * 1.1):.0f}" r="{18 + 6 * (i % 3)}" '
                    f'fill="#fff3b0"/>' for i in range(8))
    return (f'<g transform="translate({x},{y}) scale({s:.2f})">{drops}'
            f'<ellipse rx="110" ry="55" fill="#fff3b0"/><circle r="38" fill="{GOLD}"/></g>')


def s0(t, a, W, D):  # hook: giant egg pops in the neon city
    k = ease((t - wt(W, "Pascua", D * 0.3)) / 0.5)
    q = ease((t - wt(W, "literalmente", D * 0.7)) / 0.3)
    return (egg(540, 900, 2.6 * k, PINK, rot=6 * math.sin(t * 3))
            + badge(540, 1420, q, "¡ES UN HUEVO DE VERDAD!", fill=GOLD, rot=-5, fs=56)
            + person(220, 1760, 0.4, face="shock" if q > 0.5 else "smile", mouth=a if a > 0.05 else None, **GUY)
            + person(860, 1760, 0.4, flip=True, face="joy" if k > 0.5 else "smile", **GIRL))


def s1(t, a, W, D):  # tower + nest at the top
    k = ease((t - wt(W, "torre", D * 0.35)) / 0.5)
    f = ease((t - wt(W, "nido", D * 0.65)) / 0.4)
    return (tower(700, 520 + 300 * (1 - k), 1500, k=k)
            + nest(700, 480 + 300 * (1 - k), 0.8 * f, t=t)
            + badge(700, 1620, f, "NIDO EN LA TORRE", fill=CYAN, fs=52, rot=-3)
            + person(220, 1840, 0.32, face="smile", mouth=a if a > 0.05 else None,
                     hands=((-150, 240), (170, -160)), **GIRL))


def s2(t, a, W, D):  # climb, grab, throw
    c = ease(t / max(0.1, wt(W, "coges", D * 0.45)))
    g = ease((t - wt(W, "coges", D * 0.45)) / 0.3)
    th = ease((t - wt(W, "lanzas", D * 0.75)) / 0.5)
    ex, ey = 640 + 300 * th, 700 - 220 * th + 500 * th * th
    return (tower(540, 760, 1920)
            + nest(470, 720, 0.6, n=4, t=t)
            + person(600, 1700 - 980 * c, 0.3, face="joy" if g > 0.5 else "smile", mouth=a if a > 0.05 else None,
                     hands=((-185, -110), (185, -110)), **GUY)
            + egg(ex, ey, 0.6 * g, GOLD, rot=360 * th)
            + badge(540, 360, th, "¡AL VACÍO!", fill=PINK, ink="#fff", fs=62, rot=3))


def s3(t, a, W, D):  # secret cutscene: egg falls onto a car
    hit = wt(W, "estampa", D * 0.65)
    f = min(1.0, max(0.0, t / max(0.1, hit)))
    sp = ease((t - hit) / 0.2)
    cx = -200 + 740 * ease(min(1.0, t / max(0.1, hit)))
    return ('<rect x="0" y="1500" width="1080" height="420" fill="#495057"/>'
            '<path d="M0 1710 H1080" stroke="#fff" stroke-width="10" stroke-dasharray="70 50"/>'
            + car(cx, 1600, 0.9, color=CYAN, wheel_rot=-t * 600)
            + (egg(cx + 40, 200 + 1250 * f * f, 0.5, GOLD, rot=720 * f) if sp <= 0 else "")
            + splat(cx + 40, 1460, 1.2 * sp)
            + badge(540, 400, ease(t / 0.4), "ESCENA SECRETA", fill="#fff", fs=60, rot=-2)
            + badge(540, 600, sp, "¡PLAF!", fill=GOLD, fs=90, rot=4))


def s4(t, a, W, D):  # Vice City 2002 nod: chocolate egg on a pedestal
    k = ease((t - wt(W, "2002", D * 0.3)) / 0.4)
    r = ease((t - wt(W, "Rocstar", D * 0.8)) / 0.3)
    return ('<rect x="340" y="1020" width="400" height="80" fill="#dee2e6" stroke="#111" stroke-width="6"/>'
            '<rect x="400" y="1100" width="280" height="260" fill="#ced4da" stroke="#111" stroke-width="6"/>'
            + egg(540, 860, 2.0 * k, "#6f3b1d", choc=True)
            + badge(540, 520, k, "GUIÑO A 2002", fill=PINK, ink="#fff", fs=60, rot=-3)
            + badge(540, 1480, r, "ROCKSTAR NO LO COMENTA", fill="#fff", fs=46, rot=2)
            + person(860, 1840, 0.32, flip=True, face="smile", mouth=a if a > 0.05 else None,
                     hands=((-185, -110), (185, -110)), **GIRL))


def s5(t, a, W, D):  # beach CTA
    return (car(-300 + 1680 * ((t * 0.25) % 1), 1830, 0.55, color=PINK, wheel_rot=-t * 600)
            + badge(540, 1150, 1.0, "¿LO HAS LANZADO?", fs=60, rot=4 * math.sin(t * 2))
            + egg(540, 900, 1.2, GOLD, rot=10 * math.sin(t * 3))
            + person(220, 1600, 0.6, hands=((-170, -60), (170, -60)), **GUY)
            + person(860, 1600, 0.6, flip=True, face="joy", mouth=a if a > 0.05 else None,
                     hands=((-150, 240), (170 + 20 * math.sin(t * 12), -120)), **GIRL))


SCENES = [
    dict(bg=bg_neon_city(46), fn=s0, big="🥚", h="Un huevo de verdad", sub="Easter egg del juego"),
    dict(bg='<rect width="1080" height="1920" fill="#1d3557"/>', fn=s1, h="Nido en la torre", sub="Lo hallaron los jugadores"),
    dict(bg='<rect width="1080" height="1920" fill="#457b9d"/>', fn=s2, h="Sube y lánzalo", sub="Desde lo más alto"),
    dict(bg='<rect width="1080" height="1920" fill="#a8dadc"/>', fn=s3, h="Escena secreta", sub="¡Plaf!"),
    dict(bg='<rect width="1080" height="1920" fill="#240046"/>', fn=s4, h="Guiño a Vice City", sub="Huevo de chocolate, 2002"),
    dict(bg=bg_beach_sunset(), fn=s5, h="¿Lo has lanzado?", sub="Sígueme: más de Leonida"),
]

META = dict(
    title="El Easter egg de GTA 6 que es un huevo de verdad #shorts",
    thumb="¡UN HUEVO DE VERDAD!",
    description="Los jugadores de Grand Theft Auto VI han encontrado un nido con huevos de colores en lo alto de una "
                "torre de radio de Leonida: si coges un huevo y lo lanzas desde arriba, salta una escena secreta en la "
                "que cae sobre un coche. La prensa lo ve como un guiño al huevo de Pascua de chocolate escondido en "
                "GTA Vice City (2002). Lo cuentan medios como IBTimes UK e Insider Gaming; Rockstar Games no lo ha "
                "comentado. Sin spoilers. Arte propio, sin capturas ni personajes del juego. "
                "#gta6 #gtavi #eastereggs #secretos #vicecity",
    tags=["GTA 6", "GTA VI", "GTA 6 easter egg", "GTA 6 huevo", "GTA 6 torre", "GTA 6 secretos",
          "easter eggs GTA 6", "Vice City", "Leonida", "GTA 6 curiosidades", "GTA 6 escena secreta"],
    made_for_kids=False,
)

facts = [
    ("GTA 6 salió el 19-11-2026 en PS5 y Xbox Series X|S (sin PC anunciado)",
     "ideas.md #2 (Take-Two, resultados 09-11-2026); 0016", "consultado 2026-12-10"),
    ("En lo alto de una torre de radio/TV de Vice-Dale County (Leonida) hay un nido con huevos de colores; si lanzas un "
     "huevo desde la torre salta una escena corta en la que cae sobre un vehículo que pasa por debajo",
     "IBTimes UK, 'GTA 6 Easter Egg Is Literally an Egg, and Throwing It From a Tower Unlocks a Secret Cutscene' "
     "(ibtimes.co.uk/gta-6-player-discovers-literal-easter-egg-leonida-1833342); Insider Gaming "
     "(insider-gaming.com/gta-6-easter-egg-throw); también Gfinity, Dexerto (wiki), Noobfeed, Kami Labs",
     "consultado 2026-12-11 por resúmenes de búsqueda (webs no accesibles desde la sesión)"),
    ("En GTA Vice City (2002) había un huevo de Pascua de chocolate en una sala secreta del centro (Downtown); la prensa "
     "relaciona el huevo de GTA 6 con ese guiño",
     "GamesRadar ('Top 10 Grand Theft Auto secrets'), Sportskeeda, gta.wiki; Creative Bloq ('continúa un gag de Vice "
     "City')", "consultado 2026-12-11 por resúmenes de búsqueda"),
    ("Lo encontraron los jugadores (difundido hacia el 18-11-2026, post de xGarbett en X según un resumen); Rockstar no "
     "lo ha comentado", "resúmenes de búsqueda", "consultado 2026-12-11; fecha y descubridor NO usados en voz"),
    ("NO usados: ubicación exacta (Bluegrass/Hamlet según Dexterto; IBTimes: no establecida), qué coche y conductor "
     "(parabrisas de descapotable según Gfinity), si da premio, paracaídas extra (IGGM), tiempo de subida",
     "prensa", "descartado: difiere entre medios"),
]
