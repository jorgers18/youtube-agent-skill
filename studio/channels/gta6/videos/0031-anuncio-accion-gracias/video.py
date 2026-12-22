"""EASTER EGG #31 — El anuncio de radio de Acción de Gracias que apareció de repente en GTA 6 (juego publicado).

GTA 6 salió el 19-11-2026 (PS5 y Xbox Series X|S). Hacia Acción de Gracias (jueves 26-11-2026), una semana después
del lanzamiento, los jugadores empezaron a oír en una emisora de radio del juego un anuncio satírico nuevo: una familia
bendice la mesa y acaba dando las gracias a una tienda de la cadena ficticia de Leonida por sus ofertas. Antes de esas
fechas nadie había contado haberlo oído. La prensa lo lee como señal de que el juego puede tener contenido ligado al
calendario real; Rockstar no lo ha confirmado ni ha anunciado nada de Navidad para GTA 6 (sí para GTA Online).
Prensa seria:
  - Game Informer ("Satirical holiday ads suddenly appearing in Grand Theft Auto VI", 30-11 / 01-12-2026).
  - Vandal (noticia 2026336015: "GTA 6 empieza a cambiar en función de las fechas del mundo real y los jugadores ya
    han descubierto un detalle", anuncio de Uncle Jack's coincidiendo con Acción de Gracias).
  - También Insider Gaming, Beebom, tbreak, Player.one, Game Rant (especulación de Navidad).
Por resúmenes de búsqueda (gameinformer.com y vandal.elespanol.com no accesibles desde el entorno).
Fuera de la voz: nombre de la tienda ("Uncle Jack's Liquor" o "Liquid": difiere) y que vende alcohol (tono), nombre
de la emisora (WKTT, no confirmado en dos serias), cómo se activa, si sigue sonando, que "el juego sigue el
calendario" como hecho (es lectura de prensa), evento de Navidad (no anunciado).

Ganchos (CRECIMIENTO.md §1):
  1. "Este anuncio de Ge te a seis apareció de repente."   <- ELEGIDO ("esto no debería existir", 9 palabras)
  2. "¿Ge te a seis sabe qué día es hoy?"                   (pregunta, pero promete más de lo confirmado)
  3. "Ge te a seis escondía un anuncio solo para un día."   (no sabemos si fue solo un día)
Bucle: la última frase acaba en "porque" y enlaza con "Este anuncio de Ge te a seis apareció de repente."
Tema del momento (§7): Navidad, ¿habrá anuncio navideño?

Own art only: a generic retro radio, a generic family at a table with a roast turkey, a calendar page and a price
tag, all drawn by us. No screenshot, no game character, no logo, no real person, no alcohol shown.
"""
import math
from art import person, bg_neon_city, bg_beach_sunset
from core import ease, wt

TAG = "EASTER EGG #31"

LINES = [
    # Fonética: "Ge te a seis" = GTA 6; "Rocstar" = Rockstar.
    "Este anuncio de Ge te a seis apareció de repente.",
    "Una semana después de salir el juego, justo en Acción de Gracias, los jugadores oyeron uno nuevo en la radio.",
    "Una familia bendice la mesa, y acaba dando las gracias a una tienda por sus ofertas.",
    "Antes de esa fecha, nadie lo había escuchado en Leonida.",
    "Rocstar no ha confirmado que el juego siga el calendario real, ni ha anunciado nada para Navidad.",
    "¿Crees que sonará uno navideño? Comenta y sígueme, porque",
]

DAD = dict(skin="tan", hair="short", haircol="#2b1d14", shirt="#e76f51", pants="#264653")
MOM = dict(skin="light", hair="slick", haircol="#9c6644", shirt="#2a9d8f", pants="#3a0ca3")
KID = dict(skin="dark", hair="curly", haircol="#111", shirt="#ffd60a", pants="#1d3557")
PINK, CYAN, GOLD, LIME, RED, ORANGE = "#ff4fd8", "#4df3ff", "#ffd60a", "#80ffdb", "#e63946", "#f4a261"
FONT = 'font-family="DejaVu Sans" font-weight="bold"'


