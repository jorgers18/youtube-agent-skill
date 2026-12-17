"""EASTER EGG #23 — El piso de Dexter en Vice City (juego publicado).

GTA 6 salió el 19-11-2026 (PS5 y Xbox Series X|S). Los jugadores encontraron en Washington Island (Vice Beach, Vice
City) un bloque de pisos calcado al de Dexter Morgan, el forense de la serie "Dexter" (ambientada en Miami). El edificio
se llama "Trinity Apartments", guiño al villano Trinity de la 4.ª temporada. Cerca, en un muelle, hay un barco que
recuerda al "Slice of Life" de Dexter. Rockstar no lo ha confirmado.
Prensa: GamesRadar ("GTA 6 is a movie and TV goldmine... Dexter's apartment"), Kotaku en español
(es.kotaku.com/gta-6-mejores-easter-eggs-secretos-ubicaciones-2000058775); también TheWrap, GameRant, Bloody Disgusting,
Keengamer, Beebom.
Fuera: planta/puerta exacta del piso, si se puede entrar, cuándo se desbloquea, nombre del barco en el juego, kit del
tejado (cuchillo, jeringa...) y "cuarto de matar" en Key Lento (temas oscuros y ubicación que difiere entre medios).

Own art only: a GENERIC pastel apartment block with a sign "TRINITY APTS" drawn by us, a generic small cabin boat,
generic hosts (0007-0022). No screenshot, game or TV character, actor likeness, logo or real person.
"""
import math
from art import person, car, bg_neon_city, bg_beach_sunset
from core import ease, wt

TAG = "EASTER EGG"

LINES = [
    # Fonética: "Ge te a seis" = GTA 6; "Déxter" = Dexter; "Vais Síti" = Vice City; "Guásinton Áiland" = Washington
    # Island; "Trínity" = Trinity; "Rocstar" = Rockstar.
    "En Ge te a seis puedes visitar la casa de Déxter, el forense de la serie de Miami. ¿Lo sabías?",
    "Lo descubrieron los jugadores en Vais Síti: en Guásinton Áiland hay un bloque de pisos clavado al de la serie.",
    "Y el nombre lo dice todo: se llama Trínity Apartments, como el villano Trínity de la cuarta temporada.",
    "Muy cerca, en el muelle, hay un barco que recuerda muchísimo al de Déxter. Y no es el único guiño de la serie.",
    "Rocstar no lo ha confirmado, pero la prensa ya lo cuenta entre los mejores secretos de Leonida.",
    "¿Te gustaría un piso así en Vais Síti? Cuéntamelo en comentarios. ¡Sígueme para más secretos de Leonida!",
]

GUY = dict(skin="tan", hair="short", haircol="#111", shirt="#4df3ff", pants="#1d3557")
GIRL = dict(skin="dark", hair="curly", haircol="#1b1b1b", shirt="#ffd60a", pants="#3a0ca3", glasses=True)
PINK, CYAN, GOLD, LIME, RED = "#ff4fd8", "#4df3ff", "#ffd60a", "#80ffdb", "#e63946"
FONT = 'font-family="DejaVu Sans" font-weight="bold"'


def badge(x, y, s, txt, fill=GOLD, ink="#111", rot=0.0, fs=72):
    if s <= 0:
        return ""
    w = max(380, fs * 0.72 * len(txt) + 90)
    return (f'<g transform="translate({x},{y}) rotate({rot:.1f}) scale({s:.2f})">'
            f'<rect x="{-w / 2}" y="-70" width="{w}" height="140" rx="70" fill="{fill}" stroke="#111" stroke-width="8"/>'
            f'<text y="{fs // 3}" {FONT} font-size="{fs}" text-anchor="middle" fill="{ink}">{txt}</text></g>')


def street(t):
    """Sunny Vice Beach street with palms and sea (our drawing)."""
    palms = "".join(f'<g transform="translate({x},1180)"><rect x="-12" y="-380" width="24" height="380" fill="#8d5524"/>'
                    + "".join(f'<ellipse cx="{dx}" cy="-390" rx="110" ry="28" fill="#2a9d8f" '
                              f'transform="rotate({a + 6 * math.sin(t * 2):.0f} 0 -390)"/>' for dx, a in ((-60, -25), (60, 25), (0, 0)))
                    + '</g>' for x in (90, 990))
    return (f'<rect width="1080" height="1920" fill="#90e0ef"/><circle cx="900" cy="560" r="110" fill="{GOLD}"/>'
            f'<rect y="1180" width="1080" height="740" fill="#adb5bd"/><rect y="1180" width="1080" height="30" fill="#ced4da"/>'
            f'{palms}')


