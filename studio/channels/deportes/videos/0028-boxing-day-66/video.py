"""LOCURAS DEL FÚTBOL #28 — Boxing Day 1963: 66 goles en 10 partidos de la Primera inglesa en un solo día.

Hecho histórico cerrado (tema del momento: Navidad). 26-12-1963, First Division inglesa, 10 partidos, 66 goles (récord
de un día). Fulham 10-1 Ipswich Town (récord de liga del Fulham y peor derrota del Ipswich); West Ham 2-8 Blackburn
Rovers (en Upton Park); Burnley 6-1 Manchester United. Dos días después (28-12-1963) se jugó la vuelta y el United
ganó 5-1 al Burnley en Old Trafford.
Evitado en voz y pantalla: número de hat-tricks (6 o 7 según fuente), expulsados, goleadores, el resto de marcadores
y la vuelta Ipswich-Fulham (fecha sin confirmar).
Fonética en LINES: "Fúlam", "Ípsuich", "Uest Jam", "Blákburn", "Bérnli", "Mánchester Iunáited" / "Iunáited";
en pantalla, nombres originales.

CRECIMIENTO.md (tanda 20/12/2026). yt-dlp (20/12): "locuras del fútbol" rinde con locuras concretas y recopilables
(Balotelli 375k, Edmundo 229k); se elige una locura con cifras y en fechas navideñas (tema del momento).
Ganchos (hookscore.py, puntuador calibrado en inglés: todo sale WEAK, se decide a mano):
  1. "¡Sesenta y seis goles en un solo día!"          34  (número imposible)  <- ELEGIDO: promesa entera en 8 palabras,
     se entiende sin saber nada de fútbol inglés y el bucle cierra con "Porque aquel día hubo...".
  2. "Diez partidos el mismo día: sesenta y seis goles." 34
  3. "¿Un diez a uno y un dos a ocho la misma tarde?"  47  (pregunta; nota más alta pero pide saber de qué partidos)
Bucle: la última frase acaba en "Porque aquel día hubo..." y el vídeo vuelve a "¡Sesenta y seis goles en un solo día!";
la escena final repite la imagen del gancho (cartel 66 + lluvia de balones).
Título + portada (title.py, 100/100): "Boxing Day 1963: 66 goles en UN solo día" + "#28 LOCURA NAVIDEÑA".
"""
import math
import random
from art import player, ball_svg, bg_stadium, bg_pitch, bg_scoreboard
from core import ease, wt

TAG = "LOCURAS DEL FÚTBOL #28"

LINES = [
    "¡Sesenta y seis goles en un solo día!",
    "Inglaterra, veintiséis de diciembre de mil novecientos sesenta y tres: diez partidos de Primera.",
    "El Fúlam le mete diez a uno al Ípsuich.",
    "El Blákburn gana ocho a dos en casa del Uest Jam... y el Bérnli, seis a uno al Mánchester Iunáited.",
    "Y lo más loco: dos días después, el Iunáited se la devolvió... ¡cinco a uno!",
    "¿Cuál es la mayor goleada que has visto? Comenta y sígueme. Porque aquel día hubo...",
]

FONT = 'font-family="DejaVu Sans" font-weight="bold" text-anchor="middle"'
# Camisetas genéricas sin escudos (colores aproximados de cada club).
FUL = dict(skin="light", hair="short", haircol="#3a2a1a", shirt="#ffffff", shorts="#111111", num="9", numcol="#111111")
IPS = dict(skin="light", hair="buzz", haircol="#c9a227", shirt="#1e5bc6", shorts="#ffffff", num="5", numcol="#ffffff")
BLA = dict(skin="light", hair="short", haircol="#5a3b1e", shirt="#1e5bc6", shirt2="#ffffff", shorts="#ffffff", num="8")
WHU = dict(skin="light", hair="slick", haircol="#1a120b", shirt="#7a263a", shirt2="#7fb2e5", shorts="#ffffff", num="4")
BUR = dict(skin="light", hair="curly", haircol="#2b1d14", shirt="#6c1d45", shirt2="#8ec5ea", shorts="#ffffff", num="9")
MUN = dict(skin="light", hair="short", haircol="#2b1d14", shirt="#d62828", shorts="#ffffff", num="7", numcol="#ffffff")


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


