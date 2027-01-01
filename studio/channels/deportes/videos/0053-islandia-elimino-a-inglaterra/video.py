"""LOCURAS DEL FÚTBOL #53 — 330.000 habitantes y eliminó a Inglaterra (Islandia, Eurocopa 2016).

Islandia (unos 330.000 habitantes en 2016) jugó en Francia su primera Eurocopa (su primer gran torneo) y en octavos
eliminó a Inglaterra: Inglaterra 1-2 Islandia (Niza, 27-06-2016). Rooney marcó de penalti y Islandia remontó
en minutos (Ragnar Sigurdsson y Kolbeinn Sigthórsson). Uno de sus dos seleccionadores, Heimir Hallgrímsson
(junto a Lars Lagerbäck), era dentista y seguía pasando consulta. En cuartos perdió 5-2 con Francia.
Evitado en voz: minutos exactos, nombres de los goleadores y la cifra exacta de habitantes (se dice "330.000").

CRECIMIENTO.md §11/§15/§16: "330.000" enorme desde el fotograma 0, 5 frases, ~52 palabras, 18-23 s, primera
frase = título en voz. Protagonista grande (jugador ~45 % del ancho), dibujos propios con art.toon.
Ganchos (hookscore.py, calibrado en inglés: se decide a mano):
  1. "Trescientos treinta mil habitantes... y eliminó a Inglaterra."   <- ELEGIDO: cifra en la 1.ª palabra; bucle
     "...porque eran..." -> "trescientos treinta mil".
  2. "Un país más pequeño que Valencia echó a Inglaterra de la Euro."  (comparación, más larga)
  3. "¿Cómo echa un dentista a Inglaterra de una Eurocopa?"            (pregunta, cifra escondida)
Título + portada (title.py): "330.000 habitantes y eliminó a Inglaterra" (41 car.) + "¡LOS ECHÓ UN DENTISTA!"
(portada distinta del titular de la escena 1, "330.000 HABITANTES").
Cierre del canal (ESTADIO.md): barra 79/100, "FALTAN 21" con "¡Comenta y sales en la grada!".
"""
import math
from art import player, person, ball_svg, bg_stadium, bg_scoreboard, bg_room, confetti, toon
from core import ease, wt

SUBS, GOAL = 79, 100
TAG = "LOCURAS DEL FÚTBOL #53"

LINES = [
    "Trescientos treinta mil habitantes... y eliminó a Inglaterra.",
    "Islandia jugaba su primera Eurocopa, en Francia, en 2016.",
    "Uno de sus dos seleccionadores era dentista, y seguía pasando consulta.",
    "En octavos, Inglaterra marcó primero, pero Islandia remontó: dos a uno.",
    "¿Qué selección pequeña te sorprendió más? Comenta y sales en la grada... porque eran...",
]

FONT = 'font-family="DejaVu Sans" font-weight="bold" text-anchor="middle"'
# Camisetas genéricas sin escudos.
ISL = dict(skin="light", hair="short", haircol="#e0b04a", shirt="#1d4ed8", shirt2="#d62828", shorts="#1d4ed8",
           num="10", numcol="#ffffff")
ISL2 = dict(skin="light", hair="buzz", haircol="#8a5a2b", shirt="#1d4ed8", shirt2="#d62828", shorts="#1d4ed8",
            num="9", numcol="#ffffff")
ENG = dict(skin="light", hair="short", haircol="#3a2a1a", shirt="#f5f5f5", shorts="#0b1f4d", num="10", numcol="#0b1f4d")
DOC = dict(skin="light", hair="short", haircol="#c9a45c", shirt="#f4f7fb", pants="#2b3a55")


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
    """Cierre del canal: barra del estadio 79/100 + 'faltan 21' + '¡Comenta y sales en la grada!'."""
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


def snow(t, n=26, seed=53):
    """Copos que caen en bucle (Islandia, movimiento continuo)."""
    o = ''
    for i in range(n):
        x = (i * 211 + seed * 7) % 1080 + 18 * math.sin(t * 1.5 + i)
        y = ((i * 137) % 1920 + t * (60 + (i % 4) * 25)) % 1920
        o += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{4 + i % 4}" fill="#ffffff" opacity=".75"/>'
    return o


