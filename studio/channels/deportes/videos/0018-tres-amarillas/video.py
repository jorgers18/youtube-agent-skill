"""CURIOSIDAD #18 — Las tres amarillas de Simunic: Croacia 2-2 Australia (Mundial 2006, Stuttgart, 22-06-2006).

Hecho histórico cerrado. El árbitro inglés Graham Poll amonestó al croata Josip Simunic tres veces en el mismo
partido y solo le expulsó a la tercera. Poll había apuntado la segunda amarilla a un jugador de Australia (el n.º 3,
Craig Moore) y no se dio cuenta. Tras el error no pasó a la siguiente fase del Mundial (no volvió a arbitrar en el
torneo) y después dejó el arbitraje internacional.
Evitado en voz: minutos exactos de la 2.ª (89' o 90') y 3.ª amarilla (93' o tras el pitido final, según fuente);
la explicación del acento australiano de Simunic (es la versión de Poll, no confirmada).
Fonética en LINES: "Gréyam Pol" (Graham Poll), "Yósip Símunich" (Josip Šimunić).

Gancho (/yt-script hookscore, 2026-12-12, puntuador calibrado en inglés): "¡Un árbitro le sacó tres tarjetas
amarillas al mismo jugador... en un Mundial!" = 34/100 (WEAK). Alternativas "¿Tres amarillas al mismo jugador en un
Mundial?" = 35; "Este jugador vio tres amarillas en el mismo partido." = 34. Se queda la primera (giro completo).
Título + portada (/yt-package title.py, 2026-12-12): "Tres amarillas al mismo jugador" + "MUNDIAL 2006" = 94/100
(31 caracteres). Alternativas: mismo título + "1, 2, 3... ROJA" = 94; "El árbitro que sacó tres amarillas" +
"MUNDIAL 2006" = 94.
"""
import math
from art import player, ball_svg, bg_stadium, bg_pitch, bg_scoreboard
from core import ease, wt, confetti_fall

TAG = "CURIOSIDAD #18"

LINES = [
    "¡Un árbitro le sacó tres tarjetas amarillas al mismo jugador... en un Mundial!",
    "Mundial de dos mil seis, Croacia contra Australia. El árbitro inglés, Gréyam Pol, amonesta al croata Yósip Símunich.",
    "Casi al final, le saca la segunda amarilla... ¡pero se le olvida expulsarle!",
    "Y poco después, le enseña la tercera amarilla... y por fin, la roja.",
    "Había apuntado esa tarjeta a un jugador de Australia... y ya no pitó más partidos en ese Mundial.",
    "¿A que no lo sabías? ¡Sígueme para una curiosidad de fútbol cada día!",
]

# Equipaciones genéricas (sin escudo ni patrocinador): Croacia a cuadros rojiblancos (rayas), Australia amarilla/verde.
CRO = dict(shirt="#d62828", shirt2="#ffffff", stripes=True, shorts="#ffffff", numcol="#111111")
AUS = dict(shirt="#ffcd00", shirt2="#00843d", shorts="#00843d", numcol="#00843d")
SIMU = dict(skin="light", hair="buzz", haircol="#3a2a1f", num="3", **CRO)
AUSP = dict(skin="light", hair="short", haircol="#c9a26b", num="3", **AUS)
REF = dict(skin="light", hair="short", haircol="#8a8a8a", shirt="#111111", shorts="#111111", num="", numcol="#111111")
FONT = 'font-family="DejaVu Sans" font-weight="bold" text-anchor="middle"'
CARD_UP = ((-150, 240), (170, -170))   # referee right hand raised (local coords)


def wa(W, keys, default):
    """First time any of `keys` is said (Whisper may write numbers as digits)."""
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


def card(x, y, s=1.0, col="#ffd60a", rot=0):
    return (f'<g transform="translate({x:.0f},{y:.0f}) rotate({rot}) scale({s:.2f})"><rect x="-55" y="-80" width="110" '
            f'height="160" rx="12" fill="{col}" stroke="#111" stroke-width="6"/></g>')


def ref_with_card(x, y, s, t, a=0.0, col="#ffd60a", face="shock", flip=False):
    """Referee holding a card up; card drawn at the raised hand in world coordinates."""
    out = player(x, y, s, face=face, mouth=m(a) if face in ("smile", "joy") else None, hands=CARD_UP, flip=flip, **REF)
    hx = x + (-170 if flip else 170) * s
    hy = y - 170 * s - 70 * s
    return out + card(hx, hy, s * 1.1, col, rot=-8 + 4 * math.sin(t * 5))