def badge(x, y, s, txt, fill=GOLD, ink="#111", rot=0.0, fs=72):
    if s <= 0:
        return ""
    w = max(380, fs * 0.72 * len(txt) + 90)
    return (f'<g transform="translate({x},{y}) rotate({rot:.1f}) scale({s:.2f})">'
            f'<rect x="{-w / 2}" y="-70" width="{w}" height="140" rx="70" fill="{fill}" stroke="#111" stroke-width="8"/>'
            f'<text y="{fs // 3}" {FONT} font-size="{fs}" text-anchor="middle" fill="{ink}">{txt}</text></g>')


def radio(x, y, s, t=0.0, on=1.0):
    """Generic retro radio with sound waves (our drawing)."""
    if s <= 0:
        return ""
    waves = "".join(f'<path d="M{330 + i * 55} {-90 - i * 30} q{40 + i * 15} {90 + i * 30} 0 {180 + i * 60}" '
                    f'stroke="{LIME}" stroke-width="14" fill="none" stroke-linecap="round" '
                    f'opacity="{max(0.0, on * (0.5 + 0.5 * math.sin(t * 8 - i))):.2f}"/>' for i in range(3))
    wavesl = waves.replace('M3', 'M-3').replace(' q', ' q-')
    return (f'<g transform="translate({x},{y}) scale({s:.2f}) rotate({2 * math.sin(t * 6) * on:.1f})">'
            f'<line x1="150" y1="-150" x2="260" y2="-330" stroke="#111" stroke-width="10"/>'
            f'<circle cx="260" cy="-330" r="16" fill="{RED}"/>'
            f'<rect x="-300" y="-150" width="600" height="320" rx="50" fill="#bc6c25" stroke="#111" stroke-width="10"/>'
            f'<circle cx="-140" cy="10" r="110" fill="#6f4518" stroke="#111" stroke-width="8"/>'
            + "".join(f'<circle cx="-140" cy="10" r="{r}" fill="none" stroke="#4a2c0f" stroke-width="6"/>'
                      for r in (30, 60, 90))
            + f'<rect x="20" y="-90" width="230" height="90" rx="14" fill="{GOLD}" stroke="#111" stroke-width="6"/>'
            f'<line x1="{60 + 140 * (0.5 + 0.5 * math.sin(t))}" y1="-85" x2="{60 + 140 * (0.5 + 0.5 * math.sin(t))}" '
            f'y2="-5" stroke="{RED}" stroke-width="8"/>'
            f'<circle cx="80" cy="90" r="36" fill="#343a40" stroke="#111" stroke-width="6"/>'
            f'<circle cx="190" cy="90" r="36" fill="#343a40" stroke="#111" stroke-width="6"/>'
            + waves + wavesl + '</g>')


def turkey(x, y, s):
    """Roast turkey on a plate (our drawing)."""
    if s <= 0:
        return ""
    return (f'<g transform="translate({x},{y}) scale({s:.2f})">'
            f'<ellipse cx="0" cy="40" rx="190" ry="45" fill="#fff" stroke="#111" stroke-width="6"/>'
            f'<ellipse cx="0" cy="0" rx="140" ry="85" fill="#bc6c25" stroke="#111" stroke-width="7"/>'
            f'<ellipse cx="-30" cy="-25" rx="60" ry="25" fill="#dda15e" opacity=".8"/>'
            f'<path d="M110 -30 l70 -40 M120 10 l75 -15" stroke="#bc6c25" stroke-width="30" stroke-linecap="round"/>'
            f'<circle cx="185" cy="-72" r="18" fill="#fff" stroke="#111" stroke-width="4"/>'
            f'<circle cx="200" cy="-18" r="18" fill="#fff" stroke="#111" stroke-width="4"/></g>')


