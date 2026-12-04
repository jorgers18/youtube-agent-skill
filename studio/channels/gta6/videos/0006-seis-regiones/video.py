"""OFICIAL #6 — Las seis regiones de Leonida: Rockstar publicó en la web oficial de GTA VI, el 6-5-2025 (junto al
segundo tráiler), las seis grandes zonas del estado: Vice City, Leonida Keys, Grassrivers, Port Gellhorn, Ambrosia y
Mount Kalaga National Park.

Own art only: a generic, stylised peninsula drawn here (not a copy of Rockstar's map), region pins, simple icons
(towers, islands, reeds, motel sign, chimneys, mountain and pines), a generic browser window, generic people and car.
No logos, no screenshots, no game characters.
"""
import math
from art import person, car, bg_neon_city, bg_beach_sunset
from core import ease, wt

TAG = "OFICIAL"

LINES = [
    # Fonética: "Ge te a seis" = GTA 6, "Vais Síti" = Vice City, "Leonida Kis" = Leonida Keys,
    # "Grasrívers" = Grassrivers, "Port Guélhorn" = Port Gellhorn. En pantalla y META, bien escrito.
    "¡Leonida no es solo Vais Síti! Rockstar confirmó que el mapa de Ge te a seis tiene seis regiones.",
    "Lo publicó en su web oficial el seis de mayo de dos mil veinticinco, junto al segundo tráiler.",
    "Vais Síti es la gran ciudad. Al sur, las islas de Leonida Kis. Y Grasrívers, zona de pantanos.",
    "Port Guélhorn es una costa olvidada de moteles baratos. Y Ambrosia, el corazón industrial.",
    "Y al norte, el parque nacional del Monte Kalaga, con bosques y fauna salvaje.",
    "¿En cuál de las seis regiones vivirías tú? Cuéntamelo. ¡Sígueme para más de Leonida!",
]

GUY = dict(skin="dark", hair="short", haircol="#111", shirt="#4df3ff", pants="#1d3557", cap="#ffd60a")
GIRL = dict(skin="light", hair="curly", haircol="#c1440e", shirt="#ffd60a", pants="#3a0ca3", glasses=True)
PINK, CYAN, GOLD, RED, GREEN = "#ff4fd8", "#4df3ff", "#ffd60a", "#e63946", "#2dc653"
FONT = 'font-family="DejaVu Sans" font-weight="bold"'

# Stylised peninsula (own drawing): wide northern band, peninsula going south, islands trailing south-west.
LAND = ("M120 820 L960 820 L960 900 L900 960 L880 1120 L860 1300 L820 1460 L760 1560 L690 1590 L620 1540 "
        "L560 1420 L500 1300 L440 1180 L380 1080 L300 1010 L200 990 L120 1000 Z")
ISLES = [(620, 1650, 30), (560, 1690, 24), (500, 1715, 20), (440, 1730, 16), (385, 1738, 12)]
# Region pins: (key, label, x, y, colour)
REG = {
    "vice": ("VICE CITY", 790, 1430, PINK),
    "keys": ("LEONIDA KEYS", 520, 1700, CYAN),
    "grass": ("GRASSRIVERS", 680, 1380, GREEN),
    "port": ("PORT GELLHORN", 260, 930, "#ff8c42"),
    "ambro": ("AMBROSIA", 640, 1040, "#b5179e"),
    "kala": ("MOUNT KALAGA", 820, 880, "#80ed99"),
}


def leonida(x=0, y=0, s=1.0, lit=None, show=None, labels=True, pulse=0.0):
    """Map with pins. `lit` = {key: 0..1 pop-in}; `show` = keys whose label is drawn."""
    lit = lit or {}
    show = REG if show is None else show
    out = [f'<g transform="translate({x},{y}) scale({s:.2f}) translate(-540,-1250)">',
           f'<path d="{LAND}" fill="#3a2b5c" stroke="{CYAN}" stroke-width="10" stroke-linejoin="round"/>']
    out += [f'<circle cx="{ix}" cy="{iy}" r="{r}" fill="#3a2b5c" stroke="{CYAN}" stroke-width="6"/>' for ix, iy, r in ISLES]
    for k, (lab, px, py, col) in REG.items():
        a = lit.get(k, 0.0)
        if a <= 0:
            continue
        r = 34 * a * (1 + 0.12 * pulse * math.sin(6 * a + px))
        out.append(f'<circle cx="{px}" cy="{py}" r="{r + 18:.0f}" fill="{col}" opacity="0.3"/>'
                   f'<circle cx="{px}" cy="{py}" r="{r:.0f}" fill="{col}" stroke="#fff" stroke-width="6"/>')
        if labels and k in show:
            out.append(f'<text x="{px}" y="{py - 56}" {FONT} font-size="44" text-anchor="middle" fill="#fff" '
                       f'stroke="#14002b" stroke-width="10" paint-order="stroke" opacity="{a:.2f}">{lab}</text>')
    out.append("</g>")
    return "".join(out)


