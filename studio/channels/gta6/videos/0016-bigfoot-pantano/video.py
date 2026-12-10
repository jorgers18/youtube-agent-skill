"""EASTER EGG #16 — El Bigfoot de GTA 6: el "Skunk Ape" de los pantanos de Leonida (dentro del juego publicado).

GTA 6 salió el 19-11-2026 (PS5 y Xbox Series X|S). Los jugadores encontraron en el juego un "Skunk Ape", la versión de
Bigfoot del folclore de Florida (criatura peluda y apestosa de los pantanos), que se puede avistar en mundo abierto en
las zonas pantanosas de Leonida sin hacer misiones; unos carteles llevan a misiones secundarias opcionales con un
personaje llamado Kirk. Prensa: PC Gamer (guía de avistamiento), Vice ("GTA 6 bigfoot explained"), también Dexerto,
Dread Central, GTA Base. Rockstar no lo ha comentado: se dice en voz que lo encontraron los jugadores. Sin spoilers de
las misiones ni del final; ubicación exacta fuera (difiere entre medios).

Own art only: a swamp drawn by us, a generic hairy silhouette with glowing eyes, a stink cloud, a generic
"missing/sighting" flyer with a question mark, generic hosts (0007-0015). No logo, screenshot, game character or
real person. No violence: nobody shoots, they only look and take a photo.
"""
import math
from art import person, car, bg_neon_city, bg_beach_sunset
from core import ease, wt

TAG = "EASTER EGG"

LINES = [
    # Fonética: "Ge te a seis" = GTA 6; "Rocstar" = Rockstar.
    "¡En Ge te a seis hay un Bigfoot escondido en los pantanos!",
    "Lo encontraron los jugadores. Se llama Skunk Ape: el simio mofeta, una leyenda real de los pantanos de Florida.",
    "Dicen que es peludo, enorme... y que huele fatal. Y en el juego aparece en las zonas pantanosas de Leonida.",
    "No hace falta pasarse misiones: puedes toparte con él paseando. Y unos carteles te llevan a misiones secundarias.",
    "Rocstar no ha dicho nada oficial. Pero los medios ya publican guías para verlo.",
    "¿Te lo has cruzado ya? Cuéntamelo en comentarios. ¡Sígueme para más secretos de Leonida!",
]

GUY = dict(skin="tan", hair="short", haircol="#111", shirt="#4df3ff", pants="#1d3557", cap="#ff4fd8")
GIRL = dict(skin="dark", hair="curly", haircol="#1b1b1b", shirt="#ffd60a", pants="#3a0ca3", glasses=True)
PINK, CYAN, GOLD, RED, GREEN, BLUE = "#ff4fd8", "#4df3ff", "#ffd60a", "#e63946", "#2dc653", "#3a86ff"
FONT = 'font-family="DejaVu Sans" font-weight="bold"'


def badge(x, y, s, txt, fill=GOLD, ink="#111", rot=0.0, fs=72):
    if s <= 0:
        return ""
    w = max(380, fs * 0.72 * len(txt) + 90)
    return (f'<g transform="translate({x},{y}) rotate({rot:.1f}) scale({s:.2f})">'
            f'<rect x="{-w / 2}" y="-70" width="{w}" height="140" rx="70" fill="{fill}" stroke="#111" stroke-width="8"/>'
            f'<text y="{fs // 3}" {FONT} font-size="{fs}" text-anchor="middle" fill="{ink}">{txt}</text></g>')


def swamp(t, k=1.0):
    """Swamp drawn by us: dark water, reeds, mossy trees."""
    o = [f'<g opacity="{k:.2f}">',
         '<rect x="0" y="1180" width="1080" height="740" fill="#1b3a2f"/>']
    for i in range(6):
        y = 1260 + i * 110
        o.append(f'<path d="M0 {y} Q270 {y - 18 + 10 * math.sin(t * 2 + i)} 540 {y} T1080 {y}" fill="none" '
                 f'stroke="#2d6a4f" stroke-width="6" opacity=".6"/>')
    for x, h in ((80, 700), (300, 560), (820, 640), (1010, 760)):
        o.append(f'<rect x="{x - 22}" y="{1200 - h}" width="44" height="{h}" fill="#3e2c23"/>'
                 f'<ellipse cx="{x}" cy="{1200 - h}" rx="150" ry="90" fill="#2d6a4f"/>'
                 f'<path d="M{x - 90} {1230 - h} q10 120 -10 220 M{x + 60} {1230 - h} q-10 140 12 260" '
                 f'stroke="#74c69d" stroke-width="8" fill="none" opacity=".7"/>')
    for i in range(14):
        x = 30 + i * 78
        sw = 8 * math.sin(t * 2 + i)
        o.append(f'<path d="M{x} 1240 q{sw:.1f} -90 {10 + sw:.1f} -170" stroke="#95d5b2" stroke-width="7" fill="none"/>')
    o.append('</g>')
    return "".join(o)


