"""LOCURAS DEL FÚTBOL #41 — Más de 50 expulsados en un solo partido (Brasil, 1-11-2026).

Tema del momento (noviembre de 2026). Ida de la semifinal de la Segunda División del Mineiro Sub-20, Uberlândia-Mamoré
(1-11-2026): en el descuento, tras el 3.er gol del Mamoré, pelea entre los dos banquillos; el árbitro (Fernando Patrick
Drosghic Modesto) expulsa a 43 jugadores, más técnicos y dirigentes. Supera los 36 de Claypole-Victoriano Arenas
(Argentina, 2011, récord Guinness).
Evitado en voz: el total exacto (50, 51, 52 o 53 según la fuente -> "más de cincuenta"), minuto exacto, nombres,
desenlace de la eliminatoria y si Guinness ya lo ha homologado (no consta).

CRECIMIENTO.md §11: cifra absurda, "+50 ROJAS" enorme desde el fotograma 0, 5 frases, ~55 palabras, 18-22 s,
primera frase = título en voz.
Ganchos (hookscore.py, calibrado en inglés: todo WEAK, se decide a mano):
  1. "Más de cincuenta expulsados en un solo partido."   <- ELEGIDO: cifra en la 1.ª palabra; bucle "...porque hubo..."
  2. "El árbitro sacó tantas rojas que se quedó sin jugadores."  (sin cifra)
  3. "¿Cuántas rojas caben en un partido?"                       (pregunta floja)
Título + portada (title.py): "+50 expulsados en un solo partido" (33 car.) + "¡ROJA A TODOS!".
Cierre del canal (ESTADIO.md): barra 55/100 (próxima meta: porterías) con "¡Comenta y sales en la grada!".
"""
import math
from art import player, bg_stadium, bg_pitch, bg_scoreboard
from core import ease, wt

TAG = "LOCURAS DEL FÚTBOL #41"
SUBS, GOAL = 55, 100  # suscriptores y siguiente meta (porterías y banquillos)

LINES = [
    "Más de cincuenta expulsados en un solo partido.",
    "Brasil, noviembre de dos mil veintiséis: semifinal sub veinte, y en el descuento un gol acaba en pelea entre los dos equipos.",
    "El árbitro expulsa a cuarenta y tres jugadores, y además a entrenadores y directivos.",
    "El récord era de Argentina, dos mil once: treinta y seis expulsados.",
    "¿Cuántas rojas habrías sacado tú? Comenta y sales en la grada... porque hubo...",
]

FONT = 'font-family="DejaVu Sans" font-weight="bold" text-anchor="middle"'
# Camisetas genéricas sin escudos.
A = dict(skin="tan", hair="short", haircol="#1a1a1a", shirt="#2a9d8f", shorts="#ffffff", num="7", numcol="#ffffff")
B = dict(skin="brown", hair="buzz", haircol="#111111", shirt="#e63946", shorts="#111111", num="10", numcol="#ffffff")
REF = dict(skin="light", hair="short", haircol="#3a2a1a", shirt="#ffd60a", shorts="#111111", num="", numcol="#111111")


def wa(W, keys, default):
    for k in keys:
        s = wt(W, k, None)
        if s is not None:
            return s
    return default


def m(a):
    return a if a > 0.05 else None


def board(x, y, txt, s=1.0, col="#ffd60a", w=700, fs=124):
    return (f'<g transform="translate({x},{y}) scale({s:.2f})"><rect x="-{w // 2}" y="-100" width="{w}" height="180" rx="26" '
            f'fill="#0d0f16" stroke="{col}" stroke-width="10"/><text x="0" y="45" {FONT} font-size="{fs}" fill="{col}">{txt}</text></g>')


def redcard(x, y, s=1.0, rot=0):
    return (f'<g transform="translate({x},{y}) rotate({rot:.0f}) scale({s:.2f})"><rect x="-38" y="-55" width="76" height="110" '
            f'rx="8" fill="#e00000" stroke="#111" stroke-width="5"/></g>')


def stadium_bar(t, t0, y=800):
    """Cierre del canal: barra del estadio + '¡Comenta y sales en la grada!'."""
    k = ease((t - t0) / 0.35)
    fw = 884 * (SUBS / GOAL) * ease((t - t0) / 0.8)
    return (f'<g transform="translate(540,{y}) scale({0.4 + 0.6 * k:.2f}) translate(-540,{-y})">'
            f'<rect x="60" y="{y - 150}" width="960" height="410" rx="34" fill="#0d0f16" stroke="#3ddc97" stroke-width="10"/>'
            f'<text x="540" y="{y - 80}" {FONT} font-size="44" fill="#ffffff">EL ESTADIO DE LA AFICIÓN</text>'
            f'<rect x="90" y="{y - 40}" width="900" height="90" rx="45" fill="#1a1d2b" stroke="#ffffff" stroke-width="6"/>'
            f'<rect x="98" y="{y - 32}" width="{fw:.0f}" height="74" rx="37" fill="#3ddc97"/>'
            f'<text x="540" y="{y + 24}" {FONT} font-size="50" fill="#ffffff" stroke="#111" stroke-width="3" paint-order="stroke">'
            f'{SUBS} / {GOAL} · PORTERÍAS</text>'
            f'<text x="540" y="{y + 140}" {FONT} font-size="64" fill="#ffd60a">¡COMENTA Y SALES</text>'
            f'<text x="540" y="{y + 222}" {FONT} font-size="64" fill="#ffd60a">EN LA GRADA!</text></g>')