def building(x, y, s, t, lit=0.0):
    """Generic two-storey pastel apartment block with outdoor stairs (not a real or TV building)."""
    if s <= 0:
        return ""
    wins = ""
    for row in range(2):
        for col in range(4):
            hot = lit > 0 and row == 1 and col == 3
            fill = GOLD if hot and int(t * 4) % 2 == 0 else "#caf0f8"
            wins += (f'<rect x="{-330 + col * 170}" y="{-420 + row * 220}" width="110" height="120" rx="8" fill="{fill}" '
                     f'stroke="#111" stroke-width="6"/>')
    arrow = (f'<polygon points="{240},{-560 - 20 * abs(math.sin(t * 5)):.0f} {300},{-460} {180},{-460}" fill="{RED}" '
             f'stroke="#111" stroke-width="6" transform="rotate(180 240 -510)"/>' if lit > 0 else "")
    return (f'<g transform="translate({x},{y}) scale({s:.2f})">'
            f'<rect x="-400" y="-480" width="800" height="480" fill="#ffc8dd" stroke="#111" stroke-width="10"/>'
            f'<rect x="-400" y="-260" width="800" height="18" fill="#fff" stroke="#111" stroke-width="4"/>'
            f'{wins}'
            f'<polygon points="360,0 360,-260 420,-260 420,0" fill="#e9ecef" stroke="#111" stroke-width="6"/>'
            + "".join(f'<line x1="360" y1="{-20 - i * 40}" x2="420" y2="{-20 - i * 40}" stroke="#111" stroke-width="5"/>'
                      for i in range(6))
            + f'<rect x="-260" y="-600" width="520" height="100" rx="14" fill="{CYAN}" stroke="#111" stroke-width="8"/>'
              f'<text x="0" y="-530" {FONT} font-size="58" text-anchor="middle" fill="#111">TRINITY APTS</text>'
              f'<rect x="-60" y="-120" width="120" height="120" fill="#6c584c" stroke="#111" stroke-width="6"/>'
            f'{arrow}</g>')


def sea(t):
    waves = "".join(f'<path d="M{-100 + i * 220 + 30 * math.sin(t * 2):.0f} {1320 + (i % 2) * 120} q55 -30 110 0 '
                    f'q55 30 110 0" stroke="#fff" stroke-width="8" fill="none" opacity="0.7"/>' for i in range(7))
    return (f'<rect width="1080" height="1920" fill="#ffb4a2"/><circle cx="540" cy="760" r="170" fill="#ff7b00"/>'
            f'<rect y="1050" width="1080" height="870" fill="#0077b6"/>{waves}'
            f'<rect x="0" y="1500" width="620" height="40" fill="#8d5524"/>'
            + "".join(f'<rect x="{40 + i * 140}" y="1500" width="24" height="200" fill="#6f4518"/>' for i in range(5)))


def cabin_boat(x, y, s, t):
    """Generic small cabin cruiser, white with a dark stripe (not a real or TV model)."""
    if s <= 0:
        return ""
    r = 2.5 * math.sin(t * 2)
    return (f'<g transform="translate({x},{y}) rotate({r:.1f}) scale({s:.2f})">'
            f'<path d="M-360 -100 L380 -100 L300 60 L-320 60 Z" fill="#fff" stroke="#111" stroke-width="10"/>'
            f'<rect x="-340" y="-60" width="660" height="26" fill="#1b263b"/>'
            f'<rect x="-180" y="-240" width="300" height="140" rx="18" fill="#f8f9fa" stroke="#111" stroke-width="8"/>'
            f'<rect x="-150" y="-210" width="100" height="60" rx="8" fill="#a8dadc"/>'
            f'<rect x="-20" y="-210" width="110" height="60" rx="8" fill="#a8dadc"/>'
            f'<line x1="60" y1="-240" x2="60" y2="-360" stroke="#111" stroke-width="10"/></g>')