def table(y, k=1.0):
    return (f'<rect x="60" y="{y}" width="960" height="60" rx="14" fill="#9c6644" stroke="#111" stroke-width="8"/>'
            f'<rect x="120" y="{y + 60}" width="40" height="260" fill="#6f4518"/>'
            f'<rect x="920" y="{y + 60}" width="40" height="260" fill="#6f4518"/>'
            + turkey(540, y - 40, 0.9 * k))


def calendar(x, y, s, day="26", month="NOVIEMBRE", circled=0.0, cross=0.0):
    """Calendar page (our drawing)."""
    if s <= 0:
        return ""
    circ = (f'<ellipse cx="0" cy="60" rx="150" ry="120" fill="none" stroke="{RED}" stroke-width="14" '
            f'stroke-dasharray="{900 * circled:.0f} 900"/>' if circled > 0 else "")
    x_ = (f'<path d="M-140 -40 L140 200 M140 -40 L-140 200" stroke="{RED}" stroke-width="18" stroke-linecap="round" '
          f'opacity="{cross:.2f}"/>' if cross > 0 else "")
    return (f'<g transform="translate({x},{y}) scale({s:.2f})">'
            f'<rect x="-230" y="-200" width="460" height="460" rx="24" fill="#fff" stroke="#111" stroke-width="10"/>'
            f'<rect x="-230" y="-200" width="460" height="120" rx="24" fill="{RED}" stroke="#111" stroke-width="10"/>'
            f'<text y="-120" {FONT} font-size="54" text-anchor="middle" fill="#fff">{month}</text>'
            f'<text y="130" {FONT} font-size="200" text-anchor="middle" fill="#111">{day}</text>'
            + circ + x_ + '</g>')


def tag(x, y, s, txt="¡OFERTAS!", rot=-10):
    if s <= 0:
        return ""
    return (f'<g transform="translate({x},{y}) rotate({rot}) scale({s:.2f})">'
            f'<path d="M-260 -80 H160 L220 0 L160 80 H-260 Z" fill="{GOLD}" stroke="#111" stroke-width="8"/>'
            f'<circle cx="160" cy="0" r="16" fill="#fff" stroke="#111" stroke-width="5"/>'
            f'<text x="-30" y="22" {FONT} font-size="62" text-anchor="middle" fill="#111">{txt}</text></g>')


def tree(x, y, s, t=0.0, lights=1.0):
    """Generic Christmas tree with a question mark (our drawing)."""
    if s <= 0:
        return ""
    bulbs = "".join(f'<circle cx="{bx}" cy="{by}" r="18" fill="{(RED, GOLD, CYAN, PINK)[(i + int(t * 4)) % 4]}" '
                    f'opacity="{lights:.2f}"/>' for i, (bx, by) in enumerate(
                        [(-60, -260), (50, -200), (-90, -110), (80, -60), (-120, 20), (20, -140), (110, 40)]))
    return (f'<g transform="translate({x},{y}) scale({s:.2f})">'
            f'<rect x="-30" y="60" width="60" height="80" fill="#6f4518"/>'
            f'<polygon points="0,-380 -190,80 190,80" fill="#2d6a4f" stroke="#111" stroke-width="8"/>'
            f'<polygon points="0,-430 18,-390 60,-390 26,-365 40,-325 0,-350 -40,-325 -26,-365 -60,-390 -18,-390" '
            f'fill="{GOLD}" stroke="#111" stroke-width="5"/>' + bulbs + '</g>')


def s0(t, a, W, D):  # hook: radio suddenly playing something new
    k = ease((t - wt(W, "apareció", D * 0.5)) / 0.4)
    return (radio(540, 1150, 1.05 + 0.05 * math.sin(t * 10) * k, t, on=k)
            + badge(540, 1520, k, "¡ANUNCIO NUEVO!", fill=PINK, ink="#fff", fs=62, rot=-4)
            + person(880, 1700, 0.45, flip=True, face="shock" if k > 0.5 else "smile",
                     mouth=a if a > 0.05 else None, hands=((-160, -140), (160, -140)), **KID))