# Cifra en grande desde el fotograma 0 (en el fondo: sin fundido).
HOOK_TXT = (f'<text x="540" y="600" {FONT} font-size="200" fill="#ff3b1f" stroke="#111" stroke-width="16" '
            f'paint-order="stroke">+50</text><text x="540" y="740" {FONT} font-size="110" fill="#ffffff" stroke="#111" '
            f'stroke-width="10" paint-order="stroke">EXPULSADOS</text>')
HOOK_BG = bg_stadium(night=True, seed=41) + HOOK_TXT


def rain_cards(t, n=18, seed=0):
    o = ""
    for i in range(n):
        x = (i * 151 + seed) % 1000 + 40 + 25 * math.sin(t * 2 + i)
        y = (i * 233 + 260 * t * (1 + i % 3)) % 1500 + 820
        o += redcard(x, y, 0.55, rot=30 * math.sin(t * 3 + i))
    return o


def hook_image(t, a):
    up = -200 - 20 * math.sin(t * 8)
    o = rain_cards(t)
    o += player(540, 1700 + 4 * math.sin(t * 5), 0.44, face="smile", mouth=m(a), hands=((-150, 200), (170, up)), **REF)
    o += redcard(540 + 170 * 0.44, 1700 + up * 0.44 - 45, 1.0, rot=10)
    return o


def s0(t, a, W, D):  # gancho: "+50 EXPULSADOS" desde el fotograma 0
    o = hook_image(t, a)
    tp = wa(W, ["partido"], D * 0.7)
    if t >= tp:
        o += board(540, 960, "¡EN 1 PARTIDO!", 0.3 + 0.55 * ease((t - tp) / 0.3), col="#ffd60a", w=900, fs=110)
    return o


def s1(t, a, W, D):  # Brasil, sub-20, gol en el descuento -> pelea
    tg = wa(W, ["gol"], D * 0.55)
    tp = wa(W, ["pelea"], D * 0.75)
    o = board(540, 640, "BRASIL · SUB-20", 0.75, col="#ffffff", w=1100, fs=96)
    if t < tp:
        o += player(330, 1650, 0.42, face="joy" if t >= tg else "smile", mouth=m(a), pose="celebrate" if t >= tg else "stand", **B)
        o += player(760, 1650, 0.42, face="shock" if t >= tg else "smile", flip=True, **A)
        if t >= tg:
            o += board(540, 900, "¡GOL EN EL DESCUENTO!", 0.3 + 0.45 * ease((t - tg) / 0.3), col="#3ddc97", w=1300, fs=86)
    else:
        sh = 18 * math.sin(t * 30)
        for i, (x, kit) in enumerate(((220, A), (420, B), (640, A), (860, B))):
            o += player(x + sh * (1 if i % 2 else -1), 1650, 0.36, face="smile" if i == 1 else "shock", flip=i % 2 == 1,
                        mouth=m(a) if i == 1 else None, hands=((-150, -150), (150, -150)), **kit)
        o += board(540, 900, "¡PELEA!", 0.3 + 0.6 * ease((t - tp) / 0.3), col="#ff3b1f", w=700, fs=130)
    return o


def s2(t, a, W, D):  # 43 jugadores + técnicos y directivos
    tj = wa(W, ["43", "cuarenta"], D * 0.3)
    k = ease((t - tj) / 1.4) if t >= tj else 0
    n = round(43 * k)
    o = board(540, 640, f"{n} JUGADORES", 0.85, col="#ff3b1f", w=1150, fs=110)
    te = wa(W, ["entrenadores"], D * 0.7)
    if t >= te:
        o += board(540, 870, "+ TÉCNICOS Y DIRECTIVOS", 0.3 + 0.4 * ease((t - te) / 0.3), col="#ffffff", w=1550, fs=84)
    o += rain_cards(t, 10, 77)
    o += player(540, 1700, 0.44, face="smile", mouth=m(a), hands=((-170, -200), (170, -200)), **REF)
    o += redcard(540 - 170 * 0.44, 1700 - 200 * 0.44 - 45, 0.9, rot=-12)
    o += redcard(540 + 170 * 0.44, 1700 - 200 * 0.44 - 45, 0.9, rot=12)
    return o