def badge6(x, y, s):
    return (f'<g transform="translate({x},{y}) scale({s:.2f})"><circle r="150" fill="{PINK}" stroke="#fff" stroke-width="12"/>'
            f'<text y="70" {FONT} font-size="210" text-anchor="middle" fill="{GOLD}">6</text></g>')


def s0(t, a, W, D):  # map draws in, six pins pop one after another, a big "6" lands on "seis"
    keys = list(REG)
    lit = {k: ease((t - 0.3 - i * D * 0.1) / 0.3) for i, k in enumerate(keys)}
    b = ease((t - wt(W, "regiones", D * 0.75)) / 0.35)
    return (leonida(540, 1340, 0.8, lit=lit, labels=False, pulse=1.0)
            + (badge6(860, 1640, b) if b > 0 else "")
            + person(200, 1780, 0.42, face="shock" if b > 0.5 else "smile", mouth=a if a > 0.05 else None, **GUY))


def s1(t, a, W, D):  # generic browser window with a mini map + calendar page "6 MAY 2025"
    k = ease((t - wt(W, "seis", D * 0.4)) / 0.35)
    w = ease(t / 0.4)
    browser = (f'<g transform="translate(540,1110) scale({0.6 + 0.4 * w:.2f})" opacity="{w:.2f}">'
               f'<rect x="-400" y="-260" width="800" height="520" rx="30" fill="#111" stroke="{CYAN}" stroke-width="10"/>'
               f'<rect x="-400" y="-260" width="800" height="70" rx="30" fill="#2b0f4c"/>'
               + "".join(f'<circle cx="{-350 + i * 40}" cy="-225" r="12" fill="{c}"/>' for i, c in enumerate((RED, GOLD, GREEN)))
               + f'<rect x="-220" y="-245" width="520" height="40" rx="20" fill="#14002b"/>'
               f'<g transform="translate(-130,40) scale(0.34) translate(-540,-1250)"><path d="{LAND}" fill="#3a2b5c" stroke="{CYAN}" stroke-width="18"/></g>'
               f'<rect x="60" y="-140" width="290" height="34" rx="12" fill="{PINK}"/>'
               + "".join(f'<rect x="60" y="{-80 + i * 55}" width="{280 - 40 * (i % 2)}" height="24" rx="10" fill="#555"/>' for i in range(5))
               + "</g>")
    cal = (f'<g transform="translate(800,1520) rotate(-6) scale({0.4 + 0.6 * k:.2f})" opacity="{k:.2f}">'
           f'<rect x="-160" y="-160" width="320" height="320" rx="26" fill="#fff" stroke="{CYAN}" stroke-width="10"/>'
           f'<rect x="-160" y="-160" width="320" height="86" rx="26" fill="{RED}"/>'
           f'<text y="-100" {FONT} font-size="56" text-anchor="middle" fill="#fff">MAY</text>'
           f'<text y="60" {FONT} font-size="160" text-anchor="middle" fill="#14002b">6</text>'
           f'<text y="135" {FONT} font-size="52" text-anchor="middle" fill="#14002b">2025</text></g>') if k > 0 else ""
    return browser + cal + person(260, 1720, 0.5, mouth=a if a > 0.05 else None, **GIRL)


def towers(x, y, s):
    return (f'<g transform="translate({x},{y}) scale({s:.2f})">'
            + "".join(f'<rect x="{dx}" y="{-h}" width="50" height="{h}" fill="{PINK}" stroke="#fff" stroke-width="5"/>'
                      for dx, h in ((-90, 140), (-35, 210), (20, 170), (75, 110))) + "</g>")


