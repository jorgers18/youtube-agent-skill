"""EASTER EGG #18 — El perro en moto de agua que te rescata en el mar (juego publicado).

GTA 6 salió el 19-11-2026 (PS5 y Xbox Series X|S). Los jugadores encontraron que si nadas demasiado lejos mar
adentro, al rato se oyen ladridos y aparece un perro con gafas y chaleco salvavidas pilotando una moto de agua que
te lleva a una isla pequeña. Los jugadores lo llaman "Cool Dog". Prensa: Video Games Chronicle (guía "How to meet the
Cool Jet Ski Dog, all rewards"), Game Informer (25-11-2026, "Grand Theft Auto VI's breakout star is Cool Dog"),
Dot Esports; también Dexerto (wiki), Gfinity, Noobfeed, Kami Labs. La prensa (Keengamer, Earlygame) lo compara con
un perro real de Fort Lauderdale que se hizo viral montando en moto de agua; Rockstar no lo ha confirmado ni
comentado. Fuera: tiempo exacto de nado, ubicación exacta, cuantía del premio (difieren entre guías), nombres del
perro real y de su dueño (particulares).

Own art only: generic sea, a chibi cartoon dog (art.animal 'perro') with goggles and vest drawn by us, a generic jet
ski, a palm island, generic hosts (0007-0017). No logo, screenshot, game character or real person/animal likeness.
"""
import math
from art import person, animal, car, bg_neon_city, bg_beach_sunset
from core import ease, wt

TAG = "EASTER EGG"

LINES = [
    # Fonética: "Ge te a seis" = GTA 6; "Rocstar" = Rockstar.
    "¿Te pierdes nadando en el mar de Ge te a seis? Tranquilo... ¡te rescata un perro en moto de agua!",
    "Lo descubrieron los jugadores: si nadas demasiado lejos, mar adentro, al rato empiezas a oír ladridos.",
    "Y aparece él: un perro con gafas y chaleco salvavidas, pilotando una moto de agua.",
    "Te sube y te lleva hasta una isla pequeñita. Los jugadores ya lo llaman Cool Dog, el perro guay.",
    "La prensa lo compara con un perro real de Florida que se hizo viral montando en moto de agua. "
    "Rocstar no ha dicho nada.",
    "¿A ti ya te ha rescatado? Cuéntamelo en comentarios. ¡Sígueme para más secretos de Leonida!",
]

GUY = dict(skin="tan", hair="short", haircol="#111", shirt="#4df3ff", pants="#1d3557", cap="#ff4fd8")
GIRL = dict(skin="dark", hair="curly", haircol="#1b1b1b", shirt="#ffd60a", pants="#3a0ca3", glasses=True)
PINK, CYAN, GOLD, RED, ORANGE, SEA = "#ff4fd8", "#4df3ff", "#ffd60a", "#e63946", "#ff7b00", "#0077b6"
FONT = 'font-family="DejaVu Sans" font-weight="bold"'


def badge(x, y, s, txt, fill=GOLD, ink="#111", rot=0.0, fs=72):
    if s <= 0:
        return ""
    w = max(380, fs * 0.72 * len(txt) + 90)
    return (f'<g transform="translate({x},{y}) rotate({rot:.1f}) scale({s:.2f})">'
            f'<rect x="{-w / 2}" y="-70" width="{w}" height="140" rx="70" fill="{fill}" stroke="#111" stroke-width="8"/>'
            f'<text y="{fs // 3}" {FONT} font-size="{fs}" text-anchor="middle" fill="{ink}">{txt}</text></g>')


def sea(y0, t, col=SEA):
    """Water surface with moving waves from y0 down."""
    waves = "".join(f'<path d="M{-200 + i * 160 + (t * 80) % 160:.0f} {y0 + 40 + j * 90} q40 -26 80 0 t80 0" '
                    f'stroke="#90e0ef" stroke-width="8" fill="none" opacity=".7"/>'
                    for i in range(9) for j in range(4))
    return f'<rect x="0" y="{y0}" width="1080" height="{1920 - y0}" fill="{col}"/>{waves}'


