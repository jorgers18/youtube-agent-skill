"""EASTER EGG #25 — El coche de Jurassic Park aparcado en Millport (juego publicado).

GTA 6 salió el 19-11-2026 (PS5 y Xbox Series X|S). Los jugadores encontraron en el patio/jardín de una casa de Millport
un Vapid Montagne XL (parodia del Ford Explorer) con la decoración de los todoterrenos de la película Jurassic Park y
la matrícula trasera "RAWWRR" (el rugido de un dinosaurio). Además, otro vehículo de la película (un todoterreno tipo
jeep, "Canis Crawler") se consigue como recompensa de un encargo secundario. Rockstar no lo ha confirmado.
Prensa seria: GameSpot ("Nobody Tell Jensen Huang This Chinese Spy Unlocks The GTA 6 Jurassic Park Car"; y su lista
"GTA 6 Easter Eggs Are Everywhere..."), Vandal (guía "Jurassic Park y dinosaurios en GTA 6"); también Journal du Geek
(30-11-2026 y 04-12-2026), Gameblog, Noobfeed.
Fuera: cómo se consigue el segundo coche (misión de la "espía", difiere entre medios), dinero de la recompensa,
ubicación exacta, que la matrícula se pierde al registrarlo (solo GameSpot), esqueletos/huellas (solo Vandal).

Ganchos (CRECIMIENTO.md §1):
  1. "Ge te a seis esconde el coche de Yurásic Park."            <- ELEGIDO (promesa entera, 9 palabras, buscable)
  2. "Este coche de Ge te a seis tiene matrícula de dinosaurio."   (intriga, pero no dice la peli)
  3. "¿Dinosaurios en Ge te a seis? Casi."                          (pregunta, promesa floja)
Bucle: la última frase acaba en "porque sí:" y enlaza con "Ge te a seis esconde el coche de Yurásic Park."

Own art only: a GENERIC white SUV with red/yellow stripes and a cartoon dinosaur drawn by us. No film logo, no
screenshot, no game character, no real person.
"""
import math
from art import person, car, bg_neon_city, bg_beach_sunset
from core import ease, wt

TAG = "EASTER EGG #25"

LINES = [
    # Fonética: "Ge te a seis" = GTA 6; "Yurásic Park" = Jurassic Park; "Mílport" = Millport; "Ráuuur" = RAWWRR;
    # "Rocstar" = Rockstar.
    "Ge te a seis esconde el coche de Yurásic Park.",
    "Los jugadores lo encontraron aparcado en una casa de Mílport: un todoterreno pintado como el de la peli.",
    "Y mira la matrícula de atrás: pone Ráuuur. El rugido de un dinosaurio.",
    "Pero hay más: la prensa cuenta que otro coche de la peli se gana como premio de un encargo secreto.",
    "Rocstar no lo ha confirmado, pero el guiño es clarísimo.",
    "¿Qué otra peli quieres ver escondida en Leonida? Comenta y sígueme, porque sí:",
]

GUY = dict(skin="tan", hair="short", haircol="#111", shirt="#4df3ff", pants="#1d3557")
GIRL = dict(skin="dark", hair="curly", haircol="#1b1b1b", shirt="#ffd60a", pants="#3a0ca3", glasses=True)
PINK, CYAN, GOLD, LIME, RED = "#ff4fd8", "#4df3ff", "#ffd60a", "#80ffdb", "#e63946"
DINO = "#52b788"
FONT = 'font-family="DejaVu Sans" font-weight="bold"'


def badge(x, y, s, txt, fill=GOLD, ink="#111", rot=0.0, fs=72):
    if s <= 0:
        return ""
    w = max(380, fs * 0.72 * len(txt) + 90)
    return (f'<g transform="translate({x},{y}) rotate({rot:.1f}) scale({s:.2f})">'
            f'<rect x="{-w / 2}" y="-70" width="{w}" height="140" rx="70" fill="{fill}" stroke="#111" stroke-width="8"/>'
            f'<text y="{fs // 3}" {FONT} font-size="{fs}" text-anchor="middle" fill="{ink}">{txt}</text></g>')