def ape(x, y, s, t, eyes=1.0, blur=0.0):
    """Generic hairy silhouette with glowing eyes (our drawing, not from the game)."""
    if s <= 0:
        return ""
    sway = 4 * math.sin(t * 3)
    fur = "".join(f'<path d="M{-110 + i * 22} {-140 + (i % 3) * 30} l-14 34" stroke="#2b1d14" stroke-width="8"/>'
                  for i in range(11))
    return (f'<g transform="translate({x},{y}) rotate({sway:.1f}) scale({s:.2f})" opacity="{1 - blur:.2f}">'
            f'<ellipse cx="0" cy="0" rx="150" ry="230" fill="#4a3426"/>'
            f'<circle cx="0" cy="-260" r="95" fill="#4a3426"/>'
            f'<path d="M-140 -60 Q-230 60 -190 220" stroke="#4a3426" stroke-width="70" fill="none" stroke-linecap="round"/>'
            f'<path d="M140 -60 Q230 60 190 220" stroke="#4a3426" stroke-width="70" fill="none" stroke-linecap="round"/>'
            f'<rect x="-110" y="190" width="80" height="170" rx="40" fill="#4a3426"/>'
            f'<rect x="30" y="190" width="80" height="170" rx="40" fill="#4a3426"/>{fur}'
            f'<circle cx="-35" cy="-270" r="16" fill="{GOLD}" opacity="{eyes:.2f}"/>'
            f'<circle cx="35" cy="-270" r="16" fill="{GOLD}" opacity="{eyes:.2f}"/></g>')


def stink(x, y, s, t):
    """Green stink cloud with wavy lines."""
    if s <= 0:
        return ""
    waves = "".join(f'<path d="M{-80 + i * 60} 40 q20 -40 0 -80 q-20 -40 0 -80" stroke="{GREEN}" stroke-width="10" '
                    f'fill="none" opacity="{0.5 + 0.4 * math.sin(t * 4 + i):.2f}"/>' for i in range(4))
    return (f'<g transform="translate({x},{y - 20 * math.sin(t * 2):.1f}) scale({s:.2f})">'
            f'<circle cx="-60" cy="-160" r="70" fill="#80ed99" opacity=".35"/>'
            f'<circle cx="40" cy="-190" r="90" fill="#80ed99" opacity=".35"/>{waves}</g>')


def flyer(x, y, s, rot=0.0):
    """Generic paper flyer with a question mark and a footprint (no game text)."""
    if s <= 0:
        return ""
    foot = ('<ellipse cx="0" cy="40" rx="55" ry="85" fill="#4a3426"/>'
            + "".join(f'<circle cx="{-45 + i * 22}" cy="-60" r="13" fill="#4a3426"/>' for i in range(5)))
    return (f'<g transform="translate({x},{y}) rotate({rot:.1f}) scale({s:.2f})">'
            f'<rect x="-190" y="-260" width="380" height="500" fill="#fefae0" stroke="#111" stroke-width="8"/>'
            f'<circle cx="0" cy="-250" r="14" fill="{RED}"/>'
            f'<text y="-150" {FONT} font-size="64" text-anchor="middle" fill="#111">¿LO HAS VISTO?</text>'
            f'<g transform="translate(0,40)">{foot}</g>'
            f'<text y="210" {FONT} font-size="90" text-anchor="middle" fill="{RED}">?</text></g>')


