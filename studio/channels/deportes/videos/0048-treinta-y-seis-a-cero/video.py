"""LOCURAS DEL FÚTBOL #48 — Arbroath 36-0 Bon Accord... y ese mismo día, Dundee Harp 35-0 Aberdeen Rovers.

Copa de Escocia 1885-86, 1.ª ronda, 12-09-1885: Arbroath 36-0 Bon Accord (Gayfield Park); John Petrie marca 13; el
árbitro anuló además varios goles (siete, según su propio relato). Es el mayor resultado del fútbol británico de
primera categoría, aún vigente. El mismo día, misma ronda: Dundee Harp 35-0 Aberdeen Rovers.
Evitado en voz: que Bon Accord fuera invitado "por error" o jugara sin botas (leyenda), los 37 del árbitro del Harp,
"récord mundial" (Guinness no lo homologa como tal; el 149-0 de Madagascar ya salió en 0011).

CRECIMIENTO.md §11 (cifra absurda, línea "149-0"): "36-0" enorme desde el fotograma 0, 5 frases, ~60 palabras,
19-23 s, primera frase = título en voz.
Ganchos (hookscore.py, calibrado en inglés: se decide a mano):
  1. "Treinta y seis a cero... y ese mismo día hubo otro treinta y cinco a cero."  <- ELEGIDO: doble cifra, giro
  2. "Trece goles de un solo jugador en un partido de Copa."                        (cifra menor)
  3. "¿Cuál es la mayor goleada de la historia de Escocia?"                         (pregunta, sin cifra)
Título + portada (title.py): "36-0... y ese mismo día hubo otro 35-0" (38 car.) + "¡DOS PALIZAS EN UN DÍA!".
Cierre del canal (ESTADIO.md): barra 72/100, "FALTAN 28" (porterías) con "¡Comenta y sales en la grada!".
"""
import math
from art import player, ball_svg, bg_stadium, bg_pitch, bg_scoreboard, confetti
from core import ease, wt

SUBS, GOAL = 72, 100  # suscriptores y siguiente meta (porterías y banquillos)
TAG = "LOCURAS DEL FÚTBOL #48"

LINES = [
    "Treinta y seis a cero... y ese mismo día hubo otro treinta y cinco a cero.",
    "Escocia, mil ochocientos ochenta y cinco: el Arbroath le mete treinta y seis goles al Bon Accord en la Copa.",
    "Su delantero, John Petrie, marcó trece, y el árbitro todavía anuló varios goles más.",
    "Y ese mismo día, en la misma ronda, el Dundee Harp ganaba treinta y cinco a cero.",
    "¿Cuál es la goleada más loca que has visto? Comenta y sales en la grada... porque acabó...",
]

FONT = 'font-family="DejaVu Sans" font-weight="bold" text-anchor="middle"'
# Camisetas genéricas sin escudos.
ARB = dict(skin="light", hair="short", haircol="#6b4226", shirt="#7f1d1d", shorts="#ffffff", num="9", numcol="#ffffff")
BON = dict(skin="light", hair="buzz", haircol="#2b1d14", shirt="#ffffff", shorts="#111111", num="1", numcol="#111111")
HAR = dict(skin="light", hair="short", haircol="#111111", shirt="#16a34a", shorts="#ffffff", num="10", numcol="#ffffff")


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
    """Cierre del canal: barra del estadio 72/100 + 'faltan 28' + '¡Comenta y sales en la grada!'."""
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


# Cifra en grande desde el fotograma 0 (en el fondo: sin fundido).
HOOK_TXT = (f'<text x="540" y="600" {FONT} font-size="300" fill="#ffd60a" stroke="#111" stroke-width="16" '
            f'paint-order="stroke">36-0</text>')
HOOK_BG = bg_stadium(night=True, seed=48) + HOOK_TXT


def hook_image(t, a):
    return player(540, 1690 + 4 * math.sin(t * 5), 0.42, face="joy", mouth=m(a), hands=((-170, -180), (170, -180)),
                  pose="celebrate", **ARB)


def counter(x, y, n, col="#ffd60a", s=1.0, w=400):
    return (f'<g transform="translate({x},{y}) scale({s:.2f})"><rect x="-{w // 2}" y="-110" width="{w}" height="200" rx="26" '
            f'fill="#0d0f16" stroke="{col}" stroke-width="10"/><text x="0" y="50" {FONT} font-size="150" fill="{col}">'
            f'{n}</text></g>')


def s0(t, a, W, D):  # gancho: "36-0" desde el fotograma 0; luego "Y OTRO 35-0"
    o = hook_image(t, a)
    tm = wa(W, ["otro"], D * 0.6)
    if t >= tm:
        o += board(540, 900, "¡Y OTRO 35-0!", 0.3 + 0.5 * ease((t - tm) / 0.3), col="#3ddc97", w=1000, fs=110)
    return o


def s1(t, a, W, D):  # Escocia 1885, Arbroath 36 a Bon Accord; contador de goles
    o = board(540, 640, "ESCOCIA, 1885", 0.75, col="#ffffff", w=1100, fs=120)
    n = min(36, int(36 * min(1.0, t / (D * 0.85))))
    o += counter(540, 900, n, s=1.0)
    phase = (t * 1.6) % 1.0
    o += ball_svg(300 + 520 * phase, 1500 - 120 * math.sin(phase * math.pi), 28, rot=t * 600)
    o += player(260, 1700, 0.34, face="joy", mouth=m(a), **ARB)
    o += player(860, 1700, 0.34, face="shock" if phase > 0.7 else "sad", flip=True, tilt=-15 if phase > 0.7 else 0,
                hands=((-180, -120), (180, -240)), **BON)
    return o


