"""EASTER EGG #28 — El deportivo verde de Fast & Furious escondido en Vice City (juego publicado).

GTA 6 salió el 19-11-2026 (PS5 y Xbox Series X|S). Los jugadores encontraron en el garaje de una villa de Vespucci
Island (Rialto Islands, Vice City) un Maibatsu '97 Penumbra verde, parodia del Mitsubishi Eclipse que conducía Brian
O'Conner (Paul Walker) en la primera "The Fast and the Furious" (2001). Se puede coger desde que el mapa está abierto,
sin misión. La prensa lo lee como homenaje a Paul Walker. Rockstar no lo ha confirmado.
Prensa seria: VGC (guía "GTA 6: Find and steal Paul Walker's car, a Fast & Furious reference") e Insider Gaming
("paul-walker-gta-6-easter-egg"), por resúmenes de búsqueda; GamesRadar según ideas.md #26 (alternativa no usada);
también BGR, GIGA, Analytics Insight, Fandomwire, GTA Base.
Fuera: matrícula ("HAD YOU", solo Fandomwire), referencia a Toy Story en el maletero (solo Fandomwire/Critical Hits),
año del modelo (95 o 97 según fuente), cómo registrarlo (Moses, cap. 2: solo VGTimes/guías), precio de registro,
cómo se entra en el garaje (difiere: puerta forzada o verja automática).

Ganchos (CRECIMIENTO.md §1):
  1. "El coche verde de Fast and Fiúrius, escondido en Vais Síti."  <- ELEGIDO (promesa entera, 9 palabras, buscable)
  2. "Este coche verde no debería estar en Ge te a seis."           ("no debería existir", sin la peli)
  3. "¿Pol Uóker en Ge te a seis? Casi."                            (pregunta, roza persona real)
Bucle: la última frase acaba en "porque sí:" y enlaza con "El coche verde de Fast and Fiúrius, escondido en Vais Síti."

Own art only: a GENERIC green cartoon sports car (art.car), a villa garage and a film clapper drawn by us. No
screenshot, no game character, no logo (ni del Maibatsu ni de la película), no real person drawn.
"""
import math
from art import person, car, bg_neon_city, bg_beach_sunset
from core import ease, wt

TAG = "EASTER EGG #28"

LINES = [
    # Fonética: "Fast and Fiúrius" = Fast & Furious; "Vais Síti" = Vice City; "Ge te a seis" = GTA 6;
    # "Pol Uóker" = Paul Walker; "Rocstar" = Rockstar.
    "El coche verde de Fast and Fiúrius, escondido en Vais Síti.",
    "Los jugadores de Ge te a seis lo encontraron en el garaje de una villa, en una isla de Vais Síti.",
    "Es un deportivo verde de los noventa, calcado al de Brian, el personaje de Pol Uóker en la primera película.",
    "Y hay premio: no hace falta ninguna misión, te lo puedes llevar en cuanto se abre el mapa.",
    "Rocstar no lo ha confirmado, pero la prensa lo ve como un homenaje a Pol Uóker.",
    "¿Qué otro coche de película meterías tú? Comenta y sígueme, porque sí:",
]

GUY = dict(skin="tan", hair="short", haircol="#111", shirt="#ffd60a", pants="#1d3557")
GIRL = dict(skin="light", hair="long", haircol="#9c6644", shirt="#4df3ff", pants="#3a0ca3", glasses=True)
PINK, CYAN, GOLD, LIME, RED = "#ff4fd8", "#4df3ff", "#ffd60a", "#80ffdb", "#e63946"
GREEN = "#38b000"
FONT = 'font-family="DejaVu Sans" font-weight="bold"'


def badge(x, y, s, txt, fill=GOLD, ink="#111", rot=0.0, fs=72):
    if s <= 0:
        return ""
    w = max(380, fs * 0.72 * len(txt) + 90)
    return (f'<g transform="translate({x},{y}) rotate({rot:.1f}) scale({s:.2f})">'
            f'<rect x="{-w / 2}" y="-70" width="{w}" height="140" rx="70" fill="{fill}" stroke="#111" stroke-width="8"/>'
            f'<text y="{fs // 3}" {FONT} font-size="{fs}" text-anchor="middle" fill="{ink}">{txt}</text></g>')


