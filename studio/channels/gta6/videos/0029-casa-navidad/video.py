"""EASTER EGG #29 — La casa de Navidad de Key Lento, decorada todo el año (juego publicado). Especial Navidad.

GTA 6 salió el 19-11-2026 (PS5 y Xbox Series X|S). En la calle más al oeste de Key Lento (Leonida Keys) hay una casa
decorada de Navidad todo el año, en pleno calor de Florida/Leonida. Es una de las "Curiosidades" que se registran
escaneándolas con la app WAiNK del móvil del juego. Los jugadores esperan a ver si pasa algo el 25 de diciembre;
Rockstar no ha anunciado nada para GTA 6 (el evento navideño confirmado es de GTA Online, 17-12 a 6-1).
Prensa seria: GameSpot ("All WAiNK Curiosities In GTA 6": Christmas House, primera curiosidad de Mariana County, calle
más al oeste de Key Lento), Game Rant ("GTA 6 Players Need to Head to This Location on December 25": Key Lento,
decorada todo el año, especulación sobre el 25), Insider Gaming ("christmas-house-gta-6"), por resúmenes de búsqueda.
También Gfinity, Xboxygen, Critical Hits, cut.pro.
Fuera de la voz: trineo y renos en el tejado, caniche vestido de Papá Noel, lancha "Rudolph Tao", música navideña,
color de la casa (rojo/blanco o rosa/blanco), calle exacta (Sunset Drive), teoría de "dueños filipinos" (GameSpot,
especulación), nieve en archivos del juego (dataminado). Solo guías o difieren.

Ganchos (CRECIMIENTO.md §1):
  1. "Ge te a seis tiene una casa navideña todo el año."   <- ELEGIDO (contradicción Navidad/calor, promesa entera)
  2. "En Leonida es Navidad los 365 días."                   (número, pero sin decir qué se ve)
  3. "¿Pasará algo el 25 en esta casa de Ge te a seis?"     (pregunta; promete algo no confirmado: descartado)
Bucle: la última frase acaba en "porque" y enlaza con "Ge te a seis tiene una casa navideña todo el año."

Own art only: a GENERIC cartoon stilt house with lights, a tree, gifts and a generic Santa figure, all drawn by us.
No screenshot, no game character, no logo, no WAiNK logo (generic phone), no real person.
"""
import math
from art import person, bg_neon_city, bg_beach_sunset
from core import ease, wt

TAG = "EASTER EGG #29"

LINES = [
    # Fonética: "Ge te a seis" = GTA 6; "Ki Lento" = Key Lento; "Rocstar" = Rockstar.
    "Ge te a seis tiene una casa navideña todo el año.",
    "Los jugadores la encontraron en Ki Lento, en la calle más al oeste de la isla.",
    "Adornos de Navidad a treinta grados: en noviembre, en julio y siempre.",
    "Y cuenta como secreto: si la escaneas con el móvil del juego, se suma a tu colección de curiosidades.",
    "Rocstar no ha dicho nada, pero los jugadores esperan a ver si pasa algo el día veinticinco.",
    "¿Irás a verla en Nochebuena? Comenta y sígueme, porque",
]

GUY = dict(skin="tan", hair="short", haircol="#111", shirt="#e63946", pants="#1d3557")
GIRL = dict(skin="light", hair="curly", haircol="#9c6644", shirt="#2a9d8f", pants="#3a0ca3", glasses=True)
PINK, CYAN, GOLD, LIME, RED = "#ff4fd8", "#4df3ff", "#ffd60a", "#80ffdb", "#e63946"
XGREEN = "#2d6a4f"
FONT = 'font-family="DejaVu Sans" font-weight="bold"'


def badge(x, y, s, txt, fill=GOLD, ink="#111", rot=0.0, fs=72):
    if s <= 0:
        return ""
    w = max(380, fs * 0.72 * len(txt) + 90)
    return (f'<g transform="translate({x},{y}) rotate({rot:.1f}) scale({s:.2f})">'
            f'<rect x="{-w / 2}" y="-70" width="{w}" height="140" rx="70" fill="{fill}" stroke="#111" stroke-width="8"/>'
            f'<text y="{fs // 3}" {FONT} font-size="{fs}" text-anchor="middle" fill="{ink}">{txt}</text></g>')