def tv(x, y, s, t, k):
    """Generic TV set with '4' season number (no show logo)."""
    if s <= 0:
        return ""
    return (f'<g transform="translate({x},{y}) scale({s:.2f})">'
            f'<rect x="-300" y="-200" width="600" height="400" rx="30" fill="#222" stroke="#111" stroke-width="10"/>'
            f'<rect x="-260" y="-165" width="520" height="330" rx="16" fill="#3a0ca3"/>'
            f'<text x="0" y="-40" {FONT} font-size="56" text-anchor="middle" fill="#fff">TEMPORADA</text>'
            f'<text x="0" y="110" {FONT} font-size="{int(150 * (0.8 + 0.2 * k))}" text-anchor="middle" fill="{GOLD}">4</text>'
            f'<line x1="-120" y1="200" x2="-180" y2="280" stroke="#111" stroke-width="14"/>'
            f'<line x1="120" y1="200" x2="180" y2="280" stroke="#111" stroke-width="14"/></g>')


def s0(t, a, W, D):  # hook: neon city, apartment pops
    k = ease((t - wt(W, "casa", D * 0.3)) / 0.5)
    return (building(540, 1350, 0.9 * k, t)
            + badge(540, 1500, ease((t - wt(W, "serie", D * 0.7)) / 0.4), "¿LA CASA DE DEXTER?", fs=58, rot=-4)
            + person(880, 1760, 0.45, flip=True, face="shock" if k > 0.5 else "smile",
                     mouth=a if a > 0.05 else None, **GIRL))


def s1(t, a, W, D):  # Washington Island street, building
    k = ease((t - wt(W, "bloque", D * 0.5)) / 0.5)
    return (street(t)
            + building(540, 1180, 0.95, t, lit=k)
            + badge(540, 1380, ease((t - wt(W, "jugadores", D * 0.2)) / 0.4), "WASHINGTON ISLAND", fill=PINK, ink="#fff",
                    fs=54, rot=-3)
            + car(-300 + 1680 * ((t * 0.2) % 1), 1560, 0.5, color=CYAN, wheel_rot=-t * 600)
            + person(860, 1760, 0.42, flip=True, face="joy", mouth=a if a > 0.05 else None,
                     hands=((-150, -120), (150, -120)), **GUY))


def s2(t, a, W, D):  # the name: Trinity
    k = ease((t - wt(W, "Trínity", D * 0.4)) / 0.5)
    v = ease((t - wt(W, "temporada", D * 0.75)) / 0.5)
    return (badge(540, 820, k, "TRINITY APTS", fill=CYAN, fs=72, rot=-2)
            + tv(540, 1260, 0.5 + 0.4 * v, t, v)
            + badge(540, 1560, v, "EL VILLANO DE LA T4", fill=RED, ink="#fff", fs=54, rot=3)
            + person(200, 1780, 0.4, face="shock", mouth=a if a > 0.05 else None,
                     hands=((-160, -140), (160, -140)), **GIRL))


def s3(t, a, W, D):  # boat at the dock
    k = ease((t - wt(W, "barco", D * 0.4)) / 0.6)
    return (sea(t)
            + cabin_boat(740, 1420, 0.8 * k, t)
            + badge(540, 640, ease((t - wt(W, "muelle", D * 0.2)) / 0.4), "EN EL MUELLE", fill="#fff", fs=56, rot=-3)
            + badge(540, 1820, ease((t - wt(W, "único", D * 0.8)) / 0.4), "¡Y HAY MÁS GUIÑOS!", fill=GOLD, fs=56,
                    rot=2)
            + person(240, 1460, 0.4, face="joy", mouth=a if a > 0.05 else None,
                     hands=((-150, -120), (170, 60)), **GUY))


def s4(t, a, W, D):  # Rockstar silent, press counts it
    r = ease((t - wt(W, "Rocstar", D * 0.1)) / 0.4)
    p = ease((t - wt(W, "prensa", D * 0.6)) / 0.4)
    return (building(540, 1150, 0.6, t, lit=1.0)
            + badge(540, 1340, r, "ROCKSTAR NO LO CONFIRMA", fill="#fff", fs=44, rot=-2)
            + badge(540, 1520, p, "LO HALLARON LOS FANS", fill=PINK, ink="#fff", fs=50, rot=3)
            + person(540, 1820, 0.35, face="smile", mouth=a if a > 0.05 else None, **GIRL))


