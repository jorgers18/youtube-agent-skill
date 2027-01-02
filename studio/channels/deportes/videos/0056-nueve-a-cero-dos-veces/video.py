"""LOCURAS DEL FÚTBOL #56 — 9-0 en la Premier... y le pasó dos veces (Southampton, 2019 y 2021).

El Southampton perdió 0-9 en casa con el Leicester (St Mary's, 25-10-2019), la mayor victoria a domicilio de la
historia de la Premier, y 9-0 en Old Trafford con el Manchester United (02-02-2021), acabando con nueve jugadores.
9-0 es la goleada récord de la Premier (Man Utd-Ipswich 1995, igualada después también por Liverpool-Bournemouth
2022) y el Southampton es el único equipo que la ha sufrido dos veces.
Evitado en voz: goleadores, minutos de las expulsiones y el Liverpool-Bournemouth.

CRECIMIENTO.md §11/§15/§16: "9-0" enorme desde el fotograma 0, 5 frases, ~58 palabras, 19-24 s, primera frase =
título en voz. Protagonista grande (portero ~45 % del ancho), portería y tarjetas propias con art.toon.
Ganchos (hookscore.py, calibrado en inglés: se decide a mano):
  1. "Nueve a cero en la Premier... y le pasó dos veces al mismo equipo."  <- ELEGIDO: cifra en la 1.ª palabra;
     bucle "...porque fue..." -> "nueve a cero".
  2. "El peor récord de la Premier lo tiene un equipo... repetido."        (sin cifra, más vago)
  3. "¿Cómo se pierde nueve a cero dos veces?"                            (pregunta, cifra al final)
Título + portada (title.py): "9-0 en la Premier... y le pasó dos veces" (40 car.) + "¡OTRA VEZ NO!"
(portada distinta del titular de la escena 1, "9-0 EN LA PREMIER").
Cierre del canal (ESTADIO.md): barra 80/100, "FALTAN 20" con "¡Comenta y sales en la grada!".
"""
import math
from art import player, ball_svg, bg_stadium, bg_scoreboard, confetti, toon
from core import ease, wt

SUBS, GOAL = 80, 100
TAG = "LOCURAS DEL FÚTBOL #56"

LINES = [
    "Nueve a cero en la Premier... y le pasó dos veces al mismo equipo.",
    "En 2019, el Southampton perdió nueve a cero en su propio estadio, contra el Leicester.",
    "Era la mayor victoria a domicilio de la historia de la Premier.",
    "En 2021, otra vez: nueve a cero en Old Trafford, y acabó con nueve jugadores.",
    "¿Cuál es la peor goleada que has visto? Comenta y sales en la grada... porque fue...",
]

FONT = 'font-family="DejaVu Sans" font-weight="bold" text-anchor="middle"'
# Camisetas genéricas sin escudos.
SOU = dict(skin="light", hair="short", haircol="#3a2a1a", shirt="#d62828", shirt2="#ffffff", stripes=True,
           shorts="#111111", num="1", numcol="#111111")
SOU2 = dict(skin="tan", hair="curly", haircol="#1a1a1a", shirt="#d62828", shirt2="#ffffff", stripes=True,
            shorts="#111111", num="8", numcol="#111111")
LEI = dict(skin="light", hair="buzz", haircol="#8a5a2b", shirt="#1d4ed8", shorts="#ffffff", num="9", numcol="#ffffff")
MUN = dict(skin="brown", hair="short", haircol="#111111", shirt="#c8102e", shorts="#ffffff", num="18", numcol="#ffffff")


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