def tuner(x, y, s, t=0.0, flip=False, spin=0.0, glow=0.0):
    """Generic green tuner car: art.car + our own swoosh decals and spoiler (no brand)."""
    if s <= 0:
        return ""
    g = (f'<ellipse cx="{x}" cy="{y - 20 * s}" rx="{360 * s:.0f}" ry="{170 * s:.0f}" fill="{GOLD}" '
         f'opacity="{0.35 * glow:.2f}"/>') if glow > 0 else ""
    sx = -s if flip else s
    deco = (f'<g transform="translate({x},{y}) scale({sx},{s})">'
            f'<path d="M-230 -10 Q-120 -60 -20 -20 Q60 10 160 -40" stroke="#111" stroke-width="16" fill="none"/>'
            f'<path d="M-200 14 Q-90 -30 10 6 Q90 30 200 -12" stroke="#ccff33" stroke-width="10" fill="none"/>'
            f'<rect x="-280" y="-95" width="20" height="45" fill="#111"/><rect x="-300" y="-105" width="90" height="16" '
            f'rx="6" fill="#111"/></g>')
    return g + car(x, y, s, color=GREEN, kind="sport", flip=flip, wheel_rot=spin, lights=True) + deco


def garage(open_=1.0):
    """Villa garage with a roll-up door that opens (our drawing). Door opening spans x 240-840, y 900-1500."""
    door_h = 600 * (1 - open_)
    slats = "".join(f'<line x1="240" y1="{900 + i * 60}" x2="840" y2="{900 + i * 60}" stroke="#adb5bd" stroke-width="6"/>'
                    for i in range(int(door_h // 60) + 1) if i * 60 < door_h)
    return (f'<rect x="120" y="640" width="840" height="900" fill="#fefae0" stroke="#111" stroke-width="12"/>'
            f'<polygon points="80,650 540,460 1000,650" fill="#e76f51" stroke="#111" stroke-width="12"/>'
            f'<rect x="240" y="900" width="600" height="600" fill="#343a40"/>'
            f'<rect x="240" y="900" width="600" height="{door_h:.0f}" fill="#f8f9fa" stroke="#111" stroke-width="8"/>'
            f'{slats}<rect x="150" y="1540" width="780" height="40" fill="#adb5bd"/>'
            + "".join(f'<g transform="translate({px},1540)"><rect x="-12" y="-300" width="24" height="300" fill="#8d6e63"/>'
                      f'<path d="M0 -300 q-90 -20 -130 30 M0 -300 q90 -20 130 30 M0 -300 q-40 -70 -110 -60 '
                      f'M0 -300 q40 -70 110 -60" stroke="#2d6a4f" stroke-width="26" fill="none" stroke-linecap="round"/></g>'
                      for px in (60, 1020)))


def clapper(x, y, s, t=0.0):
    """Generic film clapperboard (our drawing)."""
    if s <= 0:
        return ""
    ang = -18 * abs(math.sin(t * 4))
    stripes = "".join(f'<polygon points="{-150 + 60 * i},0 {-120 + 60 * i},0 {-90 + 60 * i},-50 {-120 + 60 * i},-50" '
                      f'fill="#fff"/>' for i in range(5))
    return (f'<g transform="translate({x},{y}) scale({s:.2f})">'
            f'<rect x="-160" y="0" width="320" height="220" rx="12" fill="#212529" stroke="#111" stroke-width="8"/>'
            f'<rect x="-130" y="60" width="260" height="14" fill="#fff"/><rect x="-130" y="110" width="200" height="14" '
            f'fill="#fff"/><rect x="-130" y="160" width="230" height="14" fill="#fff"/>'
            f'<g transform="rotate({ang:.1f} -160 0)"><rect x="-160" y="-50" width="320" height="50" fill="#212529" '
            f'stroke="#111" stroke-width="8"/>{stripes}</g></g>')


def s0(t, a, W, D):  # hook: green car glowing in Vice City at night
    k = ease((t - wt(W, "verde", D * 0.3)) / 0.5)
    return (tuner(540, 1250, 0.95 + 0.15 * k, t, spin=t * 200, glow=k)
            + badge(540, 760, ease((t - wt(W, "Fiúrius", D * 0.4)) / 0.4), "¿EL COCHE DE FAST & FURIOUS?", fs=46,
                    rot=-4)
            + badge(540, 1500, ease((t - wt(W, "escondido", D * 0.7)) / 0.4), "EN VICE CITY", fill=PINK, ink="#fff",
                    fs=60, rot=3)
            + person(900, 1880, 0.36, flip=True, face="shock" if k > 0.5 else "smile",
                     mouth=a if a > 0.05 else None, hands=((-160, -140), (160, -140)), **GIRL))


def s1(t, a, W, D):  # villa garage on an island opens
    k = ease((t - wt(W, "garaje", D * 0.4)) / 0.8)
    sky = (f'<rect width="1080" height="1920" fill="#ffafcc"/><circle cx="860" cy="300" r="110" fill="{GOLD}"/>'
           f'<rect y="1560" width="1080" height="360" fill="#48cae4"/>')
    return (sky + garage(k)
            + (tuner(540, 1400, 0.95, t, glow=k) if k > 0.3 else "")
            + garage_mask(k)
            + badge(540, 400, ease((t - wt(W, "jugadores", D * 0.1)) / 0.4), "LO HALLARON LOS JUGADORES",
                    fill="#fff", fs=46, rot=2)
            + badge(540, 1700, ease((t - wt(W, "isla", D * 0.7)) / 0.4), "UNA ISLA DE VICE CITY", fill=PINK,
                    ink="#fff", fs=54, rot=-3)
            + person(160, 1880, 0.33, face="joy", mouth=a if a > 0.05 else None,
                     hands=((-150, -120), (150, -120)), **GUY))


def garage_mask(k):
    """Redraw the closing part of the door over the car while it rolls up."""
    h = 600 * (1 - k)
    return (f'<rect x="240" y="900" width="600" height="{h:.0f}" fill="#f8f9fa" stroke="#111" stroke-width="8"/>'
            if h > 1 else "")


def s2(t, a, W, D):  # film reference: clapper + car side by side
    k = ease((t - wt(W, "calcado", D * 0.4)) / 0.5)
    road = (f'<rect y="1300" width="1080" height="620" fill="#495057"/>'
            + "".join(f'<rect x="{(x - t * 600) % 1300 - 160:.0f}" y="1590" width="140" height="22" fill="{GOLD}"/>'
                      for x in range(0, 1300, 260)))
    return (road
            + clapper(540, 360, 1.1, t)
            + tuner(540, 1420, 1.1, t, spin=-t * 900)
            + badge(540, 920, ease((t - wt(W, "noventa", D * 0.2)) / 0.4), "DEPORTIVO DE LOS 90", fill="#fff",
                    fs=54, rot=-2)
            + badge(540, 1110, k, "¡CALCADO A LA PELI!", fill=GOLD, fs=58, rot=3)
            + badge(540, 1800, ease((t - wt(W, "primera", D * 0.8)) / 0.4), "FAST & FURIOUS (2001)", fill=CYAN,
                    fs=52, rot=-2))


def s3(t, a, W, D):  # reward: take it, no mission
    k = ease((t - wt(W, "llevar", D * 0.6)) / 0.5)
    x = 540 + 900 * max(0.0, (t - wt(W, "mapa", D * 0.85)) / 1.5)
    return (bg_beach_sunset()
            + tuner(x, 1500, 0.9, t, spin=-t * 700 if x > 540 else 0, glow=1 - k * 0.5)
            + badge(540, 520, ease((t - wt(W, "premio", D * 0.1)) / 0.4), "¡HAY PREMIO!", fill=LIME, fs=64, rot=-3)
            + badge(540, 720, ease((t - wt(W, "misión", D * 0.4)) / 0.4), "SIN MISIÓN", fill="#fff", fs=60, rot=3)
            + badge(540, 920, k, "¡TE LO LLEVAS!", fill=GOLD, fs=62, rot=-2))


def s4(t, a, W, D):  # Rockstar silent, tribute
    r = ease((t - wt(W, "Rocstar", D * 0.1)) / 0.4)
    p = ease((t - wt(W, "homenaje", D * 0.7)) / 0.4)
    stars = "".join(f'<circle cx="{(x * 137) % 1080}" cy="{(x * 251) % 900}" r="{3 + x % 4}" fill="#fff" '
                    f'opacity="{0.5 + 0.5 * math.sin(t * 3 + x):.2f}"/>' for x in range(40))
    return (stars
            + tuner(540, 1180, 1.0, t, glow=0.6)
            + badge(540, 500, r, "ROCKSTAR NO LO CONFIRMA", fill="#fff", fs=44, rot=-2)
            + badge(540, 1450, p, "UN HOMENAJE", fill=PINK, ink="#fff", fs=60, rot=3)
            + person(540, 1900, 0.3, face="smile", mouth=a if a > 0.05 else None, **GUY))


def s5(t, a, W, D):  # CTA, loops back to the hook image (green car)
    return (tuner(-300 + 1680 * ((t * 0.25) % 1), 1830, 0.55, t, spin=-t * 600)
            + clapper(820, 1050, 0.6, t)
            + badge(540, 700, 1.0, "¿QUÉ COCHE DE PELI?", fs=58, rot=4 * math.sin(t * 2))
            + person(220, 1600, 0.6, hands=((-170, -60), (170, -60)), **GUY)
            + person(540, 1600, 0.6, flip=True, face="joy", mouth=a if a > 0.05 else None,
                     hands=((-150, 240), (170 + 20 * math.sin(t * 12), -120)), **GIRL))


SCENES = [
    dict(bg=bg_neon_city(28), fn=s0, big="#28", h="Un coche de película", sub="Easter egg del juego"),
    dict(bg='<rect width="1080" height="1920" fill="#ffafcc"/>', fn=s1, h="El garaje de una villa",
         sub="En una isla de Vice City"),
    dict(bg='<rect width="1080" height="1920" fill="#3a0ca3"/>', fn=s2, h="Como en la peli",
         sub="Fast & Furious (2001)"),
    dict(bg='<rect width="1080" height="1920" fill="#ffafcc"/>', fn=s3, h="Sin misión",
         sub="Te lo llevas"),
    dict(bg='<rect width="1080" height="1920" fill="#10002b"/>', fn=s4, h="¿Oficial?",
         sub="Rockstar no lo confirma"),
    dict(bg=bg_beach_sunset(), fn=s5, h="¿Qué coche meterías?", sub="Comenta y sígueme"),
]

META = dict(
    title="GTA 6 esconde el coche verde de Fast & Furious",
    thumb="#28 ¿EL DE LA PELI?",
    description="GTA 6 esconde en el garaje de una villa de Vice City un deportivo verde de los 90 calcado al que "
                "conducía Brian (Paul Walker) en la primera Fast & Furious. Te lo puedes llevar sin hacer ninguna "
                "misión. Lo encontraron los jugadores de Grand Theft Auto VI; Rockstar Games no lo ha confirmado. Lo "
                "cuentan VGC e Insider Gaming. Easter egg #28 de la serie. Sin spoilers de la historia. Arte propio, "
                "sin capturas ni personajes del juego.\n"
                "#shorts #gta6 #fastandfurious #eastereggs #gtavi",
    tags=["GTA 6", "GTA VI", "GTA 6 easter egg", "GTA 6 Fast and Furious", "coche de Paul Walker GTA 6",
          "Maibatsu Penumbra", "GTA 6 coches secretos", "easter eggs GTA 6", "Vice City", "Leonida"],
    made_for_kids=False,
    pinned="¿Qué otro coche de película meterías en GTA 6? Te leo. Mañana, el #29. Y si te gustan los coches de "
           "cine, mira el #25: el de Jurassic Park.",
    related="Easter egg #25: el coche de Jurassic Park (0025-coche-jurassic-park), otro coche de película",
)

facts = [
    ("GTA 6 salió el 19-11-2026 en PS5 y Xbox Series X|S (sin PC anunciado)",
     "ideas.md #2 (Take-Two, resultados 09-11-2026); 0016-0026", "consultado 2026-12-20"),
    ("En el juego publicado, en el garaje de una villa de Vespucci Island (Vice City) hay un Maibatsu '97 Penumbra "
     "verde calcado al Mitsubishi Eclipse de Brian O'Conner (Paul Walker) en la primera Fast & Furious",
     "VGC (videogameschronicle.com/guide/gta-6-find-steal-paul-walkers-car-fast-furious/); Insider Gaming "
     "(insider-gaming.com/paul-walker-gta-6-easter-egg/); GamesRadar (ideas.md #26); también BGR, GIGA, GTA Base",
     "consultado 2026-12-20 por resúmenes de búsqueda (videogameschronicle.com e insider-gaming.com no accesibles)"),
    ("Se puede coger en cuanto el mapa está abierto, sin misión ni aviso",
     "guías (resumen: 'accessible very early, as soon as the map is open'; 'no mission, prompt or notification'); "
     "VGC/BGR por resumen", "consultado 2026-12-20"),
    ("Lo encontraron los jugadores; Rockstar no lo confirma; la prensa lo llama homenaje a Paul Walker",
     "ningún comunicado de Rockstar en las búsquedas; BGR, Fandomwire, Analytics Insight ('tribute')",
     "consultado 2026-12-20"),
    ("NO usados: matrícula, Toy Story en el maletero, año del modelo, registro con Moses y precio, forma de entrar",
     "fuentes menores o que difieren", "descartado"),
]