def tour_suv(x, y, s, t=0.0, flip=False, moving=False):
    """Generic white SUV with red and yellow stripes (our drawing, no logo)."""
    tr = f'translate({x},{y}) scale({-s if flip else s},{s})'
    stripes = (f'<g transform="{tr}"><rect x="-250" y="-40" width="500" height="26" fill="{RED}"/>'
               f'<rect x="-250" y="-12" width="500" height="18" fill="{GOLD}"/>'
               f'<rect x="-160" y="-226" width="260" height="20" rx="8" fill="#6c757d"/></g>')
    return car(x, y, s, color="#f1f3f5", kind="suv", flip=flip, wheel_rot=(-t * 600 if moving else 0)) + stripes


def dino(x, y, s, t=0.0, roar=0.0, flip=False):
    """Friendly cartoon T-rex (our drawing)."""
    if s <= 0:
        return ""
    jaw = 18 + 40 * roar
    return (f'<g transform="translate({x},{y}) scale({-s if flip else s},{s})">'
            f'<path d="M-260 40 Q-120 -40 -40 -40 L40 -200 Q60 -250 140 -250 L230 -240 Q260 -230 250 -200 '
            f'L170 -190 L150 -160 Q120 -150 90 -150 L60 -60 Q80 40 40 120 L60 260 L10 260 L-10 140 L-60 140 '
            f'L-70 260 L-120 260 L-110 120 Q-200 100 -260 40 Z" fill="{DINO}" stroke="#111" stroke-width="10"/>'
            f'<path d="M150 -160 L240 {-170 + jaw:.0f} L160 {-140 + jaw / 2:.0f} Z" fill="{DINO}" stroke="#111" stroke-width="8"/>'
            f'<circle cx="160" cy="-218" r="14" fill="#fff" stroke="#111" stroke-width="5"/><circle cx="164" cy="-218" r="6" fill="#111"/>'
            f'<path d="M50 -80 l40 20 M50 -50 l36 22" stroke="#111" stroke-width="10" stroke-linecap="round"/></g>')


def roar_lines(x, y, k):
    if k <= 0:
        return ""
    return "".join(f'<path d="M{x + 40 * i} {y - 70 - 20 * i} q{50 + 20 * i} {70 + 20 * i} 0 {140 + 40 * i}" '
                   f'stroke="#fff" stroke-width="12" fill="none" opacity="{k:.2f}" stroke-linecap="round"/>'
                   for i in range(3))


def footprint(x, y, s, rot=0.0):
    return (f'<g transform="translate({x},{y}) rotate({rot}) scale({s})" fill="#6c584c" opacity=".8">'
            f'<ellipse cx="0" cy="40" rx="40" ry="50"/><ellipse cx="-45" cy="-40" rx="16" ry="44" transform="rotate(-20 -45 -40)"/>'
            f'<ellipse cx="0" cy="-60" rx="16" ry="48"/><ellipse cx="45" cy="-40" rx="16" ry="44" transform="rotate(20 45 -40)"/></g>')


def house_yard(t):
    """Generic Millport front garden with palm and fence (our drawing)."""
    palm = (f'<rect x="120" y="760" width="36" height="440" fill="#8d6e63" transform="rotate(-4 138 1200)"/>'
            + "".join(f'<ellipse cx="{138 + 110 * math.cos(a):.0f}" cy="{760 + 40 * math.sin(a):.0f}" rx="120" ry="30" '
                      f'fill="#2d6a4f" transform="rotate({math.degrees(a):.0f} {138 + 110 * math.cos(a):.0f} {760 + 40 * math.sin(a):.0f})"/>'
                      for a in (0.0, 1.2, 2.4, 3.6, 4.8)))
    fence = "".join(f'<rect x="{x}" y="1150" width="30" height="120" fill="#fff" stroke="#111" stroke-width="4"/>'
                    for x in range(0, 1080, 70))
    return (f'<rect width="1080" height="1920" fill="#90e0ef"/><circle cx="900" cy="260" r="90" fill="{GOLD}"/>'
            f'<rect x="330" y="640" width="680" height="540" fill="#f4a261" stroke="#111" stroke-width="10"/>'
            f'<polygon points="290,660 670,430 1050,660" fill="#bc4749" stroke="#111" stroke-width="10"/>'
            f'<rect x="620" y="900" width="140" height="280" fill="#6c584c" stroke="#111" stroke-width="8"/>'
            f'<rect x="420" y="760" width="140" height="120" fill="#caf0f8" stroke="#111" stroke-width="6"/>'
            f'<rect y="1180" width="1080" height="740" fill="#80b918"/>{palm}{fence}')