def s0(t, a, W, D):  # referee in the middle; three yellow cards pop one by one from "tres"
    tt = wa(W, ["tres", "3"], D * 0.3)
    out = player(540, 1440, 0.66, face="joy", mouth=m(a), hands=CARD_UP, **REF)
    out += card(540 + 170 * 0.66, 1440 - 240 * 0.66, 0.75, rot=-8 + 4 * math.sin(t * 5))
    for i in range(3):
        ti = tt + 0.35 * i
        if t >= ti:
            k = ease((t - ti) / 0.3)
            out += card(260 + 280 * i, 760, 0.4 + 0.8 * k, rot=-12 + 12 * i)
    if t >= tt + 1.2:
        out += f'<text x="540" y="1000" {FONT} font-size="80" fill="#ffffff" stroke="#111" stroke-width="3">MISMO JUGADOR</text>'
    return out


def s1(t, a, W, D):  # scoreboard Croatia-Australia; first yellow on "amonesta"
    ta = wa(W, ["amonesta"], D * 0.75)
    out = bg_scoreboard("CROACIA", "AUSTRALIA", "2", "2", "#d62828", "#ffcd00", "Mundial 2006 · Stuttgart")
    out += player(330, 1460, 0.6, face="sad" if t >= ta else "smile", hands=((-118, 250), (118, 250)) if t >= ta else None, **SIMU)
    if t >= ta:
        out += ref_with_card(760, 1460, 0.6, t, a, face="smile", flip=True)
        out += board(540, 1050, "1.ª AMARILLA", 0.3 + 0.6 * ease((t - ta) / 0.3), w=920, fs=100)
    else:
        out += player(760, 1460, 0.6, flip=True, face="smile", mouth=m(a), **REF)
    return out


def s2(t, a, W, D):  # second yellow on "segunda"; player sneaks off with a grin on "olvida"
    ts, to = wa(W, ["segunda"], D * 0.4), wa(W, ["olvida"], D * 0.75)
    out = ref_with_card(330, 1460, 0.6, t, a, face="smile")
    sx = 760 + (120 * ease((t - to) / 0.8) if t >= to else 0)
    out += player(sx, 1460 + (-abs(math.sin(t * 8)) * 20 if t >= to else 0), 0.6, flip=True,
                  face="joy" if t >= to else "shock", hands=((-150, 240), (150, -60)) if t >= to else None, **SIMU)
    if t >= ts:
        out += board(540, 820, "2.ª AMARILLA", 0.3 + 0.6 * ease((t - ts) / 0.3), w=920, fs=100)
    if t >= to:
        out += f'<text x="540" y="1060" {FONT} font-size="76" fill="#ff4d4d" stroke="#111" stroke-width="3">¿Y LA ROJA?</text>'
    return out


def s3(t, a, W, D):  # third yellow on "tercera", then red card on "roja"
    tt, tr = wa(W, ["tercera"], D * 0.45), wa(W, ["roja"], D * 0.9)
    col = "#ff3b30" if t >= tr else "#ffd60a"
    out = ref_with_card(330, 1460, 0.6, t, a, col=col, face="smile")
    out += player(760, 1460, 0.6, flip=True, face="sad" if t >= tr else "shock",
                  hands=((-118, 250), (118, 250)) if t >= tr else None, **SIMU)
    n = 3 if t >= tt else 2
    for i in range(n):
        k = ease((t - tt) / 0.3) if i == 2 else 1
        out += card(330 + 210 * i, 820, 0.5 + 0.2 * k, rot=-10 + 10 * i)
    if t >= tr:
        out += card(540, 820, 0.4 + 0.8 * ease((t - tr) / 0.3), "#ff3b30", rot=4)
        out += f'<text x="540" y="1060" {FONT} font-size="90" fill="#ff3b30" stroke="#111" stroke-width="3">¡POR FIN!</text>'
    return out


