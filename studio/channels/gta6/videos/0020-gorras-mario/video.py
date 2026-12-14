"""EASTER EGG #20 — El bloque flotante con gorras "de fontanero" (guiño a Super Mario) (juego publicado).

GTA 6 salió el 19-11-2026 (PS5 y Xbox Series X|S). Los jugadores encontraron, en unas ruinas del bosque al norte de
Vice City (Moreau, Lummox County), un bloque flotante: si lo golpeas (saltando o, según Kotaku, disparando) suelta dos
gorras con una "J" y una "L" para Jason y Lucia, guiño a las gorras de Mario y Luigi.
Prensa: Kotaku (gta-6-includes-a-mario-and-luigi-easter-egg-2000759536, Zack Zwiezen), Nintendo Life (11/2026);
también TweakTown, Nintendo Wire (23/11/2026), Vandal (guía), Dexerto (wiki), Gfinity, Keengamer.
Rockstar no lo ha comentado ni hay colaboración con Nintendo anunciada. Fuera: ruina exacta (Lawton Co. Paper Mill
vs Water Wheel Meditation), cómo hacer aparecer el bloque (algunas guías: alucinación con droga; no se cuenta), colores.

Own art only: forest ruins, a GENERIC golden block with a star (no "?" block, no Nintendo character, no logo),
two generic caps with the letters J and L, generic hosts (0007-0019). No screenshot, game character or real person.
"""
import math
from art import person, car, bg_neon_city, bg_beach_sunset
from core import ease, wt

TAG = "EASTER EGG"

LINES = [
    # Fonética: "Ge te a seis" = GTA 6; "Rocstar" = Rockstar; "Vais Síti" = Vice City.
    "En Ge te a seis hay un guiño a Super Mario escondido en el bosque. ¿Lo sabías?",
    "Lo descubrieron los jugadores en unas ruinas perdidas entre los árboles, al norte de Vais Síti.",
    "Sube a las ruinas y verás un bloque flotando en el aire, como en los juegos de plataformas.",
    "Golpéalo y salen dos gorras: una con la jota de Jason y otra con la ele de Lucia, como Mario y Luigi.",
    "Rocstar no ha dicho nada oficial, pero las gorras te las puedes poner de verdad en el juego.",
    "¿Ya tienes la tuya? Cuéntamelo en comentarios. ¡Sígueme para más secretos de Leonida!",
]

GUY = dict(skin="tan", hair="short", haircol="#111", shirt="#4df3ff", pants="#1d3557")
GIRL = dict(skin="dark", hair="curly", haircol="#1b1b1b", shirt="#ffd60a", pants="#3a0ca3", glasses=True)
PINK, CYAN, GOLD, GREEN, FOREST = "#ff4fd8", "#4df3ff", "#ffd60a", "#80ff72", "#1b4332"
FONT = 'font-family="DejaVu Sans" font-weight="bold"'


def badge(x, y, s, txt, fill=GOLD, ink="#111", rot=0.0, fs=72):
    if s <= 0:
        return ""
    w = max(380, fs * 0.72 * len(txt) + 90)
    return (f'<g transform="translate({x},{y}) rotate({rot:.1f}) scale({s:.2f})">'
            f'<rect x="{-w / 2}" y="-70" width="{w}" height="140" rx="70" fill="{fill}" stroke="#111" stroke-width="8"/>'
            f'<text y="{fs // 3}" {FONT} font-size="{fs}" text-anchor="middle" fill="{ink}">{txt}</text></g>')


def woods():
    trees = "".join(
        f'<rect x="{x - 25}" y="{y}" width="50" height="420" fill="#5c3d2e"/>'
        f'<circle cx="{x}" cy="{y}" r="{150 + (i % 3) * 30}" fill="{"#2d6a4f" if i % 2 else "#40916c"}" stroke="#111" '
        f'stroke-width="6"/>'
        for i, (x, y) in enumerate([(60, 700), (300, 560), (800, 600), (1030, 720), (180, 1000), (920, 1020)]))
    return (f'<rect width="1080" height="1920" fill="#95d5b2"/>{trees}'
            f'<rect y="1380" width="1080" height="540" fill="{FOREST}"/>')


def ruins(x, y, s):
    """Broken brick walls of an old building (our drawing)."""
    if s <= 0:
        return ""
    bricks = "".join(f'<rect x="{-380 + (c * 90) + (r % 2) * 45}" y="{-r * 50}" width="86" height="46" fill="#9c6644" '
                     f'stroke="#5c3d2e" stroke-width="4"/>'
                     for r in range(7) for c in range(9) if not (2 < c < 6 and r > 2) and c * 7 + r * 3 < 70)
    return f'<g transform="translate({x},{y}) scale({s:.2f})">{bricks}</g>'