def jungle(t):
    """Jungle road at golden hour (our drawing)."""
    leaves = "".join(f'<ellipse cx="{x}" cy="{y + 10 * math.sin(t * 2 + x)}" rx="160" ry="90" fill="{c}"/>'
                     for x, y, c in ((60, 900, "#2d6a4f"), (300, 820, "#40916c"), (560, 880, "#2d6a4f"),
                                     (820, 800, "#40916c"), (1060, 900, "#2d6a4f")))
    return (f'<rect width="1080" height="1920" fill="#ffd6a5"/><circle cx="540" cy="620" r="180" fill="#ffb703"/>'
            f'{leaves}<rect y="960" width="1080" height="960" fill="#1b4332"/>'
            f'<rect y="1560" width="1080" height="360" fill="#6c757d"/>'
            + "".join(f'<rect x="{x - (t * 400) % 240}" y="1730" width="120" height="16" fill="#fff"/>' for x in range(0, 1320, 240)))


def s0(t, a, W, D):  # hook: the tour SUV + dino shadow, right now
    k = ease((t - wt(W, "coche", D * 0.4)) / 0.5)
    return (dino(820, 1250, 0.9 * max(k, 0.7), t, roar=0.5 + 0.5 * math.sin(t * 6), flip=True)
            + roar_lines(560, 900, max(k, 0.7))
            + tour_suv(420, 1500, 0.95, t)
            + badge(540, 1100, ease((t - wt(W, "Yurásic", D * 0.6)) / 0.4), "¿EL COCHE DE JURASSIC PARK?",
                    fs=50, rot=-4)
            + person(170, 1830, 0.38, face="shock", mouth=a if a > 0.05 else None,
                     hands=((-160, -140), (160, -140)), **GIRL))


def s1(t, a, W, D):  # parked at a Millport house
    k = ease((t - wt(W, "aparcado", D * 0.3)) / 0.5)
    return (house_yard(t)
            + tour_suv(540 + 700 * (1 - k), 1440, 0.95, t, moving=k < 1)
            + badge(540, 760, ease((t - wt(W, "jugadores", D * 0.1)) / 0.4), "LO HALLARON LOS JUGADORES",
                    fill="#fff", fs=46, rot=2)
            + badge(540, 950, ease((t - wt(W, "Mílport", D * 0.5)) / 0.4), "MILLPORT", fill=PINK, ink="#fff",
                    fs=64, rot=-3)
            + person(900, 1820, 0.4, flip=True, face="joy", mouth=a if a > 0.05 else None,
                     hands=((-150, -120), (150, -120)), **GUY))