def dog(x, y, s, t=0.0, mouth=None, face="joy", flip=False):
    """Cartoon dog (art.animal) + our goggles and orange life vest."""
    if s <= 0:
        return ""
    base = animal(x, y, s, kind="perro", face=face, mouth=mouth, flip=flip,
                  hands=((-150, 60 + 10 * math.sin(t * 8)), (150, 60 - 10 * math.sin(t * 8))))
    tr = f'translate({x},{y}) scale({-s if flip else s},{s})'
    gear = (f'<g transform="{tr}">'
            f'<path d="M-110 40 Q0 70 110 40 L120 240 Q0 270 -120 240 Z" fill="{ORANGE}" stroke="#111" stroke-width="6"/>'
            f'<rect x="-14" y="50" width="28" height="200" fill="#fff" opacity=".8"/>'
            f'<rect x="-150" y="-180" width="300" height="20" rx="10" fill="#111"/>'
            f'<circle cx="-60" cy="-120" r="44" fill="#a8dadc" stroke="#111" stroke-width="10" opacity=".85"/>'
            f'<circle cx="60" cy="-120" r="44" fill="#a8dadc" stroke="#111" stroke-width="10" opacity=".85"/></g>')
    return base + gear


def jetski(x, y, s, col=RED, flip=False):
    """Generic jet ski seen from the side (our drawing, no brand)."""
    if s <= 0:
        return ""
    tr = f'translate({x},{y}) scale({-s if flip else s},{s})'
    return (f'<g transform="{tr}">'
            f'<path d="M-260 0 L240 0 Q300 -10 320 -70 L120 -90 L60 -150 L-120 -150 L-200 -70 L-260 -60 Z" '
            f'fill="{col}" stroke="#111" stroke-width="8"/>'
            f'<rect x="-150" y="-175" width="170" height="40" rx="20" fill="#222"/>'
            f'<path d="M60 -150 L90 -230" stroke="#111" stroke-width="14"/>'
            f'<rect x="60" y="-250" width="90" height="22" rx="10" fill="#111"/>'
            f'<path d="M-260 0 L240 0" stroke="#fff" stroke-width="10"/></g>')


def spray(x, y, s, t):
    if s <= 0:
        return ""
    d = "".join(f'<circle cx="{-40 - i * 35 - (t * 300 + i * 40) % 60:.0f}" cy="{-20 - 25 * math.sin(i + t * 9):.0f}" '
                f'r="{14 + 4 * (i % 3)}" fill="#fff" opacity=".8"/>' for i in range(8))
    return f'<g transform="translate({x},{y}) scale({s:.2f})">{d}</g>'


def island(x, y, s):
    if s <= 0:
        return ""
    return (f'<g transform="translate({x},{y}) scale({s:.2f})">'
            f'<ellipse cx="0" cy="0" rx="300" ry="80" fill="#f4d58d" stroke="#111" stroke-width="6"/>'
            f'<path d="M20 -20 Q40 -200 0 -330" stroke="#7f5539" stroke-width="26" fill="none"/>'
            f'<path d="M0 -330 q-120 -10 -200 60 M0 -330 q120 -10 200 60 M0 -330 q-60 -90 -170 -80 '
            f'M0 -330 q70 -90 170 -70" stroke="#2dc653" stroke-width="34" fill="none" stroke-linecap="round"/></g>')


def swimmer(x, y, s, t, a=0.0, face="shock"):
    """Head + arms above the water: a generic person, mostly hidden by the sea drawn after."""
    return person(x, y + 12 * math.sin(t * 4), s, face=face, mouth=a if a > 0.05 else None,
                  hands=((-170, -150 + 40 * math.sin(t * 8)), (170, -150 - 40 * math.sin(t * 8))), **GUY)


def s0(t, a, W, D):  # hook: neon city, dog on jet ski bursts in
    k = ease((t - wt(W, "perro", D * 0.6)) / 0.6)
    x = -400 + 940 * k
    return (sea(1350, t)
            + jetski(x, 1400, 0.9 * (k > 0), col=PINK)
            + dog(x - 60, 1130, 0.55 * (k > 0), t=t)
            + spray(x - 240, 1390, 1.2 * k, t)
            + badge(540, 700, ease((t - wt(W, "rescata", D * 0.5)) / 0.4), "¡TE RESCATA UN PERRO!", fs=58, rot=-4)
            + person(880, 1640, 0.35, flip=True, face="shock" if k > 0.5 else "smile",
                     mouth=a if a > 0.05 else None, **GIRL))