def camera(x, y, s, flash=0.0):
    if s <= 0:
        return ""
    return (f'<g transform="translate({x},{y}) scale({s:.2f})">'
            f'<rect x="-110" y="-70" width="220" height="140" rx="20" fill="#343a40" stroke="#111" stroke-width="6"/>'
            f'<circle r="45" fill="#111"/><circle r="28" fill="{CYAN}"/>'
            f'<rect x="50" y="-95" width="45" height="25" fill="#343a40"/>'
            f'<circle r="260" fill="#fff" opacity="{flash:.2f}"/></g>')


def s0(t, a, W, D):  # hook: neon city, silhouette pops up
    k = ease((t - wt(W, "Bigfoot", D * 0.3)) / 0.5)
    q = ease((t - wt(W, "pantanos", D * 0.75)) / 0.3)
    return (ape(540, 900, 0.9 * k, t)
            + badge(540, 1420, q, "¿BIGFOOT EN GTA 6?", fill=PINK, ink="#fff", rot=-5, fs=62)
            + person(220, 1760, 0.4, face="shock" if k > 0.5 else "smile", mouth=a if a > 0.05 else None, **GUY)
            + person(860, 1760, 0.4, flip=True, face="shock" if q > 0.5 else "smile", **GIRL))


def s1(t, a, W, D):  # swamp + name of the legend
    k = ease((t - wt(W, "Skunk", D * 0.35)) / 0.4)
    f = ease((t - wt(W, "leyenda", D * 0.6)) / 0.4)
    return (swamp(t)
            + badge(540, 1380, k, "SKUNK APE", fill=GREEN, ink="#fff", fs=76, rot=-3)
            + badge(540, 1560, f, "LEYENDA DE FLORIDA", fill=GOLD, fs=56, rot=2)
            + ape(760, 1100, 0.6 * k, t, eyes=1.0, blur=0.35)
            + person(220, 1840, 0.32, face="smile", mouth=a if a > 0.05 else None,
                     hands=((-150, 240), (170, -160)), **GIRL))


def s2(t, a, W, D):  # hairy, huge, smelly
    s = ease((t - wt(W, "peludo", D * 0.2)) / 0.4)
    h = ease((t - wt(W, "huele", D * 0.5)) / 0.4)
    return (swamp(t, 0.6) + ape(540, 1050, 0.85 * s, t) + stink(560, 860, 1.2 * h, t)
            + badge(540, 1500, h, "¡QUÉ PESTE!", fill=GREEN, ink="#fff", fs=62, rot=3)
            + person(860, 1830, 0.32, flip=True, face="shock" if h > 0.5 else "smile", mouth=a if a > 0.05 else None,
                     hands=((-185, -110), (185, -110)), **GUY))


def s3(t, a, W, D):  # free roam encounter + flyers
    w = ease(t / 0.5)
    fl = ease((t - wt(W, "carteles", D * 0.6)) / 0.4)
    flash = max(0.0, 1 - abs(t - wt(W, "paseando", D * 0.4) - 0.3) * 4)
    return (swamp(t) + ape(820, 1050, 0.45 * w, t, blur=0.2)
            + camera(300, 760, w * (1 - fl), flash=flash)
            + flyer(330, 760, fl, rot=-6)
            + badge(540, 1360, fl, "MISIONES SECUNDARIAS", fill=CYAN, fs=50, rot=-2)
            + person(220, 1830, 0.32, face="joy", mouth=a if a > 0.05 else None, **GIRL))


def s4(t, a, W, D):  # not official, press guides
    r = ease((t - wt(W, "oficial", D * 0.35)) / 0.3)
    g = ease((t - wt(W, "guías", D * 0.75)) / 0.3)
    return (ape(540, 760, 0.7, t, blur=0.4)
            + badge(540, 1150, r, "ROCKSTAR NO LO COMENTA", fill="#fff", fs=46, rot=2)
            + badge(540, 1330, g, "LO HALLARON LOS JUGADORES", fill=GOLD, fs=44, rot=-2)
            + person(540, 1820, 0.34, face="smile", mouth=a if a > 0.05 else None,
                     hands=((-185, -110), (185, -110)), **GUY))