def santa_hat(x, y, s):
    return (f'<g transform="translate({x},{y}) scale({s:.2f})"><path d="M-70 0 Q0 -150 90 -60 L60 0 Z" fill="{RED}" '
            f'stroke="#111" stroke-width="6"/><rect x="-80" y="-14" width="160" height="34" rx="17" fill="#fff" '
            f'stroke="#111" stroke-width="6"/><circle cx="92" cy="-60" r="22" fill="#fff" stroke="#111" '
            f'stroke-width="6"/></g>')


def lights(x1, x2, y, t, n=12, sag=40):
    """String of blinking bulbs between x1 and x2."""
    cols = (RED, GOLD, "#52b788", CYAN, PINK)
    out = f'<path d="M{x1} {y} Q{(x1 + x2) / 2} {y + sag * 2} {x2} {y}" stroke="#111" stroke-width="5" fill="none"/>'
    for i in range(n):
        u = (i + 0.5) / n
        px = x1 + (x2 - x1) * u
        py = y + sag * 4 * u * (1 - u)
        on = 0.35 + 0.65 * (0.5 + 0.5 * math.sin(t * 6 + i * 1.7))
        out += (f'<circle cx="{px:.0f}" cy="{py + 16:.0f}" r="15" fill="{cols[i % 5]}" opacity="{on:.2f}" '
                f'stroke="#111" stroke-width="3"/>')
    return out


def tree(x, y, s, t=0.0):
    if s <= 0:
        return ""
    balls = "".join(f'<circle cx="{bx}" cy="{by}" r="14" fill="{c}" stroke="#111" stroke-width="3"/>'
                    for bx, by, c in ((-40, -90, RED), (35, -150, GOLD), (-20, -210, CYAN), (55, -60, PINK),
                                      (-70, -40, GOLD)))
    tw = 1 + 0.15 * math.sin(t * 5)
    return (f'<g transform="translate({x},{y}) scale({s:.2f})"><rect x="-22" y="-20" width="44" height="50" '
            f'fill="#8d6e63"/><polygon points="-120,-10 0,-300 120,-10" fill="{XGREEN}" stroke="#111" '
            f'stroke-width="6"/>{balls}<polygon points="0,-345 14,-310 50,-310 20,-290 32,-255 0,-275 -32,-255 '
            f'-20,-290 -50,-310 -14,-310" fill="{GOLD}" stroke="#111" stroke-width="4" '
            f'transform="scale({tw:.2f})" transform-origin="0 -300"/></g>')


def gift(x, y, s, col=RED, rib=GOLD):
    return (f'<g transform="translate({x},{y}) scale({s:.2f})"><rect x="-60" y="-100" width="120" height="100" '
            f'fill="{col}" stroke="#111" stroke-width="6"/><rect x="-12" y="-100" width="24" height="100" '
            f'fill="{rib}"/><rect x="-60" y="-62" width="120" height="22" fill="{rib}"/>'
            f'<path d="M0 -100 q-50 -50 -50 -5 M0 -100 q50 -50 50 -5" stroke="{rib}" stroke-width="12" '
            f'fill="none"/></g>')