def s2(t, a, W, D):  # Vice City, Keys and Grassrivers light up in turn, each with a small icon
    kv = ease((t - wt(W, "vais", 0.2)) / 0.35)
    kk = ease((t - wt(W, "kis", D * 0.45)) / 0.35)
    kg = ease((t - wt(W, "grasr", D * 0.7)) / 0.35)
    lit = {"vice": kv, "keys": kk, "grass": kg}
    out = leonida(540, 1180, 0.8, lit=lit)
    if kv > 0:
        out += towers(900, 1700, 0.9 * kv)
    if kk > 0:
        out += (f'<g transform="translate(560,1780) scale({kk:.2f})"><ellipse rx="160" ry="30" fill="{CYAN}" opacity="0.6"/>'
                f'<ellipse cx="-40" cy="-10" rx="60" ry="22" fill="#f4d58d"/><path d="M-40 -20 q10 -70 30 -90" stroke="#6b4226" stroke-width="10" fill="none"/>'
                f'<path d="M-10 -110 q40 -10 60 20 M-10 -110 q-40 -20 -60 10" stroke="#2d6a4f" stroke-width="12" fill="none"/></g>')
    if kg > 0:
        out += (f'<g transform="translate(200,1760) scale({kg:.2f})"><ellipse rx="140" ry="34" fill="#386641"/>'
                + "".join(f'<path d="M{dx} 0 q{6 * math.sin(t * 3 + dx)} -80 {10 + dx % 7} -{110 + dx % 40}" stroke="{GREEN}" stroke-width="10" fill="none"/>'
                          for dx in (-90, -50, -10, 30, 70, 100)) + "</g>")
    return out


def s3(t, a, W, D):  # Port Gellhorn (motel sign) and Ambrosia (chimneys with smoke)
    kp = ease((t - wt(W, "port", 0.2)) / 0.35)
    ka = ease((t - wt(W, "ambrosia", D * 0.6)) / 0.35)
    out = leonida(540, 1100, 0.75, lit={"port": kp, "ambro": ka})
    if kp > 0:
        blink = 0.5 + 0.5 * (math.sin(t * 9) > 0)
        out += (f'<g transform="translate(270,1700) scale({kp:.2f})"><rect x="-10" y="0" width="20" height="160" fill="#555"/>'
                f'<rect x="-150" y="-110" width="300" height="120" rx="20" fill="#14002b" stroke="#ff8c42" stroke-width="10"/>'
                f'<text y="-28" {FONT} font-size="70" text-anchor="middle" fill="#ff8c42" opacity="{blink:.2f}">MOTEL</text></g>')
    if ka > 0:
        smoke = "".join(f'<circle cx="{cx + 10 * math.sin(t * 2 + i)}" cy="{-150 - ((t * 60 + i * 40) % 160)}" r="{22 + i * 4}" fill="#ccc" opacity="0.5"/>'
                        for i, cx in enumerate((-60, 40, -60, 40)))
        out += (f'<g transform="translate(790,1830) scale({ka:.2f})">{smoke}'
                f'<rect x="-80" y="-150" width="40" height="150" fill="#9d4edd"/><rect x="20" y="-150" width="40" height="150" fill="#9d4edd"/>'
                f'<rect x="-160" y="-70" width="320" height="70" fill="#b5179e" stroke="#fff" stroke-width="6"/></g>')
    return out


def s4(t, a, W, D):  # Mount Kalaga: mountain and pines grow; a bird glides
    kk = ease((t - wt(W, "kalaga", D * 0.4)) / 0.4)
    out = leonida(540, 1020, 0.65, lit={"kala": kk})
    m = ease((t - 0.2) / 0.5)
    pines = "".join(f'<path d="M{px} {1820 - 160 * m:.0f} l-55 {150 * m:.0f} h110 Z" fill="#2d6a4f" stroke="#80ed99" stroke-width="5"/>'
                    for px in (120, 230, 850, 960))
    out += (f'<path d="M260 1820 L540 {1820 - 360 * m:.0f} L820 1820 Z" fill="#4a4e69" stroke="#fff" stroke-width="8"/>'
            f'<path d="M470 {1820 - 270 * m:.0f} L540 {1820 - 360 * m:.0f} L610 {1820 - 270 * m:.0f} Z" fill="#fff"/>' + pines)
    bx = -100 + (t * 260) % 1300
    out += f'<path d="M{bx:.0f} 1420 q30 -30 60 0 q30 -30 60 0" stroke="#fff" stroke-width="8" fill="none"/>'
    return out + person(940, 1800, 0.32, flip=True, face="joy", mouth=a if a > 0.05 else None, **GUY)


