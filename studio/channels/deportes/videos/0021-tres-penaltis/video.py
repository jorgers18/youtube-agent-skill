"""CURIOSIDAD #21 — Martín Palermo falla tres penaltis en el mismo partido (Argentina 0-3 Colombia, Copa América 1999,
fase de grupos, Luque, Paraguay, 04-07-1999).

Hecho histórico cerrado. El primero da en el larguero, el segundo se va por encima a la grada y el tercero se lo para
el portero colombiano Miguel Calero. Colombia gana 3-0. Récord Guinness: más penaltis fallados por un jugador en un
partido internacional.
Evitado en voz: minutos de cada penalti, ciudad exacta (Luque) y los penaltis de Colombia (las fuentes de búsqueda
dicen dos, uno marcado y otro parado por Burgos, pero no está contrastado con dos fuentes fiables), y la anécdota de
Bielsa. "Palermo" se lee bien en español: sin alias. "Guinness" ya se dijo en 0011 sin alias.

Gancho (/yt-script hookscore, 2026-12-15, puntuador calibrado en inglés): "¡Este delantero tiró tres penaltis en el
mismo partido... y falló los tres!" = 34/100 (WEAK, sin fórmula). Alternativa "¿Quién falla tres penaltis en un solo
partido... con Argentina?" = 36 (The Question; descartada, menos natural en voz). Se queda la primera.
Título + portada (/yt-package title.py, 2026-12-15): "Falló tres penaltis en un partido" + "0 DE 3" = 94/100
(33 caracteres). Alternativa: "Tres penaltis, tres fallos" + "RÉCORD GUINNESS".
"""
import math
from art import player, ball_svg, bg_stadium, bg_pitch, bg_scoreboard
from core import ease, wt, confetti_fall
from kits import ARG

TAG = "CURIOSIDAD #21"

LINES = [
    "¡Este delantero tiró tres penaltis en el mismo partido... y falló los tres!",
    "Copa América de mil novecientos noventa y nueve, en Paraguay. Argentina contra Colombia.",
    "El primero de Martín Palermo se estrella en el larguero. El segundo se va a la grada.",
    "Y el tercero... se lo para el portero colombiano.",
    "Argentina perdió tres a cero, y Palermo entró en el libro Guinness de los récords.",
    "¿A que no lo sabías? ¡Sígueme para una curiosidad de fútbol cada día!",
]

# Equipaciones genéricas (sin escudo ni patrocinador). Colombia: portero en verde.
PAL = dict(skin="light", hair="short", haircol="#d9a441", num="9", **ARG)
COLK = dict(skin="tan", hair="short", haircol="#1a120c", shirt="#2a9d8f", shirt2="#264653", shorts="#264653",
            num="1", numcol="#ffffff")
FONT = 'font-family="DejaVu Sans" font-weight="bold" text-anchor="middle"'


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


def goal(x, y, s=1.0):
    """Simple white goal frame with net, base centred at (x, y); crossbar at y-300*s."""
    net = "".join(f'<line x1="{-300 + i * 50}" y1="-300" x2="{-300 + i * 50}" y2="0" stroke="#ffffff" stroke-opacity=".35" stroke-width="3"/>'
                  for i in range(1, 12))
    net += "".join(f'<line x1="-300" y1="{-300 + j * 50}" x2="300" y2="{-300 + j * 50}" stroke="#ffffff" stroke-opacity=".35" stroke-width="3"/>'
                   for j in range(1, 6))
    return (f'<g transform="translate({x},{y}) scale({s:.2f})">{net}'
            f'<path d="M-300 0 V-300 H300 V0" fill="none" stroke="#ffffff" stroke-width="18" stroke-linejoin="round"/></g>')


def misses(x, y, n, s=1.0):
    """Three penalty slots; the first `n` show a red X."""
    out = f'<g transform="translate({x},{y}) scale({s:.2f})">'
    for i in range(3):
        cx = (i - 1) * 170
        out += f'<circle cx="{cx}" cy="0" r="70" fill="#0d0f16" stroke="#ffffff" stroke-width="8"/>'
        if i < n:
            out += (f'<path d="M{cx - 38} -38 L{cx + 38} 38 M{cx + 38} -38 L{cx - 38} 38" stroke="#e63946" '
                    f'stroke-width="20" stroke-linecap="round"/>')
    return out + '</g>'


def s0(t, a, W, D):  # Palermo talks; a red X appears per miss once "falló" is said
    tf = wa(W, ["falló", "fallo"], D * 0.7)
    n = 0 if t < tf else min(3, 1 + int((t - tf) / 0.35))
    out = misses(540, 1000, n, 1.0)
    out += player(540, 1470, 0.6, face="shock" if n == 3 else "smile", mouth=m(a), **PAL)
    out += ball_svg(820, 1830, 46, rot=t * 120)
    return out


def s1(t, a, W, D):  # year board on "noventa", ARG vs COL on "Argentina"
    ty, ta = wa(W, ["noventa", "1999"], D * 0.3), wa(W, ["argentina"], D * 0.65)
    out = ""
    if t >= ty:
        out += board(540, 1000, "4-7-1999", 0.3 + 0.7 * ease((t - ty) / 0.3), w=760)
    if t >= ta:
        out += board(540, 1200, "ARG - COL", 0.3 + 0.6 * ease((t - ta) / 0.3), col="#ffffff", w=900, fs=110)
    out += player(300, 1480, 0.55, face="smile", mouth=m(a), **PAL)
    out += player(780, 1480, 0.55, flip=True, face="smile", **COLK)
    return out