def s2(t, a, W, D):  # the plate: RAWWRR
    k = ease((t - wt(W, "matrícula", D * 0.2)) / 0.5)
    r = ease((t - wt(W, "rugido", D * 0.6)) / 0.4)
    plate = (f'<g transform="translate(540,880) scale({0.4 + 0.6 * k:.2f}) rotate({-3 + 2 * math.sin(t * 4):.1f})">'
             f'<rect x="-400" y="-150" width="800" height="300" rx="30" fill="#fff" stroke="#111" stroke-width="14"/>'
             f'<rect x="-400" y="-150" width="800" height="60" rx="30" fill="{CYAN}"/>'
             f'<text y="-105" {FONT} font-size="40" text-anchor="middle" fill="#111">LEONIDA</text>'
             f'<text y="90" font-family="DejaVu Sans Mono" font-weight="bold" font-size="170" text-anchor="middle" '
             f'fill="#1d3557">RAWWRR</text></g>')
    return (plate
            + footprint(200, 1350, 0.9 * k, -20) + footprint(420, 1560, 0.9 * k, 10)
            + dino(860, 1560, 0.75 * r, t, roar=0.6 + 0.4 * math.sin(t * 9), flip=True)
            + roar_lines(560, 1400, r)
            + badge(540, 1240, r, "¡EL RUGIDO DEL DINO!", fs=56, rot=-3))


def s3(t, a, W, D):  # second film car as a secret reward
    k = ease((t - wt(W, "premio", D * 0.55)) / 0.4)
    gift = (f'<g transform="translate(540,760) scale({k:.2f}) rotate({6 * math.sin(t * 5):.1f})">'
            f'<rect x="-150" y="-110" width="300" height="220" fill="{PINK}" stroke="#111" stroke-width="10"/>'
            f'<rect x="-24" y="-110" width="48" height="220" fill="{GOLD}"/>'
            f'<rect x="-170" y="-150" width="340" height="60" fill="{PINK}" stroke="#111" stroke-width="10"/>'
            f'<text y="40" {FONT} font-size="110" text-anchor="middle" fill="#fff" stroke="#111" stroke-width="4">?</text></g>')
    return (jungle(t)
            + car(540 + 40 * math.sin(t * 2), 1700, 0.85, color="#d8f3dc", kind="sport", wheel_rot=-t * 600)
            + gift
            + badge(540, 1080, ease((t - wt(W, "más", D * 0.1)) / 0.4), "¡OTRO COCHE DE LA PELI!", fs=52, rot=3)
            + badge(540, 1280, k, "PREMIO SECRETO", fill=LIME, fs=60, rot=-3))


def s4(t, a, W, D):  # Rockstar silent
    r = ease((t - wt(W, "Rocstar", D * 0.1)) / 0.4)
    p = ease((t - wt(W, "clarísimo", D * 0.6)) / 0.4)
    return (tour_suv(540, 1000, 0.9, t)
            + badge(540, 1280, r, "ROCKSTAR NO LO CONFIRMA", fill="#fff", fs=44, rot=-2)
            + badge(540, 1460, p, "GUIÑO CLARÍSIMO", fill=PINK, ink="#fff", fs=56, rot=3)
            + person(540, 1840, 0.35, face="smile", mouth=a if a > 0.05 else None, **GIRL))


def s5(t, a, W, D):  # CTA, loops back to the hook image (SUV + dino)
    return (dino(860, 1180, 0.55, t, roar=0.5 + 0.5 * math.sin(t * 6), flip=True)
            + tour_suv(-300 + 1680 * ((t * 0.22) % 1), 1830, 0.55, t, moving=True)
            + badge(540, 760, 1.0, "¿QUÉ PELI BUSCO AHORA?", fs=52, rot=4 * math.sin(t * 2))
            + person(230, 1600, 0.6, hands=((-170, -60), (170, -60)), **GUY)
            + person(620, 1600, 0.6, flip=True, face="joy", mouth=a if a > 0.05 else None,
                     hands=((-150, 240), (170 + 20 * math.sin(t * 12), -120)), **GIRL))


SCENES = [
    dict(bg=bg_neon_city(25), fn=s0, big="#25", h="El coche de Jurassic Park", sub="Easter egg del juego"),
    dict(bg='<rect width="1080" height="1920" fill="#90e0ef"/>', fn=s1, h="Aparcado en Millport",
         sub="En una casa cualquiera"),
    dict(bg='<rect width="1080" height="1920" fill="#1d3557"/>', fn=s2, h="Matrícula: RAWWRR",
         sub="El rugido de un dinosaurio"),
    dict(bg='<rect width="1080" height="1920" fill="#ffd6a5"/>', fn=s3, h="Y hay otro",
         sub="Premio de un encargo secreto"),
    dict(bg='<rect width="1080" height="1920" fill="#10002b"/>', fn=s4, h="¿Oficial?",
         sub="Rockstar no lo confirma"),
    dict(bg=bg_beach_sunset(), fn=s5, h="¿Qué peli busco?", sub="Comenta y sígueme"),
]

