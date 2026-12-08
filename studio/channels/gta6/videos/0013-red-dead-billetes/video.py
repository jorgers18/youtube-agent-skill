"""EASTER EGG #13 — Los guiños a Red Dead Redemption en los tráileres de GTA 6.

1) Tráiler 2 (06-05-2025): en una escena de club se ven billetes; un usuario de Reddit (cph2001) señaló que llevan las
   caras de dos presidentes ficticios del universo Red Dead, Thaddeus Waxman y Franklin Hardin, que salen en los cromos
   coleccionables (tarjetas de cigarrillos) de Red Dead Redemption 2. Prensa: GamesRadar, LevelUp, VidaExtra.
2) Tráiler 1 (05-12-2023): en la puerta de una tienda hay una pegatina con una cara que los fans (@tempestGTA en X,
   12-12-2023) compararon con el cartel de "se busca" de Everett Morgan, forajido de Red Dead Online. Prensa: GameSpot, IGN.
Rockstar no ha confirmado nada: se dice en voz que lo vieron los fans y que lo de "mismo universo" es lectura de la prensa.

Own art only: our own neon club with generic dancers and flying generic bills (no real or game currency design), a
generic banknote with a faceless moustached oval portrait, a generic shop door with a generic sticker and a generic
"SE BUSCA" poster we draw, a desert with cactus vs a neon city. Narrators: the channel's generic hosts (0007-0012).
No game character, logo or screenshot; no real people. Cigarette cards are called "cromos" (público adolescente).
"""
import math
from art import person, car, bg_neon_city, bg_beach_sunset
from core import ease, wt

TAG = "EASTER EGG"

LINES = [
    # Fonética: "Ge te a seis" = GTA 6; "Rocstar" = Rockstar; "Red Ded Redémpshon" = Red Dead Redemption;
    # "Uácsman" = Waxman; "Járdin" = Hardin; "Éverett Mórgan" = Everett Morgan; "Réddit" = Reddit.
    "¡En los tráileres de Ge te a seis hay guiños escondidos a otro juego de Rocstar!",
    "En el segundo tráiler, en un club, vuelan billetes. Los fans de Réddit pausaron y miraron las caras.",
    "Son Uácsman y Járdin, dos presidentes inventados que salen en los cromos de Red Ded Redémpshon dos.",
    "Y en el primer tráiler, los fans vieron en una puerta la cara de Éverett Mórgan, un forajido del Oeste.",
    "La prensa lo ve como una pista de que los dos juegos comparten universo. Rocstar no lo ha confirmado.",
    "¿Crees que están conectados? Cuéntamelo en comentarios. ¡Sígueme para más de Leonida!",
]

GUY = dict(skin="tan", hair="short", haircol="#111", shirt="#4df3ff", pants="#1d3557", cap="#ff4fd8")
GIRL = dict(skin="dark", hair="curly", haircol="#1b1b1b", shirt="#ffd60a", pants="#3a0ca3", glasses=True)
D1 = dict(skin="light", hair="slick", haircol="#6d4c41", shirt="#ff4fd8", pants="#212529")
D2 = dict(skin="brown", hair="buzz", haircol="#222", shirt="#80ffdb", pants="#3a0ca3")
PINK, CYAN, GOLD, RED, GREEN, SAND = "#ff4fd8", "#4df3ff", "#ffd60a", "#e63946", "#2dc653", "#e9c46a"
FONT = 'font-family="DejaVu Sans" font-weight="bold"'


def badge(x, y, s, txt, fill=GOLD, ink="#111", rot=0.0, fs=72):
    if s <= 0:
        return ""
    w = max(380, fs * 0.72 * len(txt) + 90)
    return (f'<g transform="translate({x},{y}) rotate({rot:.1f}) scale({s:.2f})">'
            f'<rect x="{-w / 2}" y="-70" width="{w}" height="140" rx="70" fill="{fill}" stroke="#111" stroke-width="8"/>'
            f'<text y="{fs // 3}" {FONT} font-size="{fs}" text-anchor="middle" fill="{ink}">{txt}</text></g>')