def s4(t, a, W, D):  # notebook with the wrong team written; referee sad; "FUERA DEL MUNDIAL" on "Mundial"
    tau, tm = wa(W, ["australia"], D * 0.4), wa(W, ["mundial"], D * 0.9)
    k = ease(min(1, t / 0.6))
    out = (f'<g transform="translate(540,820) scale({0.6 + 0.4 * k:.2f})"><rect x="-310" y="-200" width="620" height="380" '
           f'rx="20" fill="#fffbe6" stroke="#111" stroke-width="8"/>'
           + "".join(f'<line x1="-270" y1="{-110 + 70 * i}" x2="270" y2="{-110 + 70 * i}" stroke="#9ec5fe" stroke-width="4"/>' for i in range(5))
           + f'<text x="0" y="-130" {FONT} font-size="54" fill="#111">AMARILLA</text>')
    if t >= tau:
        out += f'<text x="0" y="0" {FONT} font-size="56" fill="#00843d">AUSTRALIA · 3</text>'
        out += '<line x1="-250" y1="-20" x2="250" y2="-20" stroke="#ff3b30" stroke-width="10" opacity=".85"/>'
        out += f'<text x="0" y="110" {FONT} font-size="56" fill="#d62828">CROACIA · 3</text>'
    out += '</g>'
    out += player(540, 1470, 0.6, face="sad" if t >= tau else "shock", mouth=None, hands=((-118, 250), (118, 250)), **REF)
    if t >= tm:
        out += board(540, 1200, "FUERA DEL MUNDIAL", 0.3 + 0.6 * ease((t - tm) / 0.3), col="#ff4d4d", w=960, fs=96)
    return out


def s5(t, a, W, D):  # CTA: bouncing, squashing ball
    by = 1450 - abs(math.sin(t * 4)) * 300; sq = 1 - 0.15 * max(0, 1 - abs(math.sin(t * 4)) * 6)
    return confetti_fall(t, 44, 80) + f'<g transform="translate(540,{by:.0f}) scale({1 / sq:.2f},{sq:.2f})">{ball_svg(0, 0, 150, rot=t * 120)}</g>'


SCENES = [
    dict(bg=bg_stadium(seed=18), fn=s0, h="Tres amarillas", sub="Al mismo jugador, en un Mundial"),
    dict(bg='<rect width="1080" height="1920" fill="#05060a"/>', fn=s1, big="2006", h="Croacia - Australia"),
    dict(bg=bg_pitch(), fn=s2, h="La segunda", sub="...y sin expulsión"),
    dict(bg=bg_stadium(night=False, seed=43), fn=s3, h="La tercera", sub="Y por fin, la roja"),
    dict(bg='<rect width="1080" height="1920" fill="#1b2a3a"/>', fn=s4, h="El error", sub="Nombre mal apuntado"),
    dict(bg=bg_stadium(seed=62), fn=s5, h="¿A que no lo sabías?", sub="Sígueme: una curiosidad cada día"),
]

META = dict(
    title="Tres amarillas al mismo jugador",
    thumb="MUNDIAL 2006",
    description="22 de junio de 2006, Croacia 2-2 Australia en Stuttgart. El árbitro inglés Graham Poll amonesta a "
                "Josip Simunic... le saca la segunda amarilla y no le expulsa, y solo le enseña la roja con la "
                "tercera. Había apuntado esa tarjeta a un jugador de Australia, y no volvió a pitar en ese Mundial. "
                "¿A que no lo sabías? #shorts #futbol #curiosidades #mundial #arbitro",
    tags=["fútbol", "curiosidades", "Mundial 2006", "Simunic", "Graham Poll", "tres amarillas", "Croacia",
          "Australia", "árbitro", "historia del fútbol", "shorts"],
    made_for_kids=False,
)

facts = [
    ("Croacia 2-2 Australia, Mundial 2006, Stuttgart, 22-06-2006; árbitro inglés Graham Poll",
     "11v11 'Croatia v Australia, 22 June 2006'; Al Jazeera 'Blatter: Poll axes referees' (23-06-2006); "
     "These Football Times (15-06-2018)",
     "verificado"),
    ("Poll amonestó a Josip Simunic tres veces y solo le expulsó con la tercera amarilla (la segunda, casi al final)",
     "RTÉ (24-06-2006); Dawn (2006); Fox Sports 'One, two, three yellow cards'; Goal.com (DE/IT); El Gráfico",
     "verificado"),
    ("Había apuntado la segunda amarilla al n.º 3 de Australia (Craig Moore); no pasó a la siguiente fase del Mundial "
     "y después dejó los torneos internacionales",
     "Comité de árbitros FIFA citado por RTÉ y Dawn; NPR (28-06-2006); Dawn 'English referee retires'; GB News",
     "verificado"),
]