def santa_fig(x, y, s, t=0.0):
    """Generic garden Santa decoration (our drawing)."""
    w = 8 * math.sin(t * 4)
    return (f'<g transform="translate({x},{y}) scale({s:.2f})">'
            f'<ellipse cx="0" cy="-110" rx="80" ry="110" fill="{RED}" stroke="#111" stroke-width="6"/>'
            f'<rect x="-80" y="-120" width="160" height="26" fill="#111"/><rect x="-18" y="-124" width="36" '
            f'height="34" fill="{GOLD}"/><circle cx="0" cy="-250" r="55" fill="#f4c7a1" stroke="#111" '
            f'stroke-width="6"/><path d="M-55 -240 Q0 -150 55 -240 Z" fill="#fff" stroke="#111" stroke-width="5"/>'
            f'<circle cx="-18" cy="-262" r="7" fill="#111"/><circle cx="18" cy="-262" r="7" fill="#111"/>'
            f'<g transform="rotate({w:.1f} 0 -300)"><path d="M-60 -290 Q0 -420 70 -330 L50 -290 Z" fill="{RED}" '
            f'stroke="#111" stroke-width="6"/><circle cx="72" cy="-330" r="18" fill="#fff"/></g>'
            f'<rect x="-62" y="-302" width="124" height="26" rx="13" fill="#fff" stroke="#111" stroke-width="5"/>'
            f'</g>')


def xhouse(x, y, s, t=0.0, glow=1.0):
    """Generic Florida stilt house dressed for Christmas (our drawing). (x, y) = ground centre."""
    if s <= 0:
        return ""
    st = "".join(f'<rect x="{px}" y="-180" width="30" height="180" fill="#adb5bd" stroke="#111" stroke-width="5"/>'
                 for px in (-300, -100, 70, 270))
    wins = "".join(f'<rect x="{wx}" y="-420" width="120" height="110" fill="{GOLD}" opacity="{0.5 + 0.5 * glow:.2f}" '
                   f'stroke="#111" stroke-width="6"/>' for wx in (-250, 130))
    return (f'<g transform="translate({x},{y}) scale({s:.2f})">'
            f'<ellipse cx="0" cy="-330" rx="520" ry="300" fill="{GOLD}" opacity="{0.18 * glow:.2f}"/>'
            f'{st}<rect x="-360" y="-200" width="720" height="30" fill="#8d6e63" stroke="#111" stroke-width="6"/>'
            f'<rect x="-330" y="-480" width="660" height="290" fill="#fff" stroke="#111" stroke-width="8"/>'
            + "".join(f'<rect x="{-330 + i * 66}" y="-480" width="33" height="290" fill="{RED}" opacity=".85"/>'
                      for i in range(10))
            + f'{wins}<rect x="-40" y="-400" width="80" height="210" fill="{XGREEN}" stroke="#111" stroke-width="6"/>'
            f'<polygon points="-400,-470 0,-640 400,-470" fill="{XGREEN}" stroke="#111" stroke-width="8"/>'
            + lights(-390, 390, -470, t, n=14, sag=30) + lights(-330, 330, -200, t + 1, n=10, sag=20)
            + f'<polygon points="0,-700 16,-662 56,-662 24,-640 36,-602 0,-624 -36,-602 -24,-640 -56,-662 -16,-662" '
            f'fill="{GOLD}" stroke="#111" stroke-width="5"/></g>')


def palm(x, y, s):
    return (f'<g transform="translate({x},{y}) scale({s:.2f})"><path d="M0 0 Q20 -200 -10 -400" stroke="#8d6e63" '
            f'stroke-width="30" fill="none"/><path d="M-10 -400 q-140 -30 -190 60 M-10 -400 q140 -30 190 60 '
            f'M-10 -400 q-60 -110 -170 -90 M-10 -400 q60 -110 170 -90" stroke="#2d6a4f" stroke-width="34" '
            f'fill="none" stroke-linecap="round"/></g>')


def phone(x, y, s, t=0.0, scan=0.0):
    """Generic smartphone scanning (no app logo)."""
    if s <= 0:
        return ""
    ly = -260 + 440 * ((t * 0.8) % 1)
    return (f'<g transform="translate({x},{y}) scale({s:.2f})">'
            f'<rect x="-170" y="-320" width="340" height="640" rx="40" fill="#212529" stroke="#111" stroke-width="8"/>'
            f'<rect x="-145" y="-280" width="290" height="540" rx="16" fill="#10002b"/>'
            f'<path d="M-110 -240 h50 M-110 -240 v50 M110 -240 h-50 M110 -240 v50 M-110 220 h50 M-110 220 v-50 '
            f'M110 220 h-50 M110 220 v-50" stroke="{CYAN}" stroke-width="10" fill="none"/>'
            f'<g transform="translate(0,40) scale(0.28)">{xhouse(0, 0, 1.0, t)}</g>'
            + (f'<rect x="-120" y="{ly:.0f}" width="240" height="8" fill="{LIME}" opacity=".9"/>' if scan < 1 else
               f'<circle cx="0" cy="-30" r="90" fill="{LIME}" stroke="#111" stroke-width="6" opacity=".95"/>'
               f'<path d="M-45 -30 l30 35 l60 -70" stroke="#111" stroke-width="18" fill="none"/>')
            + '</g>')