def portrait(cx, cy, r, ink="#1b4332", hat=False):
    """Faceless generic oval bust with a big moustache (drawn by us, not any game character)."""
    h = (f'<path d="M{cx - r * 1.1} {cy - r * 0.55} L{cx + r * 1.1} {cy - r * 0.55} L{cx + r * 0.6} {cy - r * 0.75} '
         f'Q{cx} {cy - r * 1.5} {cx - r * 0.6} {cy - r * 0.75} Z" fill="{ink}"/>') if hat else ""
    return (f'<ellipse cx="{cx}" cy="{cy + r * 1.05}" rx="{r * 1.1}" ry="{r * 0.55}" fill="{ink}"/>'
            f'<ellipse cx="{cx}" cy="{cy}" rx="{r * 0.62}" ry="{r * 0.78}" fill="none" stroke="{ink}" stroke-width="{r * 0.09:.1f}"/>'
            f'<path d="M{cx - r * 0.42} {cy + r * 0.18} Q{cx - r * 0.2} {cy + r * 0.02} {cx} {cy + r * 0.16} '
            f'Q{cx + r * 0.2} {cy + r * 0.02} {cx + r * 0.42} {cy + r * 0.18} Q{cx} {cy + r * 0.4} {cx - r * 0.42} {cy + r * 0.18} Z" '
            f'fill="{ink}"/>' + h)


def bill(x, y, s, rot=0.0, label="", value="1"):
    """Our own generic banknote (green, invented design)."""
    if s <= 0:
        return ""
    lab = f'<text y="150" {FONT} font-size="44" text-anchor="middle" fill="#1b4332">{label}</text>' if label else ""
    return (f'<g transform="translate({x},{y}) rotate({rot:.1f}) scale({s:.2f})">'
            f'<rect x="-300" y="-140" width="600" height="280" rx="18" fill="#b7e4c7" stroke="#1b4332" stroke-width="10"/>'
            f'<rect x="-270" y="-110" width="540" height="220" rx="10" fill="none" stroke="#2d6a4f" stroke-width="5"/>'
            f'<circle r="92" fill="#d8f3dc" stroke="#2d6a4f" stroke-width="6"/>' + portrait(0, -10, 70)
            + f'<text x="-235" y="-60" {FONT} font-size="56" fill="#1b4332">{value}</text>'
            f'<text x="235" y="95" {FONT} font-size="56" text-anchor="end" fill="#1b4332">{value}</text>{lab}</g>')


def door(x, y, s, sticker=0.0):
    """Generic glass shop door with a round sticker that pops in."""
    if s <= 0:
        return ""
    st = (f'<g transform="translate(0,-60) scale({sticker:.2f})"><circle r="95" fill="#fff" stroke="{RED}" stroke-width="10"/>'
          + portrait(0, -10, 62, ink="#3d2b1f") + '</g>') if sticker > 0 else ""
    return (f'<g transform="translate({x},{y}) scale({s:.2f})">'
            f'<rect x="-260" y="-520" width="520" height="1040" rx="16" fill="#6c757d"/>'
            f'<rect x="-220" y="-480" width="440" height="900" rx="10" fill="#a8dadc" opacity=".55"/>'
            f'<rect x="150" y="-20" width="40" height="120" rx="12" fill="#ced4da"/>'
            f'<text y="-330" {FONT} font-size="64" text-anchor="middle" fill="{RED}">ABIERTO</text>{st}</g>')


def wanted(x, y, s, rot=0.0):
    """Old-west style 'SE BUSCA' poster drawn by us."""
    if s <= 0:
        return ""
    return (f'<g transform="translate({x},{y}) rotate({rot:.1f}) scale({s:.2f})">'
            f'<rect x="-230" y="-320" width="460" height="640" fill="#f4e1b5" stroke="#7f5539" stroke-width="10"/>'
            f'<text y="-220" {FONT} font-size="78" text-anchor="middle" fill="#7f5539">SE BUSCA</text>'
            + portrait(0, -20, 110, ink="#3d2b1f", hat=True)
            + f'<text y="250" {FONT} font-size="44" text-anchor="middle" fill="#7f5539">FORAJIDO</text></g>')