def island(x, y, s, t):
    """Isla de Islandia dibujada (silueta libre, no un mapa): degradado, glaciar, volcán con humo y olas."""
    sw = 4 * math.sin(t * 2)
    g = (f'<defs><linearGradient id="isl53" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7bd389"/>'
         f'<stop offset="1" stop-color="#2f8a3a"/></linearGradient><linearGradient id="sea53" x1="0" y1="0" x2="0" y2="1">'
         f'<stop offset="0" stop-color="#4cc9f0"/><stop offset="1" stop-color="#1b5e9a"/></linearGradient></defs>'
         f'<ellipse cx="0" cy="40" rx="330" ry="170" fill="url(#sea53)"/>'
         f'<path d="M-250 20 Q-260 -60 -180 -90 Q-120 -140 -40 -110 Q40 -150 120 -100 Q220 -110 250 -30 Q280 40 200 80 '
         f'Q100 120 0 100 Q-120 120 -200 90 Q-270 70 -250 20 Z" fill="url(#isl53)"/>'
         f'<path d="M-60 -60 Q0 -100 70 -60 Q20 -30 -60 -60 Z" fill="#ffffff" opacity=".9"/>'       # glaciar
         f'<path d="M110 20 l50 -80 l50 80 Z" fill="#6b4f3a"/><path d="M148 -56 l12 -8 l12 8 Z" fill="#ff7a00"/>'  # volcán
         f'<path d="M-300 130 q30 -14 60 0 t60 0 t60 0 M60 140 q30 -14 60 0 t60 0 t60 0" stroke="#ffffff" '
         f'stroke-width="6" fill="none" opacity=".7"/>')
    smoke = ''.join(f'<circle cx="{160 + 14 * math.sin(t * 2 + i):.0f}" cy="{-80 - i * 34 - (t * 30) % 34:.0f}" '
                    f'r="{16 + i * 5}" fill="#cfd4dc" opacity="{0.7 - i * 0.15:.2f}"/>' for i in range(4))
    return f'<g transform="translate({x},{y}) rotate({sw:.1f}) scale({s})">{toon(g)}{smoke}</g>'


def tooth(x, y, s, t):
    """Muela gigante con degradado, brillo y estrella (el seleccionador dentista)."""
    b = 10 * math.sin(t * 4)
    g = (f'<defs><linearGradient id="th53" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ffffff"/>'
         f'<stop offset="1" stop-color="#c9d6e3"/></linearGradient></defs>'
         f'<path d="M-120 -110 Q-130 -190 -60 -180 Q0 -160 60 -180 Q130 -190 120 -110 Q115 -20 80 60 Q60 140 30 140 '
         f'Q10 140 0 60 Q-10 140 -30 140 Q-60 140 -80 60 Q-115 -20 -120 -110 Z" fill="url(#th53)"/>'
         f'<ellipse cx="-55" cy="-120" rx="30" ry="16" fill="#ffffff" opacity=".9"/>'
         f'<path d="M-20 -60 Q0 -40 20 -60" stroke="#8aa0b6" stroke-width="6" fill="none"/>')
    star = (f'<polygon points="150,-170 162,-140 194,-140 168,-120 178,-90 150,-108 122,-90 132,-120 106,-140 138,-140" '
            f'fill="#ffd60a" opacity="{0.5 + 0.5 * abs(math.sin(t * 3)):.2f}"/>')
    return f'<g transform="translate({x},{y + b:.0f}) scale({s})">{toon(g)}{star}</g>'


def brush(x, y, s, t):
    """Cepillo de dientes gigante (mango con degradado y cerdas)."""
    r = 12 * math.sin(t * 6)
    g = (f'<defs><linearGradient id="br53" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#3ddc97"/>'
         f'<stop offset="1" stop-color="#138a5e"/></linearGradient></defs>'
         f'<rect x="-20" y="-40" width="40" height="300" rx="20" fill="url(#br53)"/>'
         f'<rect x="-36" y="-130" width="72" height="100" rx="14" fill="#1d4ed8"/>'
         + ''.join(f'<rect x="{-30 + i * 12}" y="-170" width="8" height="44" fill="#ffffff"/>' for i in range(6)))
    return f'<g transform="translate({x},{y}) rotate({r - 20:.1f}) scale({s})">{toon(g)}</g>'