def s2(t, a, W, D):  # Petrie 13; goles anulados
    o = board(540, 560, "PETRIE: 13 GOLES", 0.75, col="#ffd60a", w=1200, fs=110)
    o += player(380, 1680, 0.4, face="joy", mouth=m(a), pose="celebrate", **ARB)
    ta = wa(W, ["anuló", "anulo"], D * 0.65)
    if t >= ta:
        o += board(540, 1340, "¡Y MÁS ANULADOS!", 0.3 + 0.35 * ease((t - ta) / 0.3), col="#e63946", w=1150, fs=96)
        o += player(800, 1700, 0.34, face="shock", flip=True, hands=((-170, -260), (170, -60)),
                    skin="light", hair="buzz", haircol="#888888", shirt="#111111", shorts="#111111", num="", numcol="#111")
    return o


def s3(t, a, W, D):  # mismo día, Dundee Harp 35-0
    o = board(540, 920, "EL MISMO DÍA", 0.7, col="#ffffff", w=1000, fs=120)
    o += counter(540, 1180, "35-0", col="#3ddc97", s=1.0, w=640)
    o += player(540, 1700, 0.42, face="joy", mouth=m(a), pose="celebrate", **HAR)
    o += confetti(seed=48)
    return o


def s4(t, a, W, D):  # pregunta + "comenta" -> barra del estadio; bucle: imagen del gancho
    tc = wa(W, ["comenta"], D * 0.45)
    if t < tc:
        o = player(540, 1700, 0.4, face="smile", mouth=m(a), hands=((-150, 240), (170, -200)), **ARB)
        o += (f'<text x="540" y="430" {FONT} font-size="80" fill="#ffffff" stroke="#111" stroke-width="10" '
              f'paint-order="stroke">¿LA GOLEADA MÁS</text><text x="540" y="530" {FONT} font-size="80" fill="#ffffff" '
              f'stroke="#111" stroke-width="10" paint-order="stroke">LOCA QUE HAS VISTO?</text>')
        return o
    o = HOOK_BG + hook_image(t, a)  # el último fotograma es el del gancho
    if t < D - 0.35:
        o += stadium_bar(t, tc, y=980)
    return o


SCENES = [
    dict(bg=HOOK_BG, fn=s0),
    dict(bg=bg_stadium(night=False, seed=1885), fn=s1, h="Copa de Escocia", sub="12 de septiembre de 1885"),
    dict(bg=bg_scoreboard("ARBROATH", "BON ACCORD", "36", "0", "#7f1d1d", "#ffffff", "FINAL"), fn=s2),
    dict(bg=bg_stadium(night=False, seed=35), fn=s3, h="Dundee Harp", sub="contra el Aberdeen Rovers"),
    dict(bg=bg_stadium(night=True, seed=72), fn=s4),
]

META = dict(
    title="36-0... y ese mismo día hubo otro 35-0",
    thumb="¡DOS PALIZAS EN UN DÍA!",
    description="12 de septiembre de 1885, primera ronda de la Copa de Escocia: el Arbroath gana 36-0 al Bon Accord, "
                "con 13 goles de John Petrie y varios más anulados por el árbitro. Sigue siendo el mayor resultado del "
                "fútbol británico de primera categoría. Y ese mismo día, en la misma ronda, el Dundee Harp ganó 35-0 al "
                "Aberdeen Rovers. Locuras del fútbol #48.\n"
                "Y comenta: sales en la grada del Estadio Santiago.\n"
                "#shorts #futbol #goleada #arbroath #curiosidadesfutbol",
    tags=["Arbroath 36-0", "Bon Accord", "mayor goleada", "goleada histórica", "Copa de Escocia", "Dundee Harp",
          "John Petrie", "Locuras del fútbol", "curiosidades fútbol", "shorts fútbol"],
    pinned="¿Cuál es la goleada más loca que has visto? Mañana, episodio 4 del estadio: "
           "¡vota A azul, B rojo, C verde, D negro!",
    related="Mi estadio ya tiene nombre (71/100)",
    made_for_kids=False,
)

facts = [
    ("Arbroath 36-0 Bon Accord (Copa de Escocia, 1.ª ronda, 12-09-1885, Gayfield Park); John Petrie marca 13; el "
     "árbitro anuló además varios goles; mayor resultado del fútbol británico de primera categoría",
     "Arbroath FC (arbroathfc.co.uk/36-0); The Courier ('Arbroath FC marks 130th anniversary of famous 36-0 win'); "
     "Guinness WR 64291 ('Most goals by a team in one match'); These Football Times (vía buscador, 29/12)",
     "verificado"),
    ("El mismo día y en la misma ronda, Dundee Harp 35-0 Aberdeen Rovers",
     "These Football Times ('The day a 36-0 win (probably) wasn't the biggest scoreline of the day'); The Courier "
     "('The Scottish Cup scoring duel which made Arbroath FC world famous') (vía buscador, 29/12)",
     "verificado"),
]