def cactus(x, y, s):
    return (f'<g transform="translate({x},{y}) scale({s:.2f})" fill="#2d6a4f">'
            f'<rect x="-35" y="-300" width="70" height="300" rx="35"/><rect x="-120" y="-200" width="60" height="120" rx="30"/>'
            f'<rect x="-120" y="-110" width="110" height="50" rx="25"/><rect x="60" y="-240" width="60" height="140" rx="30"/>'
            f'<rect x="10" y="-130" width="110" height="50" rx="25"/></g>')


def s0(t, a, W, D):  # hook: neon street, hosts, "¿OTRO JUEGO?" badge and a western hat dropping in
    k = ease((t - wt(W, "guiños", D * 0.4)) / 0.5)
    hat = (f'<g transform="translate(540,{820 - 300 * (1 - k):.0f}) scale({1.4 * k:.2f}) rotate({8 * math.sin(t * 3):.1f})">'
           f'<ellipse cy="40" rx="260" ry="50" fill="#7f5539"/><path d="M-140 40 Q-150 -150 0 -130 Q150 -150 140 40 Z" fill="#9c6644"/>'
           f'<rect x="-140" y="-10" width="280" height="30" fill="#3d2b1f"/></g>') if k > 0 else ""
    return (hat
            + badge(540, 520, ease((t - wt(W, "otro", D * 0.75)) / 0.3), "¿OTRO JUEGO?", fill=RED, ink="#fff", rot=-6)
            + person(250, 1720, 0.42, face="shock" if k > 0.5 else "smile", mouth=a if a > 0.05 else None, **GUY)
            + person(830, 1720, 0.42, flip=True, face="smile", **GIRL))


def s1(t, a, W, D):  # neon club: dancers, flying generic bills, then PAUSE
    p = ease((t - wt(W, "pausaron", D * 0.6)) / 0.3)
    ft = t if p < 0.5 else wt(W, "pausaron", D * 0.6)
    bills = "".join(bill(140 + i * 200 + 40 * math.sin(ft * 2 + i), 300 + ((ft * 260 + i * 330) % 1100), 0.32,
                         rot=(ft * 90 + i * 50) % 360) for i in range(5))
    lights = "".join(f'<circle cx="{180 + i * 240}" cy="180" r="70" fill="{c}" opacity="{0.4 + 0.4 * abs(math.sin(ft * 4 + i)):.2f}"/>'
                     for i, c in enumerate((PINK, CYAN, GOLD, GREEN)))
    pause = (f'<g opacity="{p:.2f}"><rect x="0" y="0" width="1080" height="1920" fill="#000" opacity=".35"/>'
             f'<rect x="440" y="760" width="70" height="220" rx="10" fill="#fff"/><rect x="570" y="760" width="70" height="220" rx="10" fill="#fff"/></g>')
    return (lights + f'<rect x="0" y="1450" width="1080" height="470" fill="#240046"/>'
            + person(300, 1500, 0.42, hands=((-185, -110), (185 + 30 * math.sin(ft * 8), -110)), tilt=6 * math.sin(ft * 5), **D1)
            + person(780, 1500, 0.42, flip=True, face="joy", hands=((-185, -110), (185, -110)), tilt=-6 * math.sin(ft * 5), **D2)
            + bills + pause
            + person(170, 1840, 0.26, mouth=a if a > 0.05 else None, **GUY))


def s2(t, a, W, D):  # zoom on two invented bills -> "PRESIDENTES INVENTADOS" + western cards
    k1 = ease(t / 0.4)
    k2 = ease((t - wt(W, "járdin", D * 0.25)) / 0.4)
    c = ease((t - wt(W, "cromos", D * 0.7)) / 0.4)
    cards = "".join(f'<g transform="translate({300 + i * 240},{1430 - 30 * c * (i % 2)}) rotate({(i - 1) * 9}) scale({c:.2f})">'
                    f'<rect x="-90" y="-130" width="180" height="260" rx="14" fill="#f4e1b5" stroke="#7f5539" stroke-width="8"/>'
                    + portrait(0, -20, 50, ink="#7f5539") + '</g>' for i in range(3))
    return (bill(540, 520, 1.25 * k1, rot=-4, label="UÁCSMAN"[:0] + "WAXMAN", value="1")
            + bill(540, 960, 1.25 * k2, rot=3, label="HARDIN", value="5")
            + badge(540, 1210, c, "CROMOS DE RED DEAD 2", fs=50, fill=SAND, rot=-3)
            + cards
            + person(900, 1820, 0.28, flip=True, face="shock", mouth=a if a > 0.05 else None, **GIRL))