def clap(t, x, y, ph=0.0):
    """'¡HU!' del aplauso vikingo, que late en bucle."""
    p = ((t + ph) % 0.9) / 0.9
    k = 0.7 + 0.5 * (1 - p)
    return (f'<g transform="translate({x},{y}) scale({k:.2f})" opacity="{0.4 + 0.6 * (1 - p):.2f}">'
            f'<text x="0" y="0" {FONT} font-size="110" fill="#ffffff" stroke="#1d4ed8" stroke-width="12" '
            f'paint-order="stroke">¡HU!</text></g>')


# Cifra en grande desde el fotograma 0 (en el fondo: sin fundido).
HOOK_TXT = (f'<text x="540" y="470" {FONT} font-size="205" fill="#ffd60a" stroke="#111" stroke-width="16" '
            f'paint-order="stroke">330.000</text><text x="540" y="600" {FONT} font-size="110" fill="#ffffff" stroke="#111" '
            f'stroke-width="10" paint-order="stroke">HABITANTES</text>')
HOOK_BG = bg_stadium(night=True, seed=53) + HOOK_TXT


def hook_image(t, a):
    o = snow(t)
    o += player(540, 1335 + 6 * math.sin(t * 5), 1.15, face="joy", mouth=m(a), hands=((-170, -190), (170, -190)),
                pose="celebrate", **ISL)
    return o


def s0(t, a, W, D):  # gancho: "330.000 HABITANTES" desde el fotograma 0
    o = hook_image(t, a)
    ti = wa(W, ["Inglaterra", "eliminó"], D * 0.6)
    if t >= ti:
        o += board(540, 780, "¡ELIMINÓ A INGLATERRA!", 0.3 + 0.55 * ease((t - ti) / 0.3), col="#3ddc97", w=1180, fs=92)
    return o


def s1(t, a, W, D):  # primera Eurocopa, Francia 2016
    o = snow(t, 18)
    o += island(300, 830, 0.8, t)
    o += player(760, 1350 + 5 * math.sin(t * 4), 1.1, face="smile", mouth=m(a), hands=((-170, -120), (170, 200)), **ISL2)
    tp = wa(W, ["primera", "Eurocopa"], D * 0.3)
    if t >= tp:
        o += board(540, 540, "1.ª EUROCOPA", 0.3 + 0.55 * ease((t - tp) / 0.3), col="#ffd60a", w=900, fs=100)
    tf = wa(W, ["2016", "Francia"], D * 0.7)
    if t >= tf:
        o += (f'<text x="300" y="1090" {FONT} font-size="80" fill="#ffffff" stroke="#111" stroke-width="9" '
              f'paint-order="stroke">FRANCIA 2016</text>')
    return o


def s2(t, a, W, D):  # el seleccionador dentista
    o = tooth(780, 860, 1.0, t)
    o += person(360, 1350, 1.1, face="smile", mouth=m(a), hands=((-150, 240), (210, -60)), **DOC)
    # bata: cruz azul en el pecho y bolsillo con boli
    o += (f'<g transform="translate(360,1350) scale(1.1)"><rect x="40" y="40" width="50" height="40" rx="6" fill="#dfe7f1"/>'
          f'<rect x="58" y="22" width="8" height="40" fill="#1d4ed8"/><path d="M-60 40 h30 M-45 25 v30" stroke="#1d4ed8" '
          f'stroke-width="9"/></g>')
    o += brush(590, 1200, 0.7, t)
    td = wa(W, ["dentista"], D * 0.45)
    if t >= td:
        o += board(540, 500, "¡ERA DENTISTA!", 0.3 + 0.55 * ease((t - td) / 0.3), col="#4cc9f0", w=980, fs=116)
    return o


def s3(t, a, W, D):  # Inglaterra 1-2 Islandia, remontada
    tr = wa(W, ["remontó"], D * 0.55)
    o = ''
    if t >= tr:
        o += clap(t, 250, 700) + clap(t, 830, 700, 0.45)
    o += player(300, 1470 + 6 * math.sin(t * 5), 0.95, face="joy" if t >= tr else "shock", mouth=m(a),
                pose="celebrate" if t >= tr else "stand", **ISL)
    o += player(800, 1470, 0.95, face="sad" if t >= tr else "joy", flip=True,
                pose="sad" if t >= tr else "celebrate", **ENG)
    o += toon(ball_svg(550, 1700 - 60 * abs(math.sin(t * 4)), 70, rot=t * 90))
    if t >= tr:
        o += confetti(seed=531)
        o += board(540, 1020, "¡REMONTADA!", 0.3 + 0.5 * ease((t - tr) / 0.3), col="#3ddc97", w=900, fs=110)
    return o


