"""EASTER EGG #39 — GTA 6 esconde un robot mayordomo de 2006 (juego publicado).

GTA 6 salió el 19-11-2026 (PS5 y Xbox Series X|S). En un almacén de Vice City, al que se llega trepando por tejados y
abriendo una puerta, está Domestobot: el robot doméstico que se anunciaba en la radio de GTA Vice City (2002) y que
en GTA Vice City Stories (2006) era protagonista de una misión. Con un gesto concreto abre un compartimento con botín.
Lo encontraron los jugadores; Rockstar no lo ha anunciado.
Prensa seria (por resúmenes de búsqueda; gamesradar.com no accesible desde el entorno):
  - GamesRadar, "Where to find Domestobot in GTA 6 and get his hidden loot"
    (gamesradar.com/games/grand-theft-auto/gta-6-domestobot/).
  - Vandal, vídeo en X (@VandalOnline, 04-12-2026): "Un guiño de GTA 6 solo para VERDADEROS FANS... parkour por los
    edificios y abres esta puerta... encontrarás un robot retro".
  - También: Game Rant ("Domestobot Returns in GTA 6 & He's Got Secret Loot"), guías (GTA Scoop, Heist Atlas...).
  AVISO: lo de Vandal es una publicación en X, no un artículo; si no cuenta, queda GamesRadar + Game Rant.
Fuera de la voz (difiere o es de guías): ubicación exacta (Salton, NW 17th St / Balsero, junto a Jackson Firearms),
botín (reloj Crowex, 1.400 $ o 3.000 $), el gesto (es una peineta: no se dice ni se dibuja), que imite a su dueño
(solo Vandal), nombre de la misión de 2006.

Ganchos (CRECIMIENTO.md §1 y §11):
  1. "Ge te a seis esconde un robot mayordomo de 2006."   <- ELEGIDO (cifra + imposible, título en voz)
  2. "Hay un robot de 2006 escondido en Vice City."          (no empieza por GTA 6)
  3. "¿Qué hace un robot de limpieza en un almacén de Ge te a seis?"  (pregunta larga)
Bucle: la última frase acaba en "porque..." y enlaza con "Ge te a seis esconde un robot..."; la escena final es la
imagen del gancho (mismo robot, mismo "2006"); la barra del garaje desaparece en los últimos 0,35 s.
Cierre: al decir "comenta", barra de El Garaje de Leonida SUBS/50 + "¡Comenta y tu coche entra en el garaje!".

Arte propio: robot doméstico genérico dibujado por nosotros (no copia el diseño del juego), almacén y ciudad inventados.
Nada de capturas, logotipos ni personajes del juego.
"""
import math
from art import person, bg_neon_city
from core import ease, wt

TAG = "EASTER EGG #39"
SUBS, GOAL = 31, 50

LINES = [
    # Fonética: "Ge te a seis" = GTA 6; "Rocstar".
    "Ge te a seis esconde un robot mayordomo de 2006.",
    "Se llama Domestobot: salía en Vice City Stories, un juego de hace veinte años.",
    "Ahora está escondido en un almacén de Vice City, y hay que llegar trepando por los tejados.",
    "Hazle el gesto correcto y abre su compartimento secreto. Rocstar no lo anunció: lo encontraron los jugadores.",
    "¿Te lo llevarías a casa? Comenta y tu coche entra en el garaje, porque...",
]

PINK, CYAN, GOLD, LIME = "#ff4fd8", "#4df3ff", "#ffd60a", "#80ffdb"
FONT = 'font-family="DejaVu Sans" font-weight="bold"'
FAN = dict(skin="tan", hair="curly", haircol="#111", shirt="#4df3ff", pants="#3d405b")


def wa(W, keys, default):
    for k in keys:
        s = wt(W, k, None)
        if s is not None:
            return s
    return default


def m(a):
    return a if a > 0.05 else None


def badge(x, y, s, txt, fill=GOLD, ink="#111", rot=0.0, fs=60):
    if s <= 0:
        return ""
    w = max(380, fs * 0.72 * len(txt) + 90)
    return (f'<g transform="translate({x},{y}) rotate({rot:.1f}) scale({s:.2f})">'
            f'<rect x="{-w / 2}" y="-64" width="{w}" height="128" rx="64" fill="{fill}" stroke="#111" stroke-width="8"/>'
            f'<text y="{fs // 3}" {FONT} font-size="{fs}" text-anchor="middle" fill="{ink}">{txt}</text></g>')