def s5(t, a, W, D):  # question + CTA on the beach; mini map with all six pins; a car drives past
    sway = 6 * math.sin(t * 3)
    lit = {k: 1.0 for k in REG}
    return (leonida(540, 1060, 0.42, lit=lit, labels=False, pulse=math.sin(t * 4))
            + car(-300 + (1680 * ((t * 0.25) % 1)), 1830, 0.55, color=PINK, wheel_rot=-t * 600)
            + person(320, 1600, 0.75, tilt=sway, hands=((-170, -60), (170, -60)), **GUY)
            + person(770, 1600, 0.75, flip=True, face="joy", mouth=a if a > 0.05 else None,
                     hands=((-150, 240), (170 + 20 * math.sin(t * 12), -120)), **GIRL))


SCENES = [
    dict(bg=bg_neon_city(31), fn=s0, big="6", h="Regiones en Leonida", sub="El mapa de GTA 6"),
    dict(bg='<rect width="1080" height="1920" fill="#1a0533"/>', fn=s1, h="6 de mayo de 2025", sub="Web oficial de Rockstar Games"),
    dict(bg='<rect width="1080" height="1920" fill="#0b2545"/>', fn=s2, h="Vice City · Keys · Grassrivers", sub="Ciudad, islas y pantanos"),
    dict(bg='<rect width="1080" height="1920" fill="#14002b"/>', fn=s3, h="Port Gellhorn · Ambrosia", sub="Costa olvidada e industria"),
    dict(bg='<rect width="1080" height="1920" fill="#132a13"/>', fn=s4, h="Mount Kalaga", sub="Parque nacional al norte"),
    dict(bg=bg_beach_sunset(), fn=s5, h="¿Dónde vivirías tú?", sub="Sígueme: más de Leonida"),
]

META = dict(
    title="Las 6 regiones del mapa de GTA 6 (oficial)",
    thumb="¡6 REGIONES!",
    description="El estado de Leonida, el mapa de Grand Theft Auto VI, tiene seis grandes regiones según la web oficial "
                "de Rockstar Games, actualizada el 6 de mayo de 2025 junto al segundo tráiler: Vice City, Leonida Keys, "
                "Grassrivers, Port Gellhorn, Ambrosia y Mount Kalaga National Park. Ciudad, islas, pantanos, una costa "
                "olvidada, la zona industrial y un parque nacional. ¿En cuál vivirías tú? Solo información oficial; "
                "arte propio, sin capturas del juego. "
                "#gta6 #gtavi #leonida #vicecity #mapagta6",
    tags=["GTA 6", "GTA VI", "mapa GTA 6", "regiones GTA 6", "Leonida", "Vice City", "Leonida Keys", "Grassrivers",
          "Port Gellhorn", "Ambrosia", "Mount Kalaga", "GTA 6 curiosidades"],
    made_for_kids=False,
)

facts = [
    ("La web oficial de GTA VI presentó el 06-05-2025 (con el segundo tráiler) las seis grandes zonas de Leonida: "
     "Vice City, Leonida Keys, Grassrivers, Port Gellhorn, Ambrosia y Mount Kalaga National Park",
     "Rockstar Games, web oficial de GTA VI (no accesible desde la red del estudio), citada por Game Informer "
     "(gameinformer.com/2025/05/06/rockstar-shows-off-six-major-areas-of-vice-city-in-grand-theft-auto-vi) y PC Gamer "
     "(pcgamer.com/games/grand-theft-auto/gta6-map); también Insider Gaming, GTABoom, Red Bull",
     "verificado 2026-12-04 por resúmenes de búsqueda (gameinformer.com y pcgamer.com no accesibles para lectura directa)"),
    ("Descripciones: Leonida Keys = islas al sur de Vice City; Grassrivers = pantanos/humedales; Port Gellhorn = 'forgotten "
     "coast', antiguo destino de vacaciones con moteles baratos y atracciones cerradas; Ambrosia = zona industrial "
     "(refinería de azúcar); Mount Kalaga = parque nacional al norte, naturaleza y fauna",
     "Rockstar (web oficial) vía PC Gamer, Red Bull (redbull.com/gb-en/gta-6-biomes-map-explained), cobertura de Game Informer",
     "verificado 2026-12-04; textos exactos de la web oficial no leídos"),
    ("NO usados: equivalencias reales (Florida Keys, Everglades) salvo 'Leonida = Florida'; tamaño del mapa frente a GTA V "
     "y número de especies animales", "interpretación de prensa o cifras sin doble fuente", "descartado"),
]