def s5(t, a, W, D):  # beach CTA
    return (car(-300 + 1680 * ((t * 0.25) % 1), 1830, 0.55, color=GREEN, wheel_rot=-t * 600)
            + badge(540, 1150, 1.0, "¿TE LO HAS CRUZADO?", fs=58, rot=4 * math.sin(t * 2))
            + person(220, 1600, 0.6, hands=((-170, -60), (170, -60)), **GUY)
            + person(860, 1600, 0.6, flip=True, face="joy", mouth=a if a > 0.05 else None,
                     hands=((-150, 240), (170 + 20 * math.sin(t * 12), -120)), **GIRL))


SCENES = [
    dict(bg=bg_neon_city(45), fn=s0, big="👣", h="Bigfoot en GTA 6", sub="Easter egg del juego"),
    dict(bg='<rect width="1080" height="1920" fill="#0b2a22"/>', fn=s1, h="El Skunk Ape", sub="Lo hallaron los jugadores"),
    dict(bg='<rect width="1080" height="1920" fill="#132a13"/>', fn=s2, h="Peludo y apestoso", sub="Pantanos de Leonida"),
    dict(bg='<rect width="1080" height="1920" fill="#081c15"/>', fn=s3, h="Sin misiones", sub="Paseando te lo cruzas"),
    dict(bg='<rect width="1080" height="1920" fill="#240046"/>', fn=s4, h="Nada oficial", sub="Guías en la prensa"),
    dict(bg=bg_beach_sunset(), fn=s5, h="¿Lo has visto?", sub="Sígueme: más de Leonida"),
]

META = dict(
    title="GTA 6 esconde un Bigfoot en sus pantanos #shorts",
    thumb="¿BIGFOOT EN GTA 6?",
    description="Los jugadores de Grand Theft Auto VI han encontrado un Skunk Ape, el \"simio mofeta\" de las leyendas "
                "de los pantanos de Florida, la versión local de Bigfoot. Aparece en las zonas pantanosas de Leonida "
                "sin necesidad de pasarse misiones, y unos carteles llevan a misiones secundarias opcionales. Lo "
                "cuentan medios como PC Gamer y Vice; Rockstar Games no lo ha comentado. Sin spoilers de la historia. "
                "Arte propio, sin capturas ni personajes del juego. #gta6 #gtavi #bigfoot #eastereggs #secretos",
    tags=["GTA 6", "GTA VI", "GTA 6 easter egg", "GTA 6 Bigfoot", "GTA 6 Skunk Ape", "GTA 6 secretos",
          "easter eggs GTA 6", "Skunk Ape", "Leonida", "GTA 6 curiosidades", "GTA 6 pantanos"],
    made_for_kids=False,
)

facts = [
    ("GTA 6 salió el 19-11-2026 en PS5 y Xbox Series X|S (sin PC anunciado)",
     "Al Jazeera (19-11-2026); ideas.md #2 (Take-Two, resultados 09-11-2026)", "consultado 2026-12-10 por resumen de búsqueda"),
    ("En el juego hay un Skunk Ape (versión de Bigfoot) en los pantanos de Leonida; encuentro en mundo abierto sin "
     "misiones previas; unos carteles llevan a misiones secundarias opcionales (personaje Kirk)",
     "PC Gamer, 'Where to have a bona fide bigfoot (skunk ape) sighting in GTA 6' "
     "(pcgamer.com/games/grand-theft-auto/gta-6-bigfoot-location-skunk-ape); Vice, 'GTA 6 Bigfoot explained: what is "
     "Skunk Ape' (vice.com/en/article/gta-6-bigfoot-explained-what-is-skunkape); también Dexerto (wiki), Dread Central, "
     "GTA Base, PowerPyx", "consultado 2026-12-10 por resúmenes de búsqueda (webs no accesibles desde la sesión)"),
    ("El Skunk Ape es una criatura del folclore de Florida: peluda, grande y de olor fuerte", "conocimiento general; Vice "
     "(titular 'what is Skunk Ape')", "consultado 2026-12-10"),
    ("Rockstar no lo ha comentado (Kami Labs: sin declaración de Rockstar)", "resúmenes de búsqueda", "consultado 2026-12-10"),
    ("NO usados: ubicación exacta (PC Gamer: frente a Gambit Bay; otros: Cottonmouth Lake / Grassrivers), quién lo vio "
     "primero, desenlace de las misiones de Kirk, cualquier filtración (GameSpot 2023 sobre la filtración)",
     "prensa", "descartado"),
]