def s4(t, a, W, D):  # pregunta + "comenta" -> barra del estadio; bucle: imagen del gancho
    tc = wa(W, ["Comenta", "comenta"], D * 0.45)
    if t < tc:
        o = snow(t)
        o += island(540, 900, 0.65, t)
        o += player(540, 1400, 1.0, face="smile", mouth=m(a), hands=((-150, 240), (170, -200)), **ISL2)
        o += (f'<text x="540" y="430" {FONT} font-size="72" fill="#ffffff" stroke="#111" stroke-width="10" '
              f'paint-order="stroke">¿QUÉ SELECCIÓN</text><text x="540" y="530" {FONT} font-size="72" fill="#ffffff" '
              f'stroke="#111" stroke-width="10" paint-order="stroke">PEQUEÑA TE SORPRENDIÓ?</text>')
        return o
    o = HOOK_BG + hook_image(t, a)  # el último fotograma es el del gancho
    if t < D - 0.35:
        o += stadium_bar(t, tc, y=980)
    return o


SCENES = [
    dict(bg=HOOK_BG, fn=s0),
    dict(bg=bg_stadium(night=False, seed=2016), fn=s1, h="Islandia"),
    dict(bg=bg_room(wall="#dff3f7", floor="#b8c7d6"), fn=s2, h="El seleccionador"),
    dict(bg=bg_scoreboard("INGLATERRA", "ISLANDIA", "1", "2", "#f5f5f5", "#1d4ed8", note="OCTAVOS · 27-6-2016"), fn=s3),
    dict(bg=bg_stadium(night=True, seed=79), fn=s4),
]

META = dict(
    title="330.000 habitantes y eliminó a Inglaterra",
    thumb="¡LOS ECHÓ UN DENTISTA!",
    description="Islandia, con unos 330.000 habitantes, jugó en 2016 su primera Eurocopa y en octavos eliminó a "
                "Inglaterra: 1-2 en Niza, remontando el penalti de Rooney. Uno de sus dos seleccionadores, Heimir "
                "Hallgrímsson, era dentista. Locuras del fútbol #53.\n"
                "Y comenta: sales en la grada del Estadio Santiago.\n"
                "#shorts #futbol #islandia #eurocopa #curiosidadesfutbol",
    tags=["Islandia", "Islandia Inglaterra", "Eurocopa 2016", "Inglaterra 1-2 Islandia", "seleccionador dentista",
          "selección pequeña", "Locuras del fútbol", "curiosidades fútbol", "shorts fútbol"],
    pinned="¿Qué selección pequeña te sorprendió más? Esta noche, el episodio 5 del estadio: ya tiene escudo",
    related="Mi equipo ya tiene camiseta (74/100)",
    made_for_kids=False,
)

facts = [
    ("Islandia tenía unos 330.000 habitantes en 2016 y la Eurocopa 2016 (Francia) fue su primer gran torneo",
     "Statistics Iceland / Hagstofa (población 1-1-2016: ~332.500); UEFA.com ('Iceland: the story of EURO 2016's "
     "smallest nation'); BBC Sport",
     "verificado"),
    ("Octavos de la Euro 2016, Niza, 27-06-2016: Inglaterra 1-2 Islandia; Rooney (penalti) adelantó a Inglaterra y "
     "Ragnar Sigurdsson y Kolbeinn Sigthórsson remontaron",
     "UEFA.com (ficha del partido); BBC Sport ('England 1-2 Iceland'); The Guardian",
     "verificado"),
    ("Heimir Hallgrímsson, coseleccionador con Lars Lagerbäck, era dentista y seguía pasando consulta en Vestmannaeyjar",
     "The Guardian ('Iceland's part-time dentist manager'); ESPN; BBC Sport",
     "verificado"),
]