def s3(t, a, W, D):  # shop door: sticker pops, then the old-west "SE BUSCA" poster slides in beside it
    k = ease(t / 0.4)
    st = ease((t - wt(W, "puerta", D * 0.35)) / 0.35)
    w = ease((t - wt(W, "forajido", D * 0.75)) / 0.4)
    return (f'<rect x="0" y="1500" width="1080" height="420" fill="#495057"/>'
            + door(330, 1000, 0.8 * k, sticker=st)
            + wanted(1180 - 400 * w, 900, 0.85, rot=5)
            + (f'<text x="590" y="900" {FONT} font-size="120" text-anchor="middle" fill="{GOLD}" opacity="{w:.2f}">=?</text>' if w > 0 else "")
            + badge(540, 360, st, "PRIMER TRÁILER", fill=CYAN, fs=58, rot=-4)
            + person(860, 1830, 0.28, flip=True, face="joy" if w > 0.5 else "smile", mouth=a if a > 0.05 else None, **GUY))


def s4(t, a, W, D):  # desert vs neon city joined by a question: same universe?
    k = ease(t / 0.5)
    q = ease((t - wt(W, "universo", D * 0.45)) / 0.4)
    n = ease((t - wt(W, "confirmado", D * 0.8)) / 0.3)
    desert = (f'<rect x="0" y="300" width="540" height="1100" fill="#f4a261"/><circle cx="270" cy="560" r="110" fill="#ffd166"/>'
              f'<rect x="0" y="1000" width="540" height="400" fill="{SAND}"/>' + cactus(160, 1100, 0.9) + cactus(420, 1060, 0.6))
    city = (f'<rect x="540" y="300" width="540" height="1100" fill="#3c096c"/>'
            + "".join(f'<rect x="{560 + i * 105}" y="{620 + (i * 137) % 260}" width="85" height="{780 - (i * 137) % 260}" '
                      f'fill="#10002b" stroke="{(PINK, CYAN)[i % 2]}" stroke-width="6"/>' for i in range(5)))
    return (f'<g opacity="{k:.2f}">{desert}{city}</g>'
            + badge(540, 850, q, "¿MISMO UNIVERSO?", fill=PINK, ink="#fff", fs=62, rot=-3)
            + badge(540, 1530, n, "ROCKSTAR NO LO CONFIRMA", fill="#fff", fs=46, rot=2)
            + person(220, 1820, 0.3, face="joy", mouth=a if a > 0.05 else None, **GUY)
            + person(860, 1820, 0.3, flip=True, face="smile", **GIRL))


def s5(t, a, W, D):  # beach CTA: car drives by, hosts wave
    return (car(-300 + 1680 * ((t * 0.25) % 1), 1830, 0.55, color=PINK, wheel_rot=-t * 600)
            + badge(540, 1150, 1.0, "¿CONECTADOS?", rot=4 * math.sin(t * 2))
            + person(220, 1600, 0.6, hands=((-170, -60), (170, -60)), **GUY)
            + person(860, 1600, 0.6, flip=True, face="joy", mouth=a if a > 0.05 else None,
                     hands=((-150, 240), (170 + 20 * math.sin(t * 12), -120)), **GIRL))


SCENES = [
    dict(bg=bg_neon_city(43), fn=s0, big="🤠", h="Guiño a otro juego", sub="Easter egg de GTA 6"),
    dict(bg='<rect width="1080" height="1920" fill="#10002b"/>', fn=s1, h="Billetes en el club", sub="Segundo tráiler (2025)"),
    dict(bg='<rect width="1080" height="1920" fill="#081c15"/>', fn=s2, h="Caras de Red Dead", sub="Lo vieron los fans"),
    dict(bg='<rect width="1080" height="1920" fill="#22223b"/>', fn=s3, h="Una pegatina", sub="Primer tráiler (2023)"),
    dict(bg='<rect width="1080" height="1920" fill="#1a0533"/>', fn=s4, h="¿Conectados?", sub="Según la prensa"),
    dict(bg=bg_beach_sunset(), fn=s5, h="¿Tú qué crees?", sub="Sígueme: más de Leonida"),
]