def s5(t, a, W, D):  # beach CTA
    return (car(-300 + 1680 * ((t * 0.25) % 1), 1830, 0.55, color=PINK, wheel_rot=-t * 600)
            + building(540, 1050, 0.45, t)
            + badge(540, 1150, 1.0, "¿VIVIRÍAS AQUÍ?", fs=60, rot=4 * math.sin(t * 2))
            + person(220, 1600, 0.6, hands=((-170, -60), (170, -60)), **GUY)
            + person(860, 1600, 0.6, flip=True, face="joy", mouth=a if a > 0.05 else None,
                     hands=((-150, 240), (170 + 20 * math.sin(t * 12), -120)), **GIRL))


SCENES = [
    dict(bg=bg_neon_city(64), fn=s0, big="🏢", h="La casa de Dexter", sub="Easter egg del juego"),
    dict(bg='<rect width="1080" height="1920" fill="#90e0ef"/>', fn=s1, h="Vice Beach",
         sub="Lo hallaron los jugadores"),
    dict(bg='<rect width="1080" height="1920" fill="#240046"/>', fn=s2, h="Trinity Apartments",
         sub="Guiño a la temporada 4"),
    dict(bg='<rect width="1080" height="1920" fill="#ffb4a2"/>', fn=s3, h="El barco", sub="En el muelle"),
    dict(bg='<rect width="1080" height="1920" fill="#10002b"/>', fn=s4, h="¿Oficial?",
         sub="Rockstar no lo confirma"),
    dict(bg=bg_beach_sunset(), fn=s5, h="¿Vivirías aquí?", sub="Sígueme: más de Leonida"),
]

META = dict(
    title="En GTA 6 puedes visitar la casa de Dexter #shorts",
    thumb="¡LA CASA DE DEXTER!",
    description="Los jugadores de Grand Theft Auto VI han encontrado en Vice City un guiño a la serie Dexter: en "
                "Washington Island (Vice Beach) hay un bloque de pisos calcado al del forense de Miami, llamado "
                "Trinity Apartments como el villano de la cuarta temporada, y cerca, en un muelle, un barco que "
                "recuerda al de Dexter. Rockstar Games no lo ha confirmado. Lo cuentan medios como GamesRadar y "
                "Kotaku. Sin spoilers de la historia. Arte propio, sin capturas ni personajes del juego o de la serie. "
                "#gta6 #gtavi #eastereggs #dexter #vicecity",
    tags=["GTA 6", "GTA VI", "GTA 6 easter egg", "GTA 6 Dexter", "Dexter easter egg", "Trinity Apartments",
          "GTA 6 secretos", "easter eggs GTA 6", "Vice City", "Leonida"],
    made_for_kids=False,
)

facts = [
    ("GTA 6 salió el 19-11-2026 en PS5 y Xbox Series X|S (sin PC anunciado)",
     "ideas.md #2 (Take-Two, resultados 09-11-2026); 0016-0022", "consultado 2026-12-17"),
    ("En el juego publicado hay un bloque de pisos en Washington Island (Vice Beach, Vice City) que recuerda al piso de "
     "Dexter Morgan de la serie 'Dexter'",
     "GamesRadar (gamesradar.com/games/grand-theft-auto/gta-6-is-a-movie-and-tv-goldmine-as-players-discover-everything-"
     "from-fast-and-furious-cars-to-dexters-apartment/); Kotaku ES (es.kotaku.com/gta-6-mejores-easter-eggs-secretos-"
     "ubicaciones-2000058775); también TheWrap, GameRant, Bloody Disgusting",
     "consultado 2026-12-17 por resúmenes de búsqueda (webs no abiertas desde la sesión)"),
    ("El edificio se llama 'Trinity Apartments', guiño al villano Trinity (4.ª temporada de Dexter)",
     "Bloody Disgusting, GameRant, TheWrap, guías (gta6.house, Keengamer)", "consultado 2026-12-17; dudoso: solo 1 seria"),
    ("Cerca, en un muelle, un barco que recuerda al 'Slice of Life' de Dexter", "Beebom, bo3.gg, Keengamer, Kotaku ES",
     "consultado 2026-12-17; en voz sin nombre del barco"),
    ("Lo encontraron los jugadores; Rockstar no lo ha confirmado", "ningún comunicado de Rockstar en las búsquedas",
     "consultado 2026-12-17"),
    ("NO usados: planta/puerta del piso, si se entra, desbloqueo, nombre del barco en el juego (Lure Predator?), kit del "
     "tejado (cuchillo, jeringa...), 'cuarto de matar' en Key Lento",
     "guías (difieren entre sí); temas oscuros", "descartado"),
]
