"""EASTER EGG #19 — Las tortugas ninja escondidas en una alcantarilla (juego publicado).

GTA 6 salió el 19-11-2026 (PS5 y Xbox Series X|S). Los jugadores encontraron, de noche, junto a la salida de una
alcantarilla con un brillo verde, cuatro tortugas y una rata: guiño a las Tortugas Ninja y a su maestro rata.
Prensa: Vice (gta-6-tmnt-easter-egg-location: recomienda ir después de las 22:00 del juego), Insider Gaming
(gta-6-teenage-mutant-ninja-turtles-easter-egg); también Complex, Gfinity, Noobfeed, Dexerto (wiki), games.gg.
Rockstar no lo ha comentado. Fuera: ubicación exacta (Vice/games.gg: al sur del lago Tallaloko; Noobfeed/Dexerto:
al norte de Millport, difiere), cartas ocultas y escaneo del moco verde (solo guías menores).

Own art only: sewer outlet, green glow, four GENERIC turtle silhouettes in the dark (no bandanas, no weapons, no
likeness of the franchise characters), a generic rat silhouette, generic hosts (0007-0018). No logo, screenshot,
game character or real person likeness.
"""
import math
from art import person, car, bg_neon_city, bg_beach_sunset
from core import ease, wt

TAG = "EASTER EGG"

LINES = [
    # Fonética: "Ge te a seis" = GTA 6; "Rocstar" = Rockstar.
    "En Ge te a seis hay unas tortugas ninja escondidas en una alcantarilla. ¿Las has visto?",
    "Lo descubrieron los jugadores: tienes que ir de noche, porque de día no aparecen.",
    "Busca la salida de una alcantarilla con un brillo verde muy raro saliendo del agua.",
    "Allí, en la oscuridad, hay cuatro tortugas... y una rata, igual que su maestro en los dibujos.",
    "Rocstar no ha dicho nada oficial, pero los fans ya lo cuentan entre sus guiños favoritos.",
    "¿Las has encontrado tú? Cuéntamelo en comentarios. ¡Sígueme para más secretos de Leonida!",
]

GUY = dict(skin="tan", hair="short", haircol="#111", shirt="#4df3ff", pants="#1d3557", cap="#ff4fd8")
GIRL = dict(skin="dark", hair="curly", haircol="#1b1b1b", shirt="#ffd60a", pants="#3a0ca3", glasses=True)
PINK, CYAN, GOLD, GREEN, NIGHT = "#ff4fd8", "#4df3ff", "#ffd60a", "#80ff72", "#10002b"
FONT = 'font-family="DejaVu Sans" font-weight="bold"'


def badge(x, y, s, txt, fill=GOLD, ink="#111", rot=0.0, fs=72):
    if s <= 0:
        return ""
    w = max(380, fs * 0.72 * len(txt) + 90)
    return (f'<g transform="translate({x},{y}) rotate({rot:.1f}) scale({s:.2f})">'
            f'<rect x="{-w / 2}" y="-70" width="{w}" height="140" rx="70" fill="{fill}" stroke="#111" stroke-width="8"/>'
            f'<text y="{fs // 3}" {FONT} font-size="{fs}" text-anchor="middle" fill="{ink}">{txt}</text></g>')


def sky(moon=1.0):
    stars = "".join(f'<circle cx="{(i * 197) % 1080}" cy="{(i * 131) % 700}" r="{3 + i % 3}" fill="#fff" opacity=".7"/>'
                    for i in range(30))
    return (f'<rect width="1080" height="1920" fill="{NIGHT}"/>{stars}'
            f'<circle cx="910" cy="640" r="{90 * moon:.0f}" fill="#fff3b0"/>')


def sewer(x, y, s, t, glow=1.0):
    """Concrete drain pipe opening with green glowing water (our drawing)."""
    if s <= 0:
        return ""
    g = glow * (0.6 + 0.4 * math.sin(t * 5))
    return (f'<g transform="translate({x},{y}) scale({s:.2f})">'
            f'<rect x="-420" y="-380" width="840" height="520" fill="#6c757d" stroke="#111" stroke-width="8"/>'
            f'<ellipse cx="0" cy="-60" rx="300" ry="260" fill="#212529" stroke="#adb5bd" stroke-width="30"/>'
            f'<ellipse cx="0" cy="-60" rx="260" ry="220" fill="{GREEN}" opacity="{0.35 * g:.2f}"/>'
            f'<path d="M-280 80 Q0 40 280 80 L360 260 L-360 260 Z" fill="{GREEN}" opacity="{0.55 * g + 0.2:.2f}"/>'
            f'<ellipse cx="0" cy="200" rx="{340 + 20 * math.sin(t * 3):.0f}" ry="40" fill="{GREEN}" '
            f'opacity="{0.5 * g:.2f}"/></g>')