def s2(t, a, W, D):  # shot 1 hits the bar on "larguero", shot 2 flies into the stand on "grada"
    tl, tg = wa(W, ["larguero"], D * 0.45), wa(W, ["grada"], D * 0.9)
    out = goal(540, 900, 1.2)
    out += player(540, 780, 0.35, face="shock" if t >= tl else "smile", **COLK)
    n = 0
    if t < tl:
        out += ball_svg(540, 1300, 44)
    elif t < tg:
        n = 1
        k = (t - tl) / 0.5
        if k < 1:  # up to the crossbar
            out += ball_svg(540, 1300 - 760 * ease(k), 44, rot=t * 500)
        else:      # bounce back down
            j = min(1.0, (k - 1) / 1.5)
            out += ball_svg(540 + 250 * j, 540 + 900 * j, 44, rot=t * 300)
            if k < 1.6:
                out += f'<text x="540" y="470" {FONT} font-size="90" fill="#ffd60a" stroke="#111" stroke-width="4">¡CLONC!</text>'
    else:
        n = 2
        k = ease(min(1.0, (t - tg) / 0.6))
        out += ball_svg(540 - 200 * k, 1300 - 1250 * k, 44 * (1 - 0.5 * k), rot=t * 500)
    out += misses(540, 1080, n, 0.6)
    face = "sad" if n else "smile"
    out += player(430, 1500, 0.55, face=face, mouth=m(a),
                  hands=((-118, 250), (118, 250)) if n else None, **PAL)
    return out


def s3(t, a, W, D):  # keeper dives and catches on "para"; "¡PARADO!" board
    tp = wa(W, ["para"], D * 0.5)
    out = goal(540, 1250, 1.3)
    if t < tp:
        out += player(540, 1000, 0.5, face="smile", **COLK)
        out += ball_svg(540, 1700, 50)
    else:
        k = ease((t - tp) / 0.35)
        out += player(540 + 200 * k, 1000 - 30 * k, 0.5, face="joy", tilt=70 * k,
                      hands=((-185, -110), (185, -110)), **COLK)
        out += ball_svg(540 + 380 * k, 1700 - 830 * k, 50, rot=t * 400)
        out += board(540, 620, "¡PARADO!", 0.3 + 0.6 * ease((t - tp) / 0.3), col="#e63946", w=760, fs=110)
    out += misses(540, 1830, 3 if t >= tp else 2, 0.5)
    return out


def s4(t, a, W, D):  # scoreboard background; Palermo sad; record board on "Guinness"
    tg = wa(W, ["guinness", "guines", "récords", "records"], D * 0.7)
    out = player(540, 1500, 0.55, face="sad", mouth=m(a), pose="sad", **PAL)
    if t >= tg:
        out += board(540, 670, "RÉCORD GUINNESS", 0.3 + 0.45 * ease((t - tg) / 0.3), w=980, fs=96)
    return out


def s5(t, a, W, D):  # CTA: bouncing, squashing ball
    by = 1450 - abs(math.sin(t * 4)) * 300; sq = 1 - 0.15 * max(0, 1 - abs(math.sin(t * 4)) * 6)
    return confetti_fall(t, 45, 80) + f'<g transform="translate(540,{by:.0f}) scale({1 / sq:.2f},{sq:.2f})">{ball_svg(0, 0, 150, rot=t * 120)}</g>'


SCENES = [
    dict(bg=bg_stadium(seed=21), fn=s0, h="Falló tres penaltis", sub="En el mismo partido"),
    dict(bg='<rect width="1080" height="1920" fill="#05060a"/>', fn=s1, big="1999", h="Copa América", sub="Argentina - Colombia"),
    dict(bg=bg_pitch(), fn=s2, h="Larguero y grada", sub="Martín Palermo"),
    dict(bg=bg_stadium(night=False, seed=52), fn=s3, h="El tercero, parado"),
    dict(bg=bg_scoreboard("ARG", "COL", 0, 3, "#6cb4ee", "#fcd116", note="Copa América 1999"), fn=s4,
         h="Récord Guinness", sub="Más penaltis fallados en un partido"),
    dict(bg=bg_stadium(seed=68), fn=s5, h="¿A que no lo sabías?", sub="Sígueme: una curiosidad cada día"),
]

META = dict(
    title="Falló tres penaltis en un partido",
    thumb="0 DE 3",
    description="Copa América 1999, en Paraguay: Argentina contra Colombia. Martín Palermo tira tres penaltis: el "
                "primero al larguero, el segundo a la grada y el tercero se lo para Miguel Calero. Colombia gana 3-0 "
                "y Palermo entra en el libro Guinness de los récords. ¿A que no lo sabías? "
                "#shorts #futbol #curiosidades #palermo #penaltis #argentina #colombia #copaamerica",
    tags=["fútbol", "curiosidades", "Martín Palermo", "penaltis", "Copa América 1999", "Argentina", "Colombia",
          "récord Guinness", "historia del fútbol", "shorts"],
    made_for_kids=False,
)

facts = [
    ("Argentina 0-3 Colombia, fase de grupos de la Copa América 1999 en Paraguay, 04-07-1999",
     "Guinness World Records (récord 72469); FourFourTwo ('The imperfect hat-trick', 2019, vía buscador); "
     "beIN Sports (17-06-2024); TUDN",
     "verificado"),
    ("Palermo falla tres penaltis: el 1.º al larguero, el 2.º por encima a la grada, el 3.º parado por Miguel Calero",
     "Guinness World Records (larguero, grada, parado); beIN Sports ES; 90min ES; Blu Radio (Calero)",
     "verificado"),
    ("Récord Guinness: más penaltis fallados por un jugador en un partido internacional",
     "Guinness World Records (guinnessworldrecords.com/world-records/72469); FourFourTwo / Yahoo Sports UK",
     "verificado"),
]