def block(x, y, s, t, hit=0.0):
    """Generic floating golden block with a star (not the Nintendo '?' block)."""
    if s <= 0:
        return ""
    bob = 14 * math.sin(t * 3) - 60 * math.sin(math.pi * min(hit, 1))
    pts = " ".join(f"{(60 if i % 2 == 0 else 26) * math.cos(math.radians(-90 + 36 * i)):.0f},"
                   f"{(60 if i % 2 == 0 else 26) * math.sin(math.radians(-90 + 36 * i)):.0f}" for i in range(10))
    glow = 0.4 + 0.3 * math.sin(t * 6)
    return (f'<g transform="translate({x},{y + bob:.0f}) scale({s:.2f})">'
            f'<circle r="190" fill="{GOLD}" opacity="{glow:.2f}"/>'
            f'<rect x="-120" y="-120" width="240" height="240" rx="18" fill="#f4a261" stroke="#111" stroke-width="10"/>'
            f'<rect x="-100" y="-100" width="200" height="200" rx="10" fill="{GOLD}"/>'
            f'<polygon points="{pts}" fill="#fff" stroke="#111" stroke-width="6"/></g>')


def cap(x, y, s, col, letter, rot=0.0):
    """Generic baseball cap with a letter on a white circle."""
    if s <= 0:
        return ""
    return (f'<g transform="translate({x},{y}) rotate({rot:.1f}) scale({s:.2f})">'
            f'<path d="M-130 20 Q-120 -140 0 -140 Q120 -140 130 20 Z" fill="{col}" stroke="#111" stroke-width="8"/>'
            f'<path d="M60 10 Q200 0 240 40 L60 40 Z" fill="{col}" stroke="#111" stroke-width="8"/>'
            f'<circle cx="0" cy="-60" r="50" fill="#fff" stroke="#111" stroke-width="6"/>'
            f'<text y="-38" {FONT} font-size="64" text-anchor="middle" fill="{col}">{letter}</text></g>')


def s0(t, a, W, D):  # hook: neon city, block appears
    k = ease((t - wt(W, "Mario", D * 0.3)) / 0.5)
    return (block(540, 1050, 1.0 * k, t)
            + badge(540, 600, ease((t - wt(W, "bosque", D * 0.6)) / 0.4), "¡GUIÑO A SUPER MARIO!", fs=54, rot=-4)
            + person(860, 1720, 0.45, flip=True, face="shock" if k > 0.5 else "smile",
                     mouth=a if a > 0.05 else None, **GIRL))


def s1(t, a, W, D):  # ruins in the woods
    k = ease((t - wt(W, "ruinas", D * 0.4)) / 0.5)
    return (woods()
            + ruins(540, 1360, 1.0 * k)
            + badge(540, 400, ease((t - wt(W, "norte", D * 0.7)) / 0.4), "RUINAS EN EL BOSQUE", fill=CYAN, fs=56,
                    rot=-3)
            + person(200, 1760, 0.5, face="smile", mouth=a if a > 0.05 else None,
                     hands=((-170, -80), (170, -80)), **GUY))


def s2(t, a, W, D):  # floating block
    b = ease((t - wt(W, "bloque", D * 0.4)) / 0.5)
    return (woods()
            + ruins(540, 1360, 1.0)
            + block(540, 780, 0.9 * b, t)
            + badge(540, 1520, b, "UN BLOQUE FLOTANTE", fill=GOLD, fs=56, rot=3)
            + person(860, 1760, 0.45, flip=True, face="shock", hands=((-150, -120), (150, -120)), **GIRL))


def s3(t, a, W, D):  # hit -> two caps pop out
    h = (t - wt(W, "Golpéalo", D * 0.1)) / 0.5
    j = ease((t - wt(W, "Jason", D * 0.4)) / 0.4)
    l = ease((t - wt(W, "Lucia", D * 0.6)) / 0.4)
    return (woods()
            + block(540, 760, 0.9, t, hit=max(0.0, h))
            + cap(330, 760 + 400 * j, 0.9 * j, PINK, "J", rot=-8)
            + cap(750, 760 + 400 * l, 0.9 * l, "#2ec4b6", "L", rot=8)
            + badge(540, 1520, max(j, l), "J + L", fill="#fff", fs=72, rot=-2)
            + badge(540, 1720, l, "COMO MARIO Y LUIGI", fill=PINK, ink="#fff", fs=48, rot=2))


def s4(t, a, W, D):  # Rockstar silent, caps wearable
    r = ease((t - wt(W, "Rocstar", D * 0.2)) / 0.4)
    f = ease((t - wt(W, "poner", D * 0.7)) / 0.4)
    return (cap(330, 900, 0.9, PINK, "J", rot=-6 + 4 * math.sin(t * 2))
            + cap(750, 900, 0.9, "#2ec4b6", "L", rot=6 - 4 * math.sin(t * 2))
            + badge(540, 1320, r, "ROCKSTAR NO LO COMENTA", fill="#fff", fs=46, rot=-2)
            + badge(540, 1520, f, "LO HALLARON LOS FANS", fill=PINK, ink="#fff", fs=50, rot=3))