def ball_rain(t, seed=28, n=14):
    random.seed(seed)
    out = []
    for _ in range(n):
        x, y0, sp = random.randint(60, 1020), random.randint(0, 1920), random.randint(300, 600)
        out.append(ball_svg(x, (y0 + t * sp) % 2000 - 60, random.choice([30, 40, 50]), rot=t * 200 + y0))
    return "".join(out)


def snow(t, seed=3, n=60):
    random.seed(seed)
    out = []
    for _ in range(n):
        x, y0, sp = random.randint(0, 1080), random.randint(0, 1920), random.randint(60, 160)
        y = (y0 + t * sp) % 1920
        out.append(f'<circle cx="{x + 20 * math.sin(t + y0):.0f}" cy="{y:.0f}" r="{random.choice([4, 6, 8])}" fill="#fff" opacity=".85"/>')
    return "".join(out)


def santa_hat(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s:.2f})"><path d="M-110 0 Q-40 -170 90 -120 L110 0z" fill="#d62828"/>'
            f'<rect x="-125" y="-10" width="250" height="40" rx="20" fill="#ffffff"/><circle cx="95" cy="-125" r="26" fill="#ffffff"/></g>')


def s0(t, a, W, D):  # hook: "66 GOLES" board pops on "sesenta", balls rain, player in Santa hat celebrates
    ts = wa(W, ["sesenta"], D * 0.05)
    k = ease((t - ts) / 0.35) if t >= ts else 0.0
    out = ball_rain(t, 28)
    out += board(540, 820, "66 GOLES", 0.4 + 0.55 * k, w=860, fs=130)
    out += board(540, 1040, "EN UN DÍA", 0.75, col="#ffffff", w=700, fs=100)
    out += player(540, 1480, 0.42, face="shock", mouth=m(a), pose="celebrate", **FUL)
    return out + santa_hat(540, 1480 - 0.42 * 190, 0.42)


def s1(t, a, W, D):  # date board, snow; "10 PARTIDOS" pops on "diez"
    td = wa(W, ["diez"], D * 0.75)
    out = board(540, 800, "26-12-1963", 0.9, w=880, fs=120)
    if t >= td:
        out += board(540, 1030, "10 PARTIDOS", 0.3 + 0.55 * ease((t - td) / 0.3), col="#ffffff", w=900, fs=110)
    out += player(300, 1620, 0.42, face="smile", mouth=m(a), **FUL)
    out += player(780, 1620, 0.42, face="smile", flip=True, **MUN)
    return out + snow(t, 5)


def s2(t, a, W, D):  # scoreboard FUL 10-1 IPS: Fulham player jumps, Ipswich player sad on "diez"
    td = wa(W, ["diez"], D * 0.5)
    hit = t >= td
    out = player(260, 1620, 0.44, face="joy" if hit else "smile", mouth=m(a), pose="celebrate" if hit else "stand",
                 tilt=8 * math.sin(t * 8) if hit else 0, **FUL)
    out += player(820, 1620, 0.44, face="sad" if hit else "smile", flip=True, pose="sad" if hit else "stand", **IPS)
    if hit:
        out += board(540, 1400, "¡10-1!", 0.2 + 0.4 * ease((t - td) / 0.3), w=560, fs=140)
    return out


def s3(t, a, W, D):  # two result boards: West Ham 2-8 Blackburn, then Burnley 6-1 Man Utd
    tb = wa(W, ["bérnli", "bernli"], D * 0.55)
    out = ""
    if t < tb:
        out += board(540, 820, "WEST HAM 2-8 BLACKBURN", 0.82, w=1220, fs=70)
        out += player(300, 1560, 0.42, face="sad", pose="sad", mouth=m(a), **WHU)
        out += player(780, 1560, 0.42, face="joy", flip=True, pose="celebrate", **BLA)
    else:
        k = ease((t - tb) / 0.3)
        out += board(540, 820, "BURNLEY 6-1 MAN UTD", 0.3 + 0.52 * k, col="#ffffff", w=1220, fs=78)
        out += player(300, 1560, 0.42, face="joy", pose="celebrate", mouth=m(a), **BUR)
        out += player(780, 1560, 0.42, face="shock", flip=True, **MUN)
    return out