def s3(t, a, W, D):  # el récord anterior: 36 (Argentina 2011)
    t36 = wa(W, ["36", "treinta"], D * 0.7)
    o = board(540, 640, "RÉCORD ANTERIOR", 0.8, col="#ffffff", w=1100, fs=96)
    o += board(540, 880, "ARGENTINA 2011", 0.7, col="#74acdf", w=1100, fs=100)
    if t >= t36:
        k = ease((t - t36) / 0.3)
        o += board(540, 1140, "36", 0.4 + 0.8 * k, col="#ffd60a", w=360, fs=150)
        o += (f'<line x1="420" y1="1150" x2="660" y2="1110" stroke="#ff3b1f" stroke-width="16" opacity="{ease((t - t36 - 0.6) / 0.3):.2f}"/>')
    o += player(540, 1720, 0.38, face="smile", mouth=m(a), **REF)
    return o


def s4(t, a, W, D):  # pregunta + "comenta" -> barra del estadio; bucle: imagen del gancho
    tc = wa(W, ["comenta"], D * 0.45)
    if t < tc:
        o = player(540, 1700, 0.4, face="smile", mouth=m(a), hands=((-150, 200), (170, -200)), **REF)
        o += redcard(540 + 170 * 0.4, 1700 - 200 * 0.4 - 45, 1.0, rot=10)
        o += (f'<text x="540" y="430" {FONT} font-size="84" fill="#ffffff" stroke="#111" stroke-width="10" '
              f'paint-order="stroke">¿CUÁNTAS ROJAS</text><text x="540" y="530" {FONT} font-size="84" fill="#ffffff" '
              f'stroke="#111" stroke-width="10" paint-order="stroke">HABRÍAS SACADO?</text>')
        return o
    o = HOOK_BG + hook_image(t, a)  # el último fotograma es el del gancho
    if t < D - 0.35:
        o += stadium_bar(t, tc, y=1000)
    return o


SCENES = [
    dict(bg=HOOK_BG, fn=s0),
    dict(bg=bg_stadium(night=False, seed=2026), fn=s1, h="Semifinal sub-20", sub="Brasil, noviembre de 2026"),
    dict(bg=bg_pitch(), fn=s2, h="¡Roja, roja y roja!"),
    dict(bg=bg_stadium(night=True, seed=2011), fn=s3, h="Récord batido"),
    dict(bg=bg_scoreboard("ROJAS", "RÉCORD", "+50", "36", "#e00000", "#74acdf", "BRASIL 2026 vs ARGENTINA 2011"), fn=s4),
]

META = dict(
    title="+50 expulsados en un solo partido",
    thumb="¡ROJA A TODOS!",
    description="Brasil, noviembre de 2026: en la ida de una semifinal sub-20 del campeonato de Minas Gerais "
                "(Uberlândia-Mamoré), un gol en el descuento acaba en una pelea entre los dos equipos y el árbitro expulsa "
                "a 43 jugadores, además de técnicos y directivos: más de 50 expulsados. El récord era de Argentina "
                "(Claypole-Victoriano Arenas, 2011): 36. Locuras del fútbol #41.\n"
                "Y comenta: sales en la grada de El Estadio de la Afición.\n"
                "#shorts #futbol #tarjetaroja #record #brasil #curiosidadesfutbol",
    tags=["récord de expulsados", "más tarjetas rojas en un partido", "Uberlândia Mamoré", "sub-20 Brasil",
          "Claypole Victoriano Arenas", "Locuras del fútbol", "curiosidades fútbol", "shorts fútbol"],
    pinned="¿Cuántas rojas habrías sacado tú? Esta noche, el estadio estrena césped. Y comenta: sales en la grada",
    related="Ya hay 4 aficionados en mi estadio",
    made_for_kids=False,
)

facts = [
    ("Uberlândia-Mamoré, ida de la semifinal de la Segunda División del Mineiro Sub-20 (1-11-2026): tras una pelea "
     "en el descuento, después del 3.er gol del Mamoré, hubo más de 50 expulsados (43 jugadores más técnicos/dirigentes)",
     "Band (53: 43 jugadores, 8 de comisiones técnicas y 2 dirigentes); Al Jazeera (5-11-2026: 51, 43 jugadores y 8 "
     "técnicos); O Tempo / Flashscore (51) (vía buscador, 26/12)",
     "verificado"),
    ("El récord anterior: 36 expulsados en Claypole-Victoriano Arenas (Primera D argentina, febrero de 2011)",
     "Guinness World Records ('Most red cards in a football match'); Al Jazeera (5-11-2026); TNT Sports",
     "verificado"),
]