def s5(t, a, W, D):  # beach CTA
    return (car(-300 + 1680 * ((t * 0.25) % 1), 1830, 0.55, color=PINK, wheel_rot=-t * 600)
            + badge(540, 1150, 1.0, "¿YA TIENES LA TUYA?", fs=56, rot=4 * math.sin(t * 2))
            + block(540, 800, 0.6, t)
            + person(220, 1600, 0.6, hands=((-170, -60), (170, -60)), cap=PINK, **GUY)
            + person(860, 1600, 0.6, flip=True, face="joy", mouth=a if a > 0.05 else None, cap="#2ec4b6",
                     hands=((-150, 240), (170 + 20 * math.sin(t * 12), -120)), **GIRL))


SCENES = [
    dict(bg=bg_neon_city(61), fn=s0, big="🧢", h="Guiño a Super Mario", sub="Easter egg del juego"),
    dict(bg='<rect width="1080" height="1920" fill="#95d5b2"/>', fn=s1, h="Ruinas en el bosque",
         sub="Lo hallaron los jugadores"),
    dict(bg='<rect width="1080" height="1920" fill="#95d5b2"/>', fn=s2, h="Un bloque flotante", sub="Sube a las ruinas"),
    dict(bg='<rect width="1080" height="1920" fill="#95d5b2"/>', fn=s3, h="Gorras J y L", sub="Para Jason y Lucia"),
    dict(bg='<rect width="1080" height="1920" fill="#240046"/>', fn=s4, h="Se pueden llevar", sub="Rockstar no dice nada"),
    dict(bg=bg_beach_sunset(), fn=s5, h="¿Ya tienes la tuya?", sub="Sígueme: más de Leonida"),
]

META = dict(
    title="GTA 6 esconde un guiño a Super Mario en el bosque #shorts",
    thumb="¡GUIÑO A SUPER MARIO!",
    description="Los jugadores de Grand Theft Auto VI han encontrado un guiño a Super Mario: en unas ruinas del bosque, "
                "al norte de Vice City, aparece un bloque flotante que suelta dos gorras con una J y una L para Jason y "
                "Lucia, como las de Mario y Luigi. Rockstar Games no lo ha comentado. Lo cuentan medios como Kotaku y "
                "Nintendo Life. Sin spoilers. Arte propio, sin capturas ni personajes del juego ni de Nintendo. "
                "#gta6 #gtavi #eastereggs #secretos #leonida",
    tags=["GTA 6", "GTA VI", "GTA 6 easter egg", "GTA 6 Super Mario", "GTA 6 Mario y Luigi", "GTA 6 gorras",
          "GTA 6 secretos", "easter eggs GTA 6", "Leonida", "GTA 6 curiosidades"],
    made_for_kids=False,
)

facts = [
    ("GTA 6 salió el 19-11-2026 en PS5 y Xbox Series X|S (sin PC anunciado)",
     "ideas.md #2 (Take-Two, resultados 09-11-2026); 0016-0019", "consultado 2026-12-14"),
    ("En unas ruinas del bosque de Moreau (Lummox County, al norte de Vice City) aparece un bloque flotante; al "
     "golpearlo suelta dos gorras con 'J' (Jason) y 'L' (Lucia), guiño a Mario y Luigi; se pueden llevar",
     "Kotaku (kotaku.com/gta-6-includes-a-mario-and-luigi-easter-egg-2000759536); Nintendo Life "
     "(nintendolife.com/news/2026/11/random-gta-6-hides-an-adorable-mario-and-luigi-easter-egg-in-its-massive-world); "
     "también TweakTown, Nintendo Wire (23-11-2026), Vandal (guía), Dexerto (wiki), Gfinity, Keengamer",
     "consultado 2026-12-14 por resúmenes de búsqueda (webs no accesibles desde la sesión)"),
    ("Kotaku: el bloque se vio tras subir a las ruinas; no pudo romperlo saltando y lo disparó",
     "Kotaku (Zack Zwiezen)", "consultado 2026-12-14; en voz solo 'golpéalo'"),
    ("Lo encontraron los jugadores; Rockstar no lo ha comentado; sin colaboración con Nintendo anunciada",
     "resúmenes de búsqueda (Cut.Pro, Kotaku)", "consultado 2026-12-14"),
    ("NO usados: ruina exacta (Lawton Co. Paper Mill según Dexerto/games.gg; Water Wheel Meditation según otras "
     "guías), activación por alucinación con droga (solo guías), colores de las gorras (difieren), quién lo halló",
     "guías", "descartado: difiere entre medios, solo guías o no apto"),
]