def robot(x, y, s=1.0, t=0.0, open_=0.0, talk=None, wave=True):
    """Robot doméstico genérico (dibujo propio): cabeza de tele, antena, brazos de muelle, plumero, ruedas."""
    bob = 8 * math.sin(t * 4)
    arm = 25 * math.sin(t * 6) if wave else 0
    eye = 1.0 if (t * 1.3) % 3 > 0.12 else 0.15
    o = f'<g transform="translate({x},{y + bob:.0f}) scale({s:.2f})">'
    # ruedas y cuerpo
    o += ('<rect x="-150" y="120" width="300" height="50" rx="25" fill="#333" stroke="#111" stroke-width="8"/>'
          '<circle cx="-100" cy="170" r="38" fill="#222" stroke="#111" stroke-width="8"/>'
          '<circle cx="100" cy="170" r="38" fill="#222" stroke="#111" stroke-width="8"/>'
          f'<rect x="-170" y="-150" width="340" height="280" rx="40" fill="#cfd8dc" stroke="#111" stroke-width="10"/>')
    # compartimento secreto del pecho
    o += '<rect x="-100" y="-90" width="200" height="160" rx="16" fill="#90a4ae" stroke="#111" stroke-width="7"/>'
    if open_ > 0:
        o += (f'<rect x="-92" y="-82" width="184" height="144" rx="12" fill="#1a1d2b"/>'
              f'<circle cx="0" cy="-10" r="{38 * open_:.0f}" fill="{GOLD}" stroke="#111" stroke-width="6"/>'
              f'<text y="8" {FONT} font-size="{50 * open_:.0f}" text-anchor="middle" fill="#111">$</text>'
              f'<rect x="-100" y="-90" width="{200 * (1 - open_):.0f}" height="160" rx="16" fill="#90a4ae" '
              f'stroke="#111" stroke-width="7"/>')
        for i in range(6):
            a = i * 1.05 + t * 2
            o += (f'<path d="M{150 * math.cos(a):.0f} {-10 + 110 * math.sin(a):.0f} l14 -26 l14 26 l-14 26z" '
                  f'fill="{GOLD}" opacity="{open_:.2f}"/>')
    # brazos de muelle
    o += (f'<path d="M-170 -60 q-60 {-20 + arm:.0f} -100 {-90 + arm:.0f}" fill="none" stroke="#111" stroke-width="22"/>'
          f'<path d="M-170 -60 q-60 {-20 + arm:.0f} -100 {-90 + arm:.0f}" fill="none" stroke="#b0bec5" stroke-width="12" '
          f'stroke-dasharray="14 8"/>'
          f'<g transform="translate(-270,{-150 + arm:.0f}) rotate({-20 + arm:.0f})">'
          f'<rect x="-8" y="-60" width="16" height="70" fill="#8d5524" stroke="#111" stroke-width="4"/>'
          f'<path d="M0 -60 l-40 -60 l20 0 l20 -20 l20 20 l20 0z" fill="{PINK}" stroke="#111" stroke-width="5"/></g>'
          '<path d="M170 -60 q60 30 90 100" fill="none" stroke="#111" stroke-width="22"/>'
          '<path d="M170 -60 q60 30 90 100" fill="none" stroke="#b0bec5" stroke-width="12" stroke-dasharray="14 8"/>'
          '<circle cx="262" cy="45" r="26" fill="#cfd8dc" stroke="#111" stroke-width="7"/>')
    # cabeza de tele + antena
    o += ('<rect x="-12" y="-200" width="24" height="60" fill="#78909c" stroke="#111" stroke-width="5"/>'
          '<rect x="-140" y="-400" width="280" height="210" rx="30" fill="#cfd8dc" stroke="#111" stroke-width="10"/>'
          f'<rect x="-110" y="-372" width="220" height="154" rx="20" fill="{CYAN}" stroke="#111" stroke-width="6"/>'
          '<path d="M0 -400 v-60" stroke="#111" stroke-width="8"/>'
          f'<circle cx="0" cy="-470" r="18" fill="{PINK if (t * 2) % 1 > 0.5 else GOLD}" stroke="#111" stroke-width="5"/>')
    ey = 34 * eye
    o += (f'<ellipse cx="-50" cy="-310" rx="24" ry="{ey:.0f}" fill="#111"/>'
          f'<ellipse cx="50" cy="-310" rx="24" ry="{ey:.0f}" fill="#111"/>')
    mh = 10 + 30 * (talk or 0)
    o += f'<rect x="-50" y="{-262 - mh / 2:.0f}" width="100" height="{mh:.0f}" rx="{mh / 2:.0f}" fill="#111"/>'
    return o + '</g>'