META = dict(
    title="El guiño a Red Dead escondido en los billetes de GTA 6 #shorts",
    thumb="¿MISMO UNIVERSO?",
    description="En el segundo tráiler de Grand Theft Auto VI (mayo de 2025), en una escena de club se ven billetes. "
                "Fans de Reddit se fijaron en las caras: serían Thaddeus Waxman y Franklin Hardin, dos presidentes "
                "ficticios que aparecen en los cromos coleccionables de Red Dead Redemption 2. Y en el primer tráiler "
                "(diciembre de 2023), los fans vieron en la puerta de una tienda una pegatina que recuerda al cartel de "
                "\"se busca\" de Everett Morgan, un forajido de Red Dead Online. La prensa (GamesRadar, LevelUp, "
                "VidaExtra, GameSpot, IGN) lo ve como una pista de que ambos juegos comparten universo, pero Rockstar "
                "Games no lo ha confirmado. ¿Crees que están conectados? Arte propio, sin capturas ni personajes de los "
                "juegos. #gta6 #gtavi #reddeadredemption2 #eastereggs #leonida",
    tags=["GTA 6", "GTA VI", "GTA 6 easter egg", "GTA 6 Red Dead", "Red Dead Redemption 2", "GTA 6 billetes",
          "GTA 6 tráiler 2", "easter eggs GTA 6", "secretos GTA 6", "universo Rockstar", "Everett Morgan",
          "GTA 6 curiosidades"],
    made_for_kids=False,
)

facts = [
    ("Tráiler 2 de GTA 6 (Rockstar, 06-05-2025): en una escena de club, los billetes muestran caras que fans de Reddit "
     "(usuario cph2001) identificaron con Thaddeus Waxman y Franklin Hardin, presidentes ficticios de los cromos "
     "(tarjetas de cigarrillos) de Red Dead Redemption 2",
     "GamesRadar, 'GTA 6's new trailer has a blink-and-you'll-miss-it reference to Red Dead Redemption 2...' "
     "(gamesradar.com/games/grand-theft-auto/gta-6s-new-trailer-has-a-blink-and-youll-miss-it-reference-to-red-dead-"
     "redemption-2-further-proving-theyre-set-in-the-same-universe); LevelUp, 'Grand Theft Auto VI compartiría universo "
     "con Red Dead Redemption' (levelup.com/noticia/grand-theft-auto-vi-compartiria-universo-con-red-dead-redemption-"
     "nueva-pista-del-trailer-conecta-a-las-2-franquicias-de-rockstar-games); VidaExtra (vidaextra.com/accion/no-aparece-"
     "trailer-esta-imagen-gta-6-esconde-a-vista-todos-conexion-red-dead-redemption-2-no-primera-vez)",
     "consultado 2026-12-08 por resúmenes de búsqueda (webs no accesibles desde la red del estudio)"),
    ("Tráiler 1 (05-12-2023): pegatina en la puerta de una tienda parecida al cartel de 'se busca' de Everett Morgan, "
     "objetivo de recompensa de Red Dead Online; la señaló @tempestGTA en X el 12-12-2023",
     "GameSpot, 'GTA 6 Trailer Features A Fun Red Dead Easter Egg' (gamespot.com/articles/gta-6-trailer-features-a-fun-"
     "red-dead-easter-egg/1100-6519962/); IGN (citado en resúmenes de búsqueda)",
     "consultado 2026-12-08 por resúmenes de búsqueda; IGN no leído directamente"),
    ("'Mismo universo' es lectura de prensa y fans; Rockstar no lo ha confirmado ni comentado",
     "GamesRadar, GameSpot ('still unclear why Rockstar... put in this easter egg')", "consultado 2026-12-08"),
    ("NO usados: el libro 'Red Dead' de 'J. Marston' en GTA V, qué billete exacto (1 $ u otro) lleva a Hardin, "
     "estado de lanzamiento, cualquier filtración", "prensa", "descartado"),
]