def cal(x, y, s, label, fill="#fff"):
    if s <= 0:
        return ""
    return (f'<g transform="translate({x},{y}) scale({s:.2f})"><rect x="-150" y="-150" width="300" height="300" '
            f'rx="24" fill="{fill}" stroke="#111" stroke-width="8"/><rect x="-150" y="-150" width="300" height="80" '
            f'rx="24" fill="{RED}" stroke="#111" stroke-width="8"/>'
            f'<text y="60" {FONT} font-size="{120 if len(label) <= 2 else 64}" text-anchor="middle" '
            f'fill="#111">{label}</text></g>')


def s0(t, a, W, D):  # hook: the Christmas house glowing at night
    k = ease((t - wt(W, "navideña", D * 0.3)) / 0.5)
    return (palm(80, 1500, 0.9) + palm(1000, 1500, 0.8)
            + xhouse(540, 1500, 0.9 + 0.1 * k, t, glow=k)
            + santa_fig(820, 1560, 0.5 * k, t) + tree(240, 1560, 0.6 * k, t)
            + badge(540, 1700, ease((t - wt(W, "casa", D * 0.4)) / 0.4), "¡NAVIDAD TODO EL AÑO!", fs=54, rot=-4)
            + person(900, 1900, 0.32, flip=True, face="shock" if k > 0.5 else "smile",
                     mouth=a if a > 0.05 else None, hands=((-160, -140), (160, -140)), **GIRL))


def s1(t, a, W, D):  # island map, westernmost street
    k = ease((t - wt(W, "oeste", D * 0.6)) / 0.6)
    isle = ('<path d="M140 1050 Q300 860 620 900 Q900 930 960 1100 Q980 1300 760 1380 Q480 1460 260 1360 '
            'Q100 1260 140 1050 Z" fill="#e9c46a" stroke="#111" stroke-width="10"/>'
            + "".join(f'<line x1="{200 + i * 140}" y1="960" x2="{220 + i * 140}" y2="1380" stroke="#fff" '
                      f'stroke-width="12" opacity=".8"/>' for i in range(6)))
    px = 210
    pin = (f'<g transform="translate({px},{1120 - 30 * abs(math.sin(t * 5))}) scale({k:.2f})">'
           f'<path d="M0 0 C-60 -70 -60 -150 0 -150 C60 -150 60 -70 0 0 Z" fill="{RED}" stroke="#111" '
           f'stroke-width="8"/><circle cx="0" cy="-100" r="22" fill="#fff"/></g>') if k > 0 else ""
    arrow = (f'<path d="M760 760 L{760 - 420 * k:.0f} 760" stroke="#111" stroke-width="22"/>'
             f'<polygon points="{740 - 420 * k:.0f},720 {680 - 420 * k:.0f},760 {740 - 420 * k:.0f},800" '
             f'fill="#111"/>') if k > 0 else ""
    return (isle + pin + arrow
            + badge(540, 700, ease((t - wt(W, "jugadores", D * 0.1)) / 0.4), "LO HALLARON LOS JUGADORES",
                    fill="#fff", fs=46, rot=2)
            + badge(540, 1620, ease((t - wt(W, "Lento", D * 0.3)) / 0.4), "KEY LENTO", fill=PINK, ink="#fff",
                    fs=64, rot=-3)
            + badge(540, 1790, k, "LA CALLE MÁS AL OESTE", fs=50, rot=2))