def warehouse(t):
    """Almacén genérico de noche (dibujo propio)."""
    o = ('<rect width="1080" height="1920" fill="#14213d"/>'
         '<rect y="1500" width="1080" height="420" fill="#2b2d42"/>')
    for i in range(6):
        o += f'<rect x="{40 + i * 180}" y="300" width="20" height="1200" fill="#1b263b"/>'
    for i in range(4):
        o += (f'<rect x="{60 + i * 250}" y="1250" width="200" height="250" fill="#8d5524" stroke="#111" stroke-width="7"/>'
              f'<path d="M{60 + i * 250} 1250 l200 250 M{260 + i * 250} 1250 l-200 250" stroke="#5e3a17" stroke-width="8"/>')
    k = 0.6 + 0.4 * math.sin(t * 3)
    o += f'<path d="M540 160 L300 1500 H780Z" fill="{GOLD}" opacity="{0.12 * k:.2f}"/>'
    o += '<rect x="500" y="140" width="80" height="30" rx="10" fill="#555"/>'
    return o


def garage_bar(t, t0, y=1350):
    """Cierre del canal: barra de El Garaje de Leonida + '¡Comenta y tu coche entra en el garaje!'."""
    k = ease((t - t0) / 0.35)
    fw = 884 * (SUBS / GOAL) * ease((t - t0) / 0.8)
    return (f'<g transform="translate(540,{y}) scale({0.4 + 0.6 * k:.2f}) translate(-540,{-y})">'
            f'<rect x="60" y="{y - 150}" width="960" height="410" rx="34" fill="#0d0f16" stroke="{PINK}" stroke-width="10"/>'
            f'<text x="540" y="{y - 80}" {FONT} font-size="44" text-anchor="middle" fill="#ffffff">EL GARAJE DE LEONIDA</text>'
            f'<rect x="90" y="{y - 40}" width="900" height="90" rx="45" fill="#1a1d2b" stroke="#ffffff" stroke-width="6"/>'
            f'<rect x="98" y="{y - 32}" width="{fw:.0f}" height="74" rx="37" fill="{PINK}"/>'
            f'<text x="540" y="{y + 24}" {FONT} font-size="50" text-anchor="middle" fill="#ffffff" stroke="#111" '
            f'stroke-width="3" paint-order="stroke">{SUBS} / {GOAL} · PORTÓN</text>'
            f'<text x="540" y="{y + 140}" {FONT} font-size="58" text-anchor="middle" fill="{GOLD}">¡COMENTA Y TU COCHE</text>'
            f'<text x="540" y="{y + 216}" {FONT} font-size="58" text-anchor="middle" fill="{GOLD}">ENTRA EN EL GARAJE!</text></g>')


def hook_image(t, a, talk=True):
    o = robot(540, 1230, 0.95, t, talk=m(a) if talk else None)
    o += person(170, 1780, 0.4, face="shock", hands=((-160, -80), (160, -80)), **FAN)
    return o


def s0(t, a, W, D):  # gancho: "ROBOT DE 2006" en grande y el robot desde el fotograma 0
    return hook_image(t, a)


def s1(t, a, W, D):  # Domestobot, de un juego de hace 20 años
    tn = wa(W, ["Domestobot"], D * 0.25)
    tv = wa(W, ["veinte"], D * 0.75)
    o = robot(540, 1250, 0.8, t, talk=m(a))
    o += badge(540, 760, ease((t - tn) / 0.35), "DOMESTOBOT", fill=CYAN, fs=70, rot=-3)
    o += badge(540, 1720, ease((t - tv) / 0.35), "HACE 20 AÑOS", fill=GOLD, fs=64, rot=3 + 2 * math.sin(t * 6))
    return o


def s2(t, a, W, D):  # almacén y tejados
    tt = wa(W, ["tejados"], D * 0.7)
    o = warehouse(t)
    o += robot(540, 1250, 0.55, t, wave=False)
    o += badge(540, 1620, ease((t - D * 0.1) / 0.35), "ALMACÉN DE VICE CITY", fill="#fff", fs=50, rot=-2)
    if t >= tt:
        k = ease((t - tt) / 0.5)
        o += person(160 + 120 * k, 1780 - 260 * k, 0.32, face="joy", **FAN)
        o += badge(540, 800, ease((t - tt) / 0.3), "TREPANDO POR LOS TEJADOS", fill=GOLD, fs=44, rot=3)
    return o


def s3(t, a, W, D):  # compartimento secreto + no oficial
    tc = wa(W, ["compartimento"], D * 0.3)
    tj = wa(W, ["jugadores"], D * 0.8)
    op = ease((t - tc) / 0.5) if t >= tc else 0.0
    o = robot(540, 1230, 0.85, t, open_=op, wave=False)
    o += badge(540, 700, ease((t - tc) / 0.35), "¡COMPARTIMENTO SECRETO!", fill=GOLD, fs=46, rot=-3)
    o += badge(540, 1720, ease((t - tj) / 0.35), "LO ENCONTRARON LOS JUGADORES", fill="#fff", fs=42, rot=2)
    o += person(170, 1800, 0.34, face="shock", mouth=m(a), **FAN)
    return o