def s4(t, a, W, D):  # scoreboard MUN 5-1 BUR (28-12): United gets revenge on "cinco"
    tc = wa(W, ["cinco"], D * 0.8)
    hit = t >= tc
    out = player(260, 1620, 0.44, face="joy" if hit else "smile", mouth=m(a), pose="celebrate" if hit else "stand", **MUN)
    out += player(820, 1620, 0.44, face="shock" if hit else "smile", flip=True, **BUR)
    out += board(540, 1400, "¡VENGANZA!" if hit else "DOS DÍAS DESPUÉS", 0.55, col="#e63946" if hit else "#ffffff",
                 w=1000, fs=104 if hit else 86)
    return out


def s5(t, a, W, D):  # CTA + loop: same image as the hook ("66" + ball rain)
    out = ball_rain(t, 280)
    return out + board(540, 900, "66", 1.2 + 0.05 * math.sin(t * 6), w=520, fs=170)


SCENES = [
    dict(bg=bg_stadium(night=True, seed=66), fn=s0, h="¡66 goles en un día!", sub="Y no es un error"),
    dict(bg=bg_stadium(night=False, seed=1963), fn=s1, h="Navidad de 1963", sub="Primera división inglesa"),
    dict(bg=bg_scoreboard("FULHAM", "IPSWICH", "10", "1", "#222222", "#1e5bc6", note="26-12-1963"), fn=s2,
         h="Fulham 10-1 Ipswich", sub="La goleada del día"),
    dict(bg=bg_pitch(), fn=s3, h="Y no fue la única", sub="Goleadas por todas partes"),
    dict(bg=bg_scoreboard("MAN UTD", "BURNLEY", "5", "1", "#d62828", "#6c1d45", note="28-12-1963 · LA VUELTA"), fn=s4,
         h="Dos días después...", sub="El United se vengó"),
    dict(bg=bg_stadium(night=True, seed=26), fn=s5, h="¿Tu mayor goleada?", sub="Comenta y sígueme"),
]

META = dict(
    title="Boxing Day 1963: 66 goles en UN solo día",
    thumb="#28 LOCURA NAVIDEÑA",
    description="Boxing Day 1963: el 26 de diciembre, los diez partidos de la Primera inglesa dejaron 66 goles, con un "
                "Fulham 10-1 Ipswich. Locuras del fútbol #28.\n#shorts #boxingday #futbol #navidad #premierleague",
    tags=["Boxing Day", "Boxing Day 1963", "66 goles", "Fulham 10-1 Ipswich", "fútbol inglés", "Navidad fútbol",
          "Locuras del fútbol", "curiosidades fútbol", "shorts"],
    pinned="¿Cuál es la mayor goleada que has visto? Mañana, Historias de los Mundiales #29. Sígueme para no perdértelo.",
    related="Locuras del fútbol #26 (la tregua de Navidad de 1914) o la recopilación '24 curiosidades del fútbol'",
    made_for_kids=False,
)

facts = [
    ("26-12-1963: los 10 partidos de la First Division inglesa suman 66 goles (récord de un día)",
     "ESPN ('Rewind to Boxing Day 1963: story of 66 goals in 10 matches'); Goal.com ('Boxing Day 1963: remembering English "
     "football's Christmas goal fest'); FourFourTwo; Irish Times; National Football Museum (vía buscador, 20/12)",
     "verificado"),
    ("Fulham 10-1 Ipswich Town (récord de liga del Fulham, peor derrota del Ipswich)",
     "Wikipedia '1963-64 Football League First Division' (punto de partida); Squawka; Goal.com (vía buscador)",
     "verificado"),
    ("West Ham 2-8 Blackburn Rovers, en casa del West Ham",
     "ESPN; Goal.com; 90min (vía buscador)",
     "verificado"),
    ("Burnley 6-1 Manchester United el 26-12; dos días después (28-12) Manchester United 5-1 Burnley en Old Trafford",
     "manutd.com ('What happened to Man Utd in crazy festive fixtures of 1963'); worldfootball.net (ficha Burnley-Man "
     "United 1963-64); Football365 (vía buscador)",
     "verificado"),
]