def s1(t, a, W, D):  # swimming far out, barking
    b = ease((t - wt(W, "ladridos", D * 0.7)) / 0.3)
    woofs = "".join(badge(260 + 560 * (i % 2), 520 + 170 * i, b * (0.6 + 0.1 * math.sin(t * 10 + i)), "¡GUAU!",
                          fill="#fff", fs=60, rot=(-8 if i % 2 else 8)) for i in range(3))
    return (swimmer(540, 1250, 0.45, t, a, face="sad" if b < 0.5 else "shock")
            + sea(1240, t)
            + badge(540, 1600, ease(t / 0.5), "MAR ADENTRO...", fill=CYAN, fs=60, rot=-2)
            + woofs)


def s2(t, a, W, D):  # reveal: goggles, vest, jet ski
    k = ease(t / max(0.3, D * 0.35))
    g = ease((t - wt(W, "gafas", D * 0.4)) / 0.3)
    c = ease((t - wt(W, "chaleco", D * 0.55)) / 0.3)
    m = ease((t - wt(W, "moto", D * 0.75)) / 0.3)
    return (sea(1250, t)
            + jetski(560, 1300, 1.2 * k, col=PINK)
            + dog(500, 1000, 0.75 * k, t=t)
            + badge(260, 700, g, "GAFAS", fill="#fff", fs=56, rot=-6)
            + badge(820, 700, c, "CHALECO", fill=ORANGE, ink="#fff", fs=56, rot=6)
            + badge(540, 1650, m, "MOTO DE AGUA", fill=GOLD, fs=60, rot=-2))


def s3(t, a, W, D):  # ride to a small island
    k = ease(t / max(0.5, D * 0.6))
    x = 120 + 520 * k
    n = ease((t - wt(W, "Cool", D * 0.6)) / 0.4)
    return (island(840, 1260, 1.0)
            + sea(1270, t)
            + jetski(x, 1320, 0.7, col=PINK)
            + dog(x - 40, 1120, 0.4, t=t)
            + person(x + 70, 1180, 0.24, face="joy", hands=((-170, -120), (170, -120)), **GUY)
            + spray(x - 190, 1310, 0.9, t)
            + badge(540, 620, ease(t / 0.4), "RUMBO A UNA ISLA", fill=CYAN, fs=56, rot=-3)
            + badge(540, 1650, n, "«COOL DOG»", fill=GOLD, fs=72, rot=3))


def s4(t, a, W, D):  # press comparison with a real viral dog (no likeness), Rockstar silent
    k = ease((t - wt(W, "real", D * 0.3)) / 0.4)
    r = ease((t - wt(W, "Rocstar", D * 0.8)) / 0.3)
    phone = ('<rect x="330" y="560" width="420" height="700" rx="50" fill="#111"/>'
             '<rect x="355" y="620" width="370" height="580" rx="20" fill="#48cae4"/>'
             '<rect x="355" y="980" width="370" height="220" fill="#0077b6"/>'
             f'<text x="540" y="700" {FONT} font-size="44" text-anchor="middle" fill="#fff">VIRAL</text>')
    return (phone
            + jetski(540, 1000, 0.45 * k, col=GOLD)
            + animal(520, 870, 0.22 * k, kind="perro", face="joy")
            + badge(540, 1380, k, "PERRO REAL DE FLORIDA", fill=PINK, ink="#fff", fs=50, rot=-3)
            + badge(540, 1580, r, "ROCKSTAR NO LO COMENTA", fill="#fff", fs=46, rot=2))


def s5(t, a, W, D):  # beach CTA
    return (car(-300 + 1680 * ((t * 0.25) % 1), 1830, 0.55, color=PINK, wheel_rot=-t * 600)
            + badge(540, 1250, 1.0, "¿TE HA RESCATADO?", fs=58, rot=4 * math.sin(t * 2))
            + dog(540, 840, 0.45, t=t)
            + person(220, 1600, 0.6, hands=((-170, -60), (170, -60)), **GUY)
            + person(860, 1600, 0.6, flip=True, face="joy", mouth=a if a > 0.05 else None,
                     hands=((-150, 240), (170 + 20 * math.sin(t * 12), -120)), **GIRL))