META = dict(
    title="GTA 6 esconde el mítico coche de Jurassic Park",
    thumb="#25 ¡MATRÍCULA DINO!",
    description="GTA 6 esconde un guiño a Jurassic Park: los jugadores de Grand Theft Auto VI encontraron en una casa "
                "de Millport un todoterreno decorado como los de la película, con la matrícula \"RAWWRR\", el rugido "
                "de un dinosaurio. Y otro coche de la peli se gana como premio de un encargo secundario. Rockstar Games "
                "no lo ha confirmado. Lo cuentan GameSpot y Vandal. Easter egg #25 de la serie. Sin spoilers de la "
                "historia. Arte propio, sin capturas ni personajes del juego.\n"
                "#shorts #gta6 #eastereggs #jurassicpark #gtavi",
    tags=["GTA 6", "GTA VI", "GTA 6 easter egg", "GTA 6 Jurassic Park", "coche Jurassic Park GTA 6", "Jurassic Park",
          "GTA 6 secretos", "easter eggs GTA 6", "Millport", "Leonida"],
    made_for_kids=False,
    pinned="¿Qué película quieres que busque escondida en GTA 6? La más votada sale en un próximo Easter egg. "
           "Esta noche, el #26: una mansión de Red Dead donde vive... un perro.",
    related="Recopilación \"10 Easter eggs de GTA 6\" (zips/entregas/recopilaciones/GTA6_10-easter-eggs.mp4)",
)

facts = [
    ("GTA 6 salió el 19-11-2026 en PS5 y Xbox Series X|S (sin PC anunciado)",
     "ideas.md #2 (Take-Two, resultados 09-11-2026); 0016-0024", "consultado 2026-12-19"),
    ("En el juego publicado, en una casa de Millport hay aparcado un Vapid Montagne XL (parodia del Ford Explorer) "
     "decorado como los todoterrenos de Jurassic Park",
     "GameSpot (gamespot.com/articles/gta-6-jurassic-park-vehicles/ y gamespot.com/articles/gta-6-easter-eggs-list-and-"
     "locations/); Vandal (vandal.elespanol.com/guias/guia-grand-theft-auto-vi-trucos-consejos-y-secretos/jurassic-park); "
     "también Journal du Geek (30-11-2026), Gameblog, Noobfeed",
     "consultado 2026-12-19 por resúmenes de búsqueda (gamespot.com no accesible desde la sesión)"),
    ("Su matrícula trasera pone 'RAWWRR' (rugido de dinosaurio)", "GameSpot ('RAW-WRR'); Vandal ('Rawwrr')",
     "consultado 2026-12-19"),
    ("Otro vehículo de la película (todoterreno tipo jeep, Canis Crawler) se consigue como recompensa de un encargo "
     "secundario", "GameSpot (recompensa de la misión de la espía); Journal du Geek 04-12-2026 (jeep + 16.000 $); "
     "Vandal (jeep, otra forma de obtenerlo)", "consultado 2026-12-19; en voz sin detalles porque el método difiere"),
    ("Lo encontraron los jugadores; Rockstar no lo ha confirmado", "ningún comunicado de Rockstar en las búsquedas",
     "consultado 2026-12-19"),
    ("NO usados: ubicación exacta, cómo se consigue el segundo coche (difiere: espía / montarlo uno mismo), dinero de "
     "recompensa, que la matrícula se pierde al registrarlo, esqueletos/huellas de dinosaurio (solo Vandal)",
     "guías (difieren entre sí)", "descartado"),
]