def s2(t, a, W, D):  # Christmas in the heat: sun + months flipping
    months = ["NOV", "JUL", "ABR", "AGO", "DIC"]
    i = int(max(0.0, t - wt(W, "noviembre", D * 0.5)) * 2.2) % len(months)
    hot = ease((t - wt(W, "treinta", D * 0.3)) / 0.4)
    sun = (f'<circle cx="840" cy="640" r="{120 + 10 * math.sin(t * 4):.0f}" fill="{GOLD}" stroke="#111" '
           f'stroke-width="8"/>' + "".join(
               f'<line x1="{840 + 150 * math.cos(r):.0f}" y1="{640 + 150 * math.sin(r):.0f}" '
               f'x2="{840 + 210 * math.cos(r):.0f}" y2="{640 + 210 * math.sin(r):.0f}" stroke="{GOLD}" '
               f'stroke-width="16" stroke-linecap="round"/>' for r in [j * math.pi / 6 + t for j in range(12)]))
    return (sun + tree(260, 1520, 1.2, t) + gift(560, 1540, 0.9) + gift(700, 1540, 0.7, col=CYAN, rib=PINK)
            + santa_fig(880, 1560, 0.6, t)
            + cal(260, 720, ease((t - wt(W, "noviembre", D * 0.5)) / 0.3), months[i])
            + badge(540, 1760, hot, "¡A 30 GRADOS!", fill=RED, ink="#fff", fs=64, rot=-3)
            + person(540, 1850, 0.26, face="joy", mouth=a if a > 0.05 else None, **GUY))


def s3(t, a, W, D):  # scan with the in-game phone -> collection
    sc = ease((t - wt(W, "escaneas", D * 0.3)) / 0.5)
    done = 1.0 if t > wt(W, "colección", D * 0.75) else 0.0
    return (phone(540, 1150, 1.0 * max(0.3, sc), t, scan=done)
            + badge(540, 700, ease((t - wt(W, "secreto", D * 0.1)) / 0.4), "¡ES UN SECRETO!", fill=LIME, fs=62,
                    rot=-3)
            + badge(540, 1650, done, "CURIOSIDAD +1", fill=GOLD, fs=64, rot=3)
            + person(170, 1820, 0.3, face="smile", hands=((-160, -140), (160, -140)), **GIRL))


def s4(t, a, W, D):  # Rockstar silent, players wait for the 25th
    r = ease((t - wt(W, "Rocstar", D * 0.1)) / 0.4)
    p = ease((t - wt(W, "veinticinco", D * 0.7)) / 0.4)
    snow = "".join(f'<circle cx="{(x * 137 + 20 * math.sin(t + x)) % 1080:.0f}" cy="{(x * 251 + t * 120) % 1920:.0f}" '
                   f'r="{4 + x % 5}" fill="#fff" opacity=".8"/>' for x in range(50))
    return (snow + xhouse(540, 1500, 0.7, t, glow=0.8)
            + cal(540, 620, p, "25", fill="#fff")
            + badge(540, 1640, r, "ROCKSTAR NO DICE NADA", fill="#fff", fs=46, rot=-2)
            + badge(540, 1800, p, "¿PASARÁ ALGO EL 25?", fill=PINK, ink="#fff", fs=54, rot=3))


def s5(t, a, W, D):  # CTA, loops back to the hook image (the house)
    return (xhouse(540, 1250, 0.55, t, glow=1.0)
            + badge(540, 740, 1.0, "¿IRÁS EN NOCHEBUENA?", fs=54, rot=4 * math.sin(t * 2))
            + person(260, 1560, 0.55, hands=((-170, -60), (170, -60)), **GUY) + santa_hat(260, 1470, 0.75)
            + person(780, 1560, 0.55, flip=True, face="joy", mouth=a if a > 0.05 else None,
                     hands=((-150, 240), (170 + 20 * math.sin(t * 12), -120)), **GIRL)
            + santa_hat(780, 1470, 0.75))