def s1(t, a, W, D):  # one week after launch, Thanksgiving: calendar 19 -> 26
    c = ease((t - wt(W, "Acción", D * 0.5)) / 0.5)
    r = ease((t - wt(W, "radio", D * 0.85)) / 0.4)
    return (calendar(300, 1050, 0.62, day="19", month="NOVIEMBRE", cross=ease((t - wt(W, "semana", 0.2)) / 0.4))
            + f'<text x="560" y="1110" {FONT} font-size="120" fill="#fff" stroke="#111" stroke-width="5">→</text>'
            + calendar(800, 1050, 0.62 * max(0.2, c), day="26", month="NOVIEMBRE", circled=c)
            + badge(540, 1430, c, "ACCIÓN DE GRACIAS", fill=ORANGE, fs=56, rot=3)
            + radio(540, 1740, 0.5 * r, t, on=r))


def s2(t, a, W, D):  # family blesses the table... and thanks a shop for its deals
    g = ease((t - wt(W, "gracias", D * 0.55)) / 0.5)
    hands_pray = ((-40, -10), (40, -10))
    return (person(200, 1290, 0.7, face="smile", hands=hands_pray, **DAD)
            + person(540, 1250, 0.6, face="smile", hands=hands_pray, **KID)
            + person(880, 1290, 0.7, flip=True, face="joy" if g > 0.5 else "smile", hands=hands_pray, **MOM)
            + table(1460, 0.7)
            + tag(540, 820, g, rot=-6 + 3 * math.sin(t * 6))
            + badge(540, 1880, ease((t - wt(W, "bendice", D * 0.15)) / 0.4), "¿BENDECIR LA MESA?", fill="#fff",
                    fs=50, rot=-2))


def s3(t, a, W, D):  # before that date, nobody had heard it
    k = ease((t - wt(W, "nadie", D * 0.5)) / 0.4)
    return (radio(540, 1050, 0.8, t, on=0.0)
            + (f'<g opacity="{k:.2f}"><circle cx="540" cy="1050" r="330" fill="none" stroke="{RED}" '
               f'stroke-width="28"/><line x1="310" y1="820" x2="770" y2="1280" stroke="{RED}" stroke-width="28"/></g>'
               if k > 0 else "")
            + badge(540, 1520, k, "NADIE LO HABÍA OÍDO", fill=GOLD, fs=52, rot=3)
            + calendar(540, 1790, 0.0))


def s4(t, a, W, D):  # Rockstar hasn't confirmed calendar content nor Christmas
    r = ease((t - wt(W, "Rocstar", D * 0.1)) / 0.4)
    n = ease((t - wt(W, "Navidad", D * 0.8)) / 0.4)
    return (calendar(300, 1080, 0.6, day="?", month="CALENDARIO")
            + tree(790, 1270, 0.75 * max(0.3, n), t, lights=n)
            + badge(540, 720, r, "SIN CONFIRMAR", fill="#fff", fs=60, rot=-2)
            + badge(540, 1560, n, "¿Y EN NAVIDAD?", fill=RED, ink="#fff", fs=58, rot=3)
            + person(540, 1720, 0.4, face="smile", mouth=a if a > 0.05 else None, **DAD))


def s5(t, a, W, D):  # CTA, loops back to the radio of the hook
    return (radio(540, 1000, 0.75, t, on=1.0)
            + tree(900, 1250, 0.45, t)
            + badge(540, 700, 1.0, "¿SONARÁ UNO NAVIDEÑO?", fs=50, rot=4 * math.sin(t * 2))
            + person(220, 1600, 0.6, hands=((-170, -60), (170, -60)), **MOM)
            + person(860, 1600, 0.6, flip=True, face="joy", mouth=a if a > 0.05 else None,
                     hands=((-150, 240), (170 + 20 * math.sin(t * 12), -120)), **KID))