def s4(t, a, W, D):  # pregunta + cierre del garaje; bucle: termina en la imagen del gancho
    tc = wa(W, ["Comenta", "comenta"], D * 0.35)
    o = hook_image(t, a, talk=True)
    if t < tc:
        o += badge(540, 1680, ease(t / 0.3), "¿TE LO LLEVAS A CASA?", fill=GOLD, fs=52, rot=3 * math.sin(t * 2))
    elif t < D - 0.35:
        o += garage_bar(t, tc, y=1350)
    return o


SCENES = [
    dict(bg=bg_neon_city(39), fn=s0, big="ROBOT DE 2006", h="GTA 6 esconde un robot mayordomo de 2006"),
    dict(bg='<rect width="1080" height="1920" fill="#3a0ca3"/>', fn=s1, h="Domestobot", sub="de Vice City Stories (2006)"),
    dict(bg='<rect width="1080" height="1920" fill="#14213d"/>', fn=s2, h="Escondido en Vice City", sub="dentro del juego"),
    dict(bg='<rect width="1080" height="1920" fill="#2d6a4f"/>', fn=s3, h="¿Guiño de Rockstar?",
         sub="Lo encontraron los jugadores"),
    dict(bg=bg_neon_city(39), fn=s4, big="ROBOT DE 2006", h="GTA 6 esconde un robot mayordomo de 2006"),
]

META = dict(
    title="GTA 6 esconde un robot mayordomo de 2006",
    thumb="#39 ROBOT DE 2006",
    description="GTA 6 esconde un robot mayordomo de 2006: Domestobot, el robot doméstico de GTA Vice City Stories, "
                "está escondido en un almacén de Vice City y tiene un compartimento secreto. Rockstar no lo ha "
                "anunciado: lo encontraron los jugadores y lo cuentan GamesRadar y Vandal. Easter egg #39 de la serie. "
                "Sin spoilers. Arte propio, sin capturas ni personajes del juego.\n\n"
                "Y comenta: tu coche entra en El Garaje de Leonida, el garaje que construimos entre todos.\n"
                "#shorts #gta6 #eastereggs #gtavi #vicecity",
    tags=["GTA 6", "GTA VI", "GTA 6 easter egg", "Domestobot", "GTA 6 robot", "Vice City Stories", "GTA 6 secretos",
          "easter eggs GTA 6", "GTA 6 Vice City", "El Garaje de Leonida"],
    made_for_kids=False,
    pinned="¿Te lo llevarías a casa? Sí o no aquí abajo. Esta noche, el #40. Y comenta: tu coche entra en el garaje",
    related="Easter egg #37: ¿GTA 6 esconde a Messi en un cromo? (0037-cromo-de-messi)",
)

facts = [
    ("GTA 6 salió el 19-11-2026 en PS5 y Xbox Series X|S",
     "ideas.md #2 (Take-Two, resultados 09-11-2026); 0016-0038", "consultado 2026-12-26"),
    ("En un almacén de Vice City, al que se llega trepando por tejados y abriendo una puerta, está Domestobot, el robot "
     "doméstico de GTA Vice City Stories (2006); con un gesto abre un compartimento con botín",
     "GamesRadar (gamesradar.com/games/grand-theft-auto/gta-6-domestobot/); Vandal en X (@VandalOnline, 04-12-2026, "
     "x.com/VandalOnline/status/2128821628838588838); también Game Rant (gamerant.com/gta-6-domestobot-location-"
     "secret-loot/), GTA Scoop, Heist Atlas", "consultado 2026-12-26 por resúmenes de búsqueda"),
    ("Domestobot salió en GTA Vice City Stories (PSP, 2006), y antes en anuncios de radio de GTA Vice City",
     "Game Rant y GTA Scoop (resúmenes); dato de la saga", "consultado 2026-12-26"),
    ("Rockstar no lo ha anunciado: lo encontraron los jugadores", "ninguna nota de Rockstar; los medios lo atribuyen a "
     "jugadores", "consultado 2026-12-26"),
    ("NO usados: ubicación exacta (Salton/Balsero: difiere), botín (1.400 $ o 3.000 $, reloj), el gesto (peineta), "
     "que imite a su dueño (solo Vandal), nombre de la misión de 2006", "discrepancia o una sola fuente", "descartado"),
]