SCENES = [
    dict(bg=bg_neon_city(47), fn=s0, big="🐶", h="Te rescata un perro", sub="Easter egg del juego"),
    dict(bg='<rect width="1080" height="1920" fill="#48cae4"/>', fn=s1, h="Mar adentro", sub="Lo hallaron los jugadores"),
    dict(bg='<rect width="1080" height="1920" fill="#90e0ef"/>', fn=s2, h="Gafas y chaleco", sub="En moto de agua"),
    dict(bg='<rect width="1080" height="1920" fill="#ade8f4"/>', fn=s3, h="A una isla", sub="El perro guay"),
    dict(bg='<rect width="1080" height="1920" fill="#240046"/>', fn=s4, h="¿Un perro real?", sub="Lo dice la prensa"),
    dict(bg=bg_beach_sunset(), fn=s5, h="¿Te ha rescatado?", sub="Sígueme: más de Leonida"),
]

META = dict(
    title="En GTA 6 te rescata un perro en moto de agua #shorts",
    thumb="¡TE RESCATA UN PERRO!",
    description="Los jugadores de Grand Theft Auto VI han descubierto que si nadas demasiado lejos mar adentro, "
                "aparece un perro con gafas y chaleco salvavidas pilotando una moto de agua que te lleva a una isla "
                "pequeña. Ya lo llaman «Cool Dog». La prensa lo compara con un perro real de Florida que se hizo viral "
                "montando en moto de agua; Rockstar Games no lo ha comentado. Lo cuentan medios como Video Games "
                "Chronicle y Game Informer. Sin spoilers. Arte propio, sin capturas ni personajes del juego. "
                "#gta6 #gtavi #eastereggs #secretos #leonida",
    tags=["GTA 6", "GTA VI", "GTA 6 easter egg", "GTA 6 perro", "GTA 6 cool dog", "GTA 6 moto de agua",
          "GTA 6 secretos", "easter eggs GTA 6", "Leonida", "GTA 6 curiosidades", "jet ski dog"],
    made_for_kids=False,
)

facts = [
    ("GTA 6 salió el 19-11-2026 en PS5 y Xbox Series X|S (sin PC anunciado)",
     "ideas.md #2 (Take-Two, resultados 09-11-2026); 0016-0017", "consultado 2026-12-12"),
    ("Si nadas demasiado lejos mar adentro, al rato se oyen ladridos y aparece un perro con gafas y chaleco salvavidas "
     "en moto de agua que te lleva a una isla pequeña; los jugadores lo llaman 'Cool Dog'",
     "Video Games Chronicle (videogameschronicle.com/guide/gta-6-cool-dog-jet-ski-rewards); Game Informer "
     "(gameinformer.com/tips-tricks/2026/11/25/grand-theft-auto-vis-breakout-star-is-cool-dog-heres-how-to-meet-them); "
     "Dot Esports; también Dexerto (wiki), Gfinity, Noobfeed, Kami Labs",
     "consultado 2026-12-12 por resúmenes de búsqueda (webs no accesibles desde la sesión)"),
    ("La prensa lo compara con un perro real de Fort Lauderdale (Florida) que se hizo viral en mayo de 2026 montando en "
     "moto de agua; Rockstar no lo ha relacionado",
     "Keengamer, Earlygame (también toy-people)", "consultado 2026-12-12 por resúmenes de búsqueda; nombres fuera"),
    ("Lo encontraron los jugadores; Rockstar no lo ha comentado", "resúmenes de búsqueda", "consultado 2026-12-12"),
    ("NO usados: tiempo de nado necesario (de 1 a 5 min según guías), ubicación (Gambit's Bay/Key Lento, Leonida Bay), "
     "cartera con 1.218 $ como premio, nombre 'Dog Island', raza del perro, nombres del perro real y su dueño",
     "guías", "descartado: difiere entre medios o son particulares"),
]