def turtle(x, y, s, t=0.0, i=0, lit=0.0):
    """Generic turtle silhouette standing up, only glowing eyes visible (no bandana, no weapon)."""
    if s <= 0:
        return ""
    bob = 8 * math.sin(t * 4 + i)
    body = "#1b4332" if lit < 0.5 else "#40916c"
    return (f'<g transform="translate({x},{y + bob:.0f}) scale({s:.2f})">'
            f'<ellipse cx="0" cy="40" rx="110" ry="150" fill="#081c15" stroke="#111" stroke-width="6"/>'
            f'<ellipse cx="0" cy="50" rx="80" ry="120" fill="{body}"/>'
            f'<path d="M-60 0 H60 M-60 60 H60 M0 -60 V160" stroke="#081c15" stroke-width="6" opacity=".6"/>'
            f'<circle cx="0" cy="-150" r="80" fill="{body}" stroke="#111" stroke-width="6"/>'
            f'<circle cx="-28" cy="-160" r="14" fill="#fff"/><circle cx="28" cy="-160" r="14" fill="#fff"/>'
            f'<rect x="-90" y="180" width="50" height="80" rx="20" fill="{body}"/>'
            f'<rect x="40" y="180" width="50" height="80" rx="20" fill="{body}"/></g>')


def rat(x, y, s, t=0.0):
    """Generic standing rat silhouette with glowing eyes and long tail."""
    if s <= 0:
        return ""
    return (f'<g transform="translate({x},{y}) scale({s:.2f})">'
            f'<path d="M60 200 Q220 230 {200 + 30 * math.sin(t * 3):.0f} 80" stroke="#3c3c3c" stroke-width="14" '
            f'fill="none" stroke-linecap="round"/>'
            f'<ellipse cx="0" cy="80" rx="90" ry="150" fill="#3c3c3c" stroke="#111" stroke-width="6"/>'
            f'<ellipse cx="0" cy="-110" rx="70" ry="60" fill="#3c3c3c" stroke="#111" stroke-width="6"/>'
            f'<path d="M-30 -110 L0 -40 L30 -110" fill="#3c3c3c"/>'
            f'<circle cx="-70" cy="-170" r="38" fill="#e5989b" stroke="#111" stroke-width="6"/>'
            f'<circle cx="70" cy="-170" r="38" fill="#e5989b" stroke="#111" stroke-width="6"/>'
            f'<circle cx="-25" cy="-120" r="10" fill="#ffd60a"/><circle cx="25" cy="-120" r="10" fill="#ffd60a"/>'
            f'<path d="M-40 260 V300 M40 260 V300" stroke="#3c3c3c" stroke-width="30"/></g>')


def clock(x, y, s, t):
    if s <= 0:
        return ""
    a = t * 90
    return (f'<g transform="translate({x},{y}) scale({s:.2f})">'
            f'<circle r="150" fill="#fff" stroke="#111" stroke-width="12"/>'
            f'<path d="M0 0 L0 -100" stroke="#111" stroke-width="14" transform="rotate({a:.0f})"/>'
            f'<path d="M0 0 L60 0" stroke="#e63946" stroke-width="16" transform="rotate({-60 + a / 12:.0f})"/>'
            f'<circle r="14" fill="#111"/></g>')


def s0(t, a, W, D):  # hook: neon city, shells peeking out of the glow
    k = ease((t - wt(W, "tortugas", D * 0.3)) / 0.5)
    return (sewer(540, 1250, 0.9, t)
            + "".join(turtle(330 + 180 * i, 1180, 0.45 * k, t, i) for i in range(4))
            + badge(540, 640, ease((t - wt(W, "alcantarilla", D * 0.6)) / 0.4), "¡TORTUGAS EN LA ALCANTARILLA!",
                    fs=46, rot=-4)
            + person(900, 1720, 0.35, flip=True, face="shock" if k > 0.5 else "smile",
                     mouth=a if a > 0.05 else None, **GIRL))


def s1(t, a, W, D):  # only at night
    k = ease((t - wt(W, "noche", D * 0.5)) / 0.5)
    return (sky(k)
            + clock(540, 850, 1.0, t)
            + badge(540, 1150, k, "SOLO DE NOCHE", fill=CYAN, fs=64, rot=-3)
            + person(540, 1700, 0.55, face="smile", mouth=a if a > 0.05 else None,
                     hands=((-170, -80), (170, -80)), **GUY))


def s2(t, a, W, D):  # green glow from the drain
    g = ease((t - wt(W, "brillo", D * 0.5)) / 0.4)
    return (sky()
            + sewer(540, 1150, 1.1, t, glow=0.3 + 0.7 * g)
            + badge(540, 600, g, "BRILLO VERDE", fill=GREEN, fs=64, rot=3)
            + person(180, 1720, 0.4, face="shock", hands=((-150, -120), (150, -120)), **GUY))


def s3(t, a, W, D):  # four turtles + a rat
    k = ease((t - wt(W, "cuatro", D * 0.3)) / 0.4)
    r = ease((t - wt(W, "rata", D * 0.6)) / 0.4)
    return (sky()
            + sewer(540, 1150, 1.1, t)
            + "".join(turtle(240 + 200 * i, 1150, 0.5 * ease(k * 4 - i), t, i) for i in range(4))
            + rat(540, 1520, 0.5 * r, t)
            + badge(540, 1820, k * (r < 0.5), "4 TORTUGAS", fill=GREEN, fs=64, rot=-3)
            + badge(540, 1820, r, "+ UNA RATA", fill="#fff", fs=56, rot=2))