SCENES = [
    dict(bg=bg_neon_city(31), fn=s0, big="#31", h="Un anuncio que no estaba", sub="Easter egg del juego"),
    dict(bg='<rect width="1080" height="1920" fill="#3a0ca3"/>', fn=s1, h="Acción de Gracias",
         sub="Una semana después"),
    dict(bg='<rect width="1080" height="1920" fill="#ffb4a2"/>', fn=s2, h="Bendicen la mesa...",
         sub="...y dan las gracias a una tienda"),
    dict(bg='<rect width="1080" height="1920" fill="#240046"/>', fn=s3, h="Antes, nada", sub="Nadie lo había oído"),
    dict(bg='<rect width="1080" height="1920" fill="#10002b"/>', fn=s4, h="¿Oficial?", sub="Rockstar no lo confirma"),
    dict(bg=bg_beach_sunset(), fn=s5, h="¿Y en Navidad?", sub="Comenta y sígueme"),
]

META = dict(
    title="GTA 6: el anuncio secreto que apareció de repente",
    thumb="#31 ¿SALIÓ SOLO?",
    description="GTA 6 escondía un anuncio de radio que apareció de repente: una semana después del lanzamiento, en "
                "Acción de Gracias, los jugadores de Grand Theft Auto VI oyeron uno nuevo en el que una familia bendice "
                "la mesa y acaba dando las gracias a una tienda por sus ofertas. Antes nadie lo había oído. Rockstar "
                "Games no ha confirmado que el juego siga el calendario real ni ha anunciado nada para Navidad. Lo "
                "cuentan Game Informer y Vandal. Easter egg #31 de la serie. Sin spoilers. Arte propio, sin capturas "
                "ni personajes del juego.\n"
                "#shorts #gta6 #eastereggs #navidad #gtavi",
    tags=["GTA 6", "GTA VI", "GTA 6 easter egg", "GTA 6 Navidad", "GTA 6 Acción de Gracias", "GTA 6 radio",
          "GTA 6 secretos", "easter eggs GTA 6", "Leonida", "GTA 6 anuncio secreto"],
    made_for_kids=False,
    pinned="¿Crees que en Navidad sonará un anuncio nuevo en Leonida? Si lo oyes, avisa aquí. Esta noche, el #32. "
           "Y si quieres más Navidad en GTA 6, mira el #29: la casa decorada todo el año.",
    related="Easter egg #29: la casa de Navidad (0029-casa-navidad), mismo tema navideño",
)

facts = [
    ("GTA 6 salió el 19-11-2026 en PS5 y Xbox Series X|S (sin PC anunciado)",
     "ideas.md #2 (Take-Two, resultados 09-11-2026); 0016-0030", "consultado 2026-12-22"),
    ("Hacia Acción de Gracias (26-11-2026), una semana después del lanzamiento, los jugadores oyeron en la radio del "
     "juego un anuncio nuevo de una tienda ficticia; antes no se había oído",
     "Game Informer (gameinformer.com/2026/11/30/satirical-holiday-ads-suddenly-appearing-in-grand-theft-auto-vi y "
     "/2026/12/01/...); Vandal (vandal.elespanol.com/noticia/2026336015/gta-6-empieza-a-cambiar-en-funcion-de-las-"
     "fechas-del-mundo-real-y-los-jugadores-ya-han-descubierto-un-detalle/); también Insider Gaming, Beebom, tbreak",
     "consultado 2026-12-22 por resúmenes de búsqueda (webs no accesibles desde el entorno)"),
    ("En el anuncio una familia bendice la mesa y acaba dando las gracias a la tienda por sus ofertas",
     "Game Informer (por resumen); tbreak, Talkesport, Beebom", "consultado 2026-12-22 por resúmenes de búsqueda"),
    ("Rockstar no ha confirmado contenido ligado al calendario ni ha anunciado evento de Navidad para GTA 6",
     "Game Informer, Vandal ('Rockstar no ha confirmado'); Newswire sin anuncio para Leonida (resúmenes)",
     "consultado 2026-12-22"),
    ("NO usados: nombre de la tienda (Liquor/Liquid, difiere), alcohol, emisora WKTT, si sigue sonando, activación",
     "una sola fuente seria o tono", "descartado"),
]