def stadium_bar(t, t0, y=800):
    """Cierre del canal: barra del estadio 80/100 + 'faltan 20' + '¡Comenta y sales en la grada!'."""
    k = ease((t - t0) / 0.35)
    fw = 884 * (SUBS / GOAL) * ease((t - t0) / 0.8)
    return (f'<g transform="translate(540,{y}) scale({0.4 + 0.6 * k:.2f}) translate(-540,{-y})">'
            f'<rect x="60" y="{y - 150}" width="960" height="470" rx="34" fill="#0d0f16" stroke="#3ddc97" stroke-width="10"/>'
            f'<text x="540" y="{y - 80}" {FONT} font-size="44" fill="#ffffff">ESTADIO SANTIAGO</text>'
            f'<rect x="90" y="{y - 40}" width="900" height="90" rx="45" fill="#1a1d2b" stroke="#ffffff" stroke-width="6"/>'
            f'<rect x="98" y="{y - 32}" width="{fw:.0f}" height="74" rx="37" fill="#3ddc97"/>'
            f'<text x="540" y="{y + 24}" {FONT} font-size="50" fill="#ffffff" stroke="#111" stroke-width="3" paint-order="stroke">'
            f'{SUBS} / {GOAL}</text>'
            f'<text x="540" y="{y + 110}" {FONT} font-size="40" fill="#ffffff">FALTAN {GOAL - SUBS} PARA LAS PORTERÍAS</text>'
            f'<text x="540" y="{y + 200}" {FONT} font-size="64" fill="#ffd60a">¡COMENTA Y SALES</text>'
            f'<text x="540" y="{y + 282}" {FONT} font-size="64" fill="#ffd60a">EN LA GRADA!</text></g>')


def rain(t, n=20, seed=56):
    """Gotas de lluvia en bucle (noche triste, movimiento continuo)."""
    o = ''
    for i in range(n):
        x = (i * 173 + seed * 9) % 1080
        y = ((i * 131) % 1920 + t * (700 + (i % 3) * 150)) % 1920
        o += f'<line x1="{x}" y1="{y:.0f}" x2="{x - 8}" y2="{y + 40:.0f}" stroke="#bcd7ff" stroke-width="4" opacity=".55"/>'
    return o