def s4(t, a, W, D):  # Rockstar silent, fans love it
    r = ease((t - wt(W, "Rocstar", D * 0.2)) / 0.4)
    f = ease((t - wt(W, "favoritos", D * 0.7)) / 0.4)
    return (sewer(540, 1150, 0.8, t)
            + "".join(turtle(330 + 180 * i, 1080, 0.4, t, i) for i in range(4))
            + badge(540, 1420, r, "ROCKSTAR NO LO COMENTA", fill="#fff", fs=46, rot=-2)
            + badge(540, 1620, f, "LO HALLARON LOS FANS", fill=PINK, ink="#fff", fs=50, rot=3))


def s5(t, a, W, D):  # beach CTA
    return (car(-300 + 1680 * ((t * 0.25) % 1), 1830, 0.55, color=PINK, wheel_rot=-t * 600)
            + badge(540, 1250, 1.0, "¿LAS HAS VISTO?", fs=60, rot=4 * math.sin(t * 2))
            + "".join(turtle(390 + 100 * i, 1500, 0.28, t, i, lit=1.0) for i in range(4))
            + person(220, 1600, 0.6, hands=((-170, -60), (170, -60)), **GUY)
            + person(860, 1600, 0.6, flip=True, face="joy", mouth=a if a > 0.05 else None,
                     hands=((-150, 240), (170 + 20 * math.sin(t * 12), -120)), **GIRL))


SCENES = [
    dict(bg=bg_neon_city(53), fn=s0, big="🐢", h="Tortugas escondidas", sub="Easter egg del juego"),
    dict(bg=f'<rect width="1080" height="1920" fill="{NIGHT}"/>', fn=s1, h="Solo de noche", sub="Lo hallaron los jugadores"),
    dict(bg=f'<rect width="1080" height="1920" fill="{NIGHT}"/>', fn=s2, h="Brillo verde", sub="Salida de una alcantarilla"),
    dict(bg=f'<rect width="1080" height="1920" fill="{NIGHT}"/>', fn=s3, h="4 tortugas y una rata", sub="Guiño a las Tortugas Ninja"),
    dict(bg='<rect width="1080" height="1920" fill="#240046"/>', fn=s4, h="¿Lo has visto?", sub="Rockstar no dice nada"),
    dict(bg=bg_beach_sunset(), fn=s5, h="¿Las has encontrado?", sub="Sígueme: más de Leonida"),
]

META = dict(
    title="Las Tortugas Ninja están escondidas en GTA 6 #shorts",
    thumb="¡TORTUGAS EN LA ALCANTARILLA!",
    description="Los jugadores de Grand Theft Auto VI han encontrado un guiño a las Tortugas Ninja: de noche, junto a "
                "la salida de una alcantarilla con brillo verde, aparecen cuatro tortugas y una rata. Rockstar Games no "
                "lo ha comentado. Lo cuentan medios como Vice e Insider Gaming. Sin spoilers. Arte propio, sin capturas "
                "ni personajes del juego ni de la franquicia. #gta6 #gtavi #eastereggs #secretos #leonida",
    tags=["GTA 6", "GTA VI", "GTA 6 easter egg", "GTA 6 tortugas ninja", "GTA 6 TMNT", "GTA 6 alcantarilla",
          "GTA 6 secretos", "easter eggs GTA 6", "Leonida", "GTA 6 curiosidades"],
    made_for_kids=False,
)

facts = [
    ("GTA 6 salió el 19-11-2026 en PS5 y Xbox Series X|S (sin PC anunciado)",
     "ideas.md #2 (Take-Two, resultados 09-11-2026); 0016-0018", "consultado 2026-12-13"),
    ("De noche, junto a la salida de una alcantarilla con brillo verde, hay cuatro tortugas y una rata: guiño a las "
     "Tortugas Ninja y a su maestro rata (Splinter)",
     "Vice (vice.com/en/article/gta-6-tmnt-easter-egg-location/); Insider Gaming "
     "(insider-gaming.com/gta-6-teenage-mutant-ninja-turtles-easter-egg/); también Complex, Gfinity, Noobfeed, "
     "Dexerto (wiki), games.gg",
     "consultado 2026-12-13 por resúmenes de búsqueda (webs no accesibles desde la sesión)"),
    ("Solo de noche: Vice recomienda después de las 22:00 del juego; Dexerto, 'after dark'",
     "Vice; Dexerto", "consultado 2026-12-13; en voz solo 'de noche'"),
    ("Lo encontraron los jugadores; Rockstar no lo ha comentado", "resúmenes de búsqueda", "consultado 2026-12-13"),
    ("NO usados: ubicación (sur del lago Tallaloko según Vice/games.gg; norte de Millport según Noobfeed/Dexerto), "
     "cartas ocultas y escaneo del moco verde, fecha exacta del hallazgo",
     "guías", "descartado: difiere entre medios o solo guías menores"),
]