NIGHT = '<rect width="1080" height="1920" fill="#10002b"/>'
SCENES = [
    dict(bg=bg_neon_city(29), fn=s0, big="#29", h="Navidad todo el año", sub="Easter egg del juego"),
    dict(bg='<rect width="1080" height="1920" fill="#48cae4"/>', fn=s1, h="Key Lento", sub="La calle más al oeste"),
    dict(bg='<rect width="1080" height="1920" fill="#ffafcc"/>', fn=s2, h="A 30 grados", sub="Y sigue decorada"),
    dict(bg='<rect width="1080" height="1920" fill="#3a0ca3"/>', fn=s3, h="Escanéala", sub="Cuenta como curiosidad"),
    dict(bg=NIGHT, fn=s4, h="¿Y el 25?", sub="Rockstar no dice nada"),
    dict(bg=bg_beach_sunset(), fn=s5, h="¿Irás en Nochebuena?", sub="Comenta y sígueme"),
]

META = dict(
    title="GTA 6 tiene una casa en NAVIDAD los 365 días",
    thumb="#29 ¿Y EL DÍA 25?",
    description="GTA 6 esconde en Key Lento una casa decorada de Navidad todo el año, con adornos navideños "
                "a 30 grados. Si la escaneas con el móvil del juego cuenta como curiosidad para tu colección. La "
                "encontraron los jugadores de Grand Theft Auto VI; Rockstar Games no ha anunciado nada para el día 25. "
                "Lo cuentan GameSpot y Game Rant. Easter egg #29 de la serie. Sin spoilers de la historia. Arte propio, "
                "sin capturas ni personajes del juego.\n"
                "#shorts #gta6 #navidad #eastereggs #gtavi",
    tags=["GTA 6", "GTA VI", "GTA 6 easter egg", "GTA 6 Navidad", "casa de Navidad GTA 6", "GTA 6 Christmas house",
          "Key Lento", "GTA 6 secretos", "easter eggs GTA 6", "Leonida"],
    made_for_kids=False,
    pinned="¿Irás a ver la casa de Navidad de GTA 6 en Nochebuena? Te leo. Esta noche, el #30. Y si te gustan "
           "los secretos de fiestas, mira el #17: el huevo de Pascua de la torre.",
    related="Easter egg #17: el huevo de la torre (0017-huevo-torre), otro guiño de fiestas escondido en Leonida",
)

facts = [
    ("GTA 6 salió el 19-11-2026 en PS5 y Xbox Series X|S (sin PC anunciado)",
     "ideas.md #2 (Take-Two, resultados 09-11-2026); 0016-0028", "consultado 2026-12-21"),
    ("En el juego publicado hay una casa decorada de Navidad todo el año en la calle más al oeste de Key Lento",
     "GameSpot (gamespot.com/articles/all-waink-curiosities-in-gta-6/); Game Rant "
     "(gamerant.com/gta-6-christmas-house-december-25-2026/); Insider Gaming (insider-gaming.com/christmas-house-gta-6/)",
     "consultado 2026-12-21 por resúmenes de búsqueda (las tres webs no accesibles desde el entorno)"),
    ("Es una Curiosidad que se registra escaneándola con la app WAiNK del móvil del juego",
     "GameSpot (guía de Curiosidades WAiNK); Gfinity, Insider Gaming según resúmenes", "consultado 2026-12-21"),
    ("Los jugadores esperan a ver si pasa algo el 25-12; Rockstar no ha anunciado evento navideño para GTA 6 "
     "(el confirmado es de GTA Online, 17-12 a 6-1)",
     "Game Rant (especulación sobre el 25); GameBrief, IBTimes SG", "consultado 2026-12-21"),
    ("'Treinta grados' = recurso narrativo (Leonida = Florida, clima cálido), no un dato del juego",
     "—", "estilo"),
    ("NO usados: trineo y renos, caniche de Papá Noel, lancha Rudolph Tao, música, color, calle exacta, nieve en "
     "archivos", "solo guías o dataminado", "descartado"),
]