def net(x, y, s, t, n=9):
    """Portería con red (degradado en postes, malla, brillo) llena de balones que rebotan."""
    g = (f'<defs><linearGradient id="pst56" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#ffffff"/>'
         f'<stop offset="1" stop-color="#b8c2cc"/></linearGradient></defs>'
         f'<rect x="-300" y="-200" width="600" height="240" fill="#ffffff" opacity=".12"/>'
         + ''.join(f'<line x1="{-300 + i * 40}" y1="-200" x2="{-300 + i * 40}" y2="40" stroke="#e8eef5" stroke-width="2" opacity=".7"/>'
                   for i in range(16))
         + ''.join(f'<line x1="-300" y1="{-200 + j * 40}" x2="300" y2="{-200 + j * 40}" stroke="#e8eef5" stroke-width="2" opacity=".7"/>'
                   for j in range(7))
         + f'<rect x="-320" y="-220" width="640" height="24" rx="8" fill="url(#pst56)"/>'
         f'<rect x="-320" y="-220" width="24" height="270" rx="8" fill="url(#pst56)"/>'
         f'<rect x="296" y="-220" width="24" height="270" rx="8" fill="url(#pst56)"/>'
         f'<rect x="-316" y="-216" width="632" height="6" fill="#ffffff" opacity=".8"/>')
    balls = ''.join(ball_svg(-240 + (i % 5) * 120, -10 - (i // 5) * 80 - 8 * abs(math.sin(t * 4 + i)), 34, rot=t * 60 + i * 40)
                    for i in range(n))
    return f'<g transform="translate({x},{y}) scale({s})">{toon(g + balls)}</g>'


def badge(x, y, s, t, txt1, txt2):
    """Medalla de 'récord' (degradado dorado, cinta, brillo y destello)."""
    r = 6 * math.sin(t * 3)
    g = (f'<defs><radialGradient id="med56" cx=".35" cy=".3"><stop offset="0" stop-color="#fff2a8"/>'
         f'<stop offset=".6" stop-color="#f4b400"/><stop offset="1" stop-color="#a86f00"/></radialGradient></defs>'
         f'<path d="M-90 -260 L-20 -120 L20 -120 L90 -260 L40 -260 L0 -180 L-40 -260 Z" fill="#1d4ed8"/>'
         f'<circle cx="0" cy="0" r="140" fill="url(#med56)"/><circle cx="0" cy="0" r="112" fill="none" stroke="#a86f00" stroke-width="8"/>'
         f'<text x="0" y="-10" {FONT} font-size="44" fill="#5a3a00">{txt1}</text>'
         f'<text x="0" y="40" {FONT} font-size="27" fill="#5a3a00">{txt2}</text>'
         f'<ellipse cx="-50" cy="-70" rx="34" ry="16" fill="#ffffff" opacity=".6"/>')
    spark = (f'<polygon points="130,-140 140,-116 166,-116 145,-100 153,-76 130,-90 107,-76 115,-100 94,-116 120,-116" '
             f'fill="#ffffff" opacity="{0.4 + 0.6 * abs(math.sin(t * 3)):.2f}"/>')
    return f'<g transform="translate({x},{y}) rotate({r:.1f}) scale({s})">{toon(g)}{spark}</g>'


def redcard(x, y, s, t, ph=0.0):
    """Tarjeta roja (degradado, brillo y borde) que se balancea."""
    r = 10 * math.sin(t * 4 + ph)
    g = (f'<defs><linearGradient id="rc56" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ff5a5a"/>'
         f'<stop offset="1" stop-color="#a30f0f"/></linearGradient></defs>'
         f'<rect x="-70" y="-100" width="140" height="200" rx="14" fill="url(#rc56)"/>'
         f'<rect x="-58" y="-88" width="40" height="120" rx="10" fill="#ffffff" opacity=".3"/>')
    return f'<g transform="translate({x},{y}) rotate({r:.1f}) scale({s})">{toon(g)}</g>'


# Cifra en grande desde el fotograma 0 (en el fondo: sin fundido).
HOOK_TXT = (f'<text x="540" y="500" {FONT} font-size="260" fill="#ffd60a" stroke="#111" stroke-width="18" '
            f'paint-order="stroke">9-0</text><text x="540" y="620" {FONT} font-size="100" fill="#ffffff" stroke="#111" '
            f'stroke-width="10" paint-order="stroke">EN LA PREMIER</text>')
HOOK_BG = bg_stadium(night=True, seed=56) + HOOK_TXT


def hook_image(t, a):
    o = rain(t)
    o += player(540, 1335 + 4 * math.sin(t * 3), 1.15, face="sad", mouth=m(a), pose="sad", **SOU)
    return o


def s0(t, a, W, D):  # gancho: "9-0 EN LA PREMIER" desde el fotograma 0
    o = hook_image(t, a)
    ti = wa(W, ["dos", "veces"], D * 0.6)
    if t >= ti:
        o += board(540, 790, "¡DOS VECES!", 0.3 + 0.55 * ease((t - ti) / 0.3), col="#ff5a5a", w=860, fs=116)
    return o


def s1(t, a, W, D):  # 2019, en casa, contra el Leicester
    tn = wa(W, ["nueve"], D * 0.45)
    n = min(9, int(max(0.0, t - tn) / 0.18) + (1 if t >= tn else 0))
    o = net(540, 640, 0.95, t, n)
    o += player(300, 1500 + 4 * math.sin(t * 3), 1.0, face="shock" if t >= tn else "sad", mouth=m(a), pose="stand", **SOU)
    o += player(810, 1500 + 6 * math.sin(t * 5), 0.95, face="joy", flip=True, pose="celebrate", **LEI)
    tc = wa(W, ["estadio", "propio"], D * 0.7)
    if t >= tc:
        o += board(540, 1760, "¡EN SU CASA!", 0.3 + 0.5 * ease((t - tc) / 0.3), col="#ffd60a", w=800, fs=90)
    return o


def s2(t, a, W, D):  # mayor victoria a domicilio de la Premier
    o = badge(540, 780, 1.15, t, "RÉCORD", "A DOMICILIO")
    o += player(540, 1440 + 6 * math.sin(t * 5), 1.15, face="joy", mouth=m(a), hands=((-170, -190), (170, -190)),
                pose="celebrate", **LEI)
    tr = wa(W, ["historia", "Premier"], D * 0.6)
    if t >= tr:
        o += confetti(seed=562)
    return o


def s3(t, a, W, D):  # 2021, Old Trafford, otra vez 9-0 y con nueve
    tv = wa(W, ["vez"], D * 0.2)
    tj = wa(W, ["jugadores", "acabó"], D * 0.75)
    o = ''
    if t >= tv:
        o += board(540, 540, "¡OTRA VEZ!", 0.3 + 0.55 * ease((t - tv) / 0.3), col="#ff5a5a", w=800, fs=110)
    o += player(300, 1480 + 4 * math.sin(t * 3), 1.0, face="sad", mouth=m(a), pose="sad", **SOU2)
    o += player(800, 1480 + 6 * math.sin(t * 5), 0.95, face="joy", flip=True, pose="celebrate", **MUN)
    if t >= tj:
        k = 0.4 + 0.6 * ease((t - tj) / 0.3)
        o += redcard(170, 900, 0.8 * k, t) + redcard(330, 920, 0.8 * k, t, 1.3)
        o += (f'<text x="250" y="1090" {FONT} font-size="66" fill="#ffffff" stroke="#111" stroke-width="9" '
              f'paint-order="stroke">CON 9</text>')
    return o


def s4(t, a, W, D):  # pregunta + "comenta" -> barra del estadio; bucle: imagen del gancho
    tc = wa(W, ["Comenta", "comenta"], D * 0.45)
    if t < tc:
        o = rain(t)
        o += net(540, 960, 0.8, t, 9)
        o += player(540, 1440, 1.05, face="shock", mouth=m(a), hands=((-150, 240), (170, -200)), **SOU)
        o += (f'<text x="540" y="430" {FONT} font-size="72" fill="#ffffff" stroke="#111" stroke-width="10" '
              f'paint-order="stroke">¿LA PEOR GOLEADA</text><text x="540" y="530" {FONT} font-size="72" fill="#ffffff" '
              f'stroke="#111" stroke-width="10" paint-order="stroke">QUE HAS VISTO?</text>')
        return o
    o = HOOK_BG + hook_image(t, a)  # el último fotograma es el del gancho
    if t < D - 0.35:
        o += stadium_bar(t, tc, y=980)
    return o


SCENES = [
    dict(bg=HOOK_BG, fn=s0),
    dict(bg=bg_scoreboard("SOUTHAMPTON", "LEICESTER", "0", "9", "#d62828", "#1d4ed8", note="25-10-2019"), fn=s1),
    dict(bg=bg_stadium(night=False, seed=2019), fn=s2),
    dict(bg=bg_scoreboard("MAN UTD", "SOUTHAMPTON", "9", "0", "#c8102e", "#d62828", note="OLD TRAFFORD · 2-2-2021"), fn=s3),
    dict(bg=bg_stadium(night=True, seed=80), fn=s4),
]

META = dict(
    title="9-0 en la Premier... y le pasó dos veces",
    thumb="¡OTRA VEZ NO!",
    description="El 9-0 es la mayor goleada de la historia de la Premier League, y el Southampton la ha sufrido dos "
                "veces: 0-9 en casa contra el Leicester (25-10-2019), la mayor victoria a domicilio de la Premier, y "
                "9-0 en Old Trafford contra el Manchester United (2-2-2021), acabando con nueve. Locuras del fútbol #56.\n"
                "Y comenta: sales en la grada del Estadio Santiago.\n"
                "#shorts #futbol #premierleague #southampton #curiosidadesfutbol",
    tags=["Southampton", "Southampton 0-9 Leicester", "Manchester United 9-0 Southampton", "9-0 Premier League",
          "peor goleada", "récord Premier", "Locuras del fútbol", "curiosidades fútbol", "shorts fútbol"],
    pinned="¿Cuál es la peor goleada que has visto? Vota la mascota en el episodio 5: A lobo, B dragón, C toro, D gato",
    related="Mi estadio ya tiene escudo (79/100)",
    made_for_kids=False,
)

facts = [
    ("Southampton 0-9 Leicester en St Mary's (25-10-2019): mayor victoria a domicilio de la historia de la Premier e "
     "igualaba la mayor goleada (Man Utd 9-0 Ipswich, 1995)",
     "premierleague.com (ficha 59110); ESPN ('9 amazing things record Premier League win'); The National",
     "verificado"),
    ("Manchester United 9-0 Southampton en Old Trafford (02-02-2021); el Southampton acabó con nueve (dos expulsados)",
     "Sky Sports (crónica 429051); Sports Illustrated ('Man United hangs 9 on 9-man Southampton'); CBS Sports; "
     "FourFourTwo",
     "verificado"),
    ("El Southampton es el único equipo que ha perdido 9-0 dos veces en la Premier",
     "CBS Sports; Goal ('Manchester United equal record Premier League win'); Yahoo Sports",
     "verificado"),
]
