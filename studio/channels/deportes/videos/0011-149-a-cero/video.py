"""CURIOSIDAD #11 — El partido que acabó 149-0: todos los goles en propia puerta (Madagascar, 2002).

Hecho histórico cerrado. AS Adema 149-0 SO l'Emyrne (SOE), campeonato de Madagascar, 31-10-2002. Los jugadores del
SOE se marcaron los 149 goles en propia puerta para protestar contra decisiones arbitrales que les perjudicaron en un
partido anterior. Guinness lo reconoce como récord de goles en propia puerta de un equipo en un partido.
En voz se evitan los detalles en que las fuentes discrepan: estadio (Toamasina o Antananarivo), si era liga o
eliminatoria final, nombre del entrenador y sanciones. Tampoco se dice el día (alguna fuente da mayo).
"Emyrne" se escribe "Emirne" en LINES (pronunciación).

Gancho (/yt-script hookscore, 2026-12-07): "¡Este equipo perdió ciento cuarenta y nueve a cero... y lo hizo a
propósito!" = 42/100 con cifras ("Este equipo perdió 149-0. Y lo hizo a propósito.") (WEAK; puntuador calibrado en
inglés). Alternativas "¡Un equipo perdió 149 a 0... y todos los goles se los metió él solo!" = 34 y "¡149 goles en
propia puerta! Y fue a propósito." = 34. Se queda el primero.
Título + portada (/yt-package title.py, 2026-12-07): "Perdieron 149-0 a propósito" + "EN PROPIA PUERTA" = 100/100
(27 caracteres). Alternativas "149 goles en propia puerta (2002)" + "A PROPÓSITO" = 100; "El partido 149-0: todos en
propia puerta" + "ERA UNA PROTESTA" = 100.
"""
import math
from art import player, person, ball_svg, bg_stadium, bg_pitch, bg_trophyroom, trophy
from core import ease, wt, confetti_fall

TAG = "CURIOSIDAD #11"

LINES = [
    "¡Este equipo perdió ciento cuarenta y nueve a cero... y lo hizo a propósito!",
    "Liga de Madagascar, año dos mil dos. Juegan el Adema contra el Emirne.",
    "El Emirne estaba furioso con el árbitro por lo que pasó en un partido anterior.",
    "Así que protestó a su manera: ¡se metió ciento cuarenta y nueve goles en propia puerta!",
    "Es el récord Guinness de goles en propia puerta de un equipo en un solo partido.",
    "¿A que no lo sabías? ¡Sígueme para una curiosidad de fútbol cada día!",
]

# Equipaciones genéricas (sin escudos ni colores oficiales verificados)
ADE = dict(shirt="#2a9d4b", shorts="#ffffff", numcol="#ffffff")
SOE = dict(shirt="#f2c200", shirt2="#d62828", shorts="#d62828", numcol="#d62828")
ADEP = dict(skin="dark", hair="buzz", haircol="#1a120c", num="10", **ADE)
SOEP = dict(skin="brown", hair="short", haircol="#1a120c", num="5", **SOE)
REF = dict(skin="brown", hair="buzz", haircol="#333333", shirt="#111111", pants="#111111")
FONT = 'font-family="DejaVu Sans" font-weight="bold" text-anchor="middle"'


def wa(W, keys, default):
    """First time any of `keys` is said (Whisper may write numbers as digits)."""
    for k in keys:
        s = wt(W, k, None)
        if s is not None:
            return s
    return default


def board(x, y, txt, s=1.0, col="#ffd60a"):
    return (f'<g transform="translate({x},{y}) scale({s:.2f})"><rect x="-330" y="-100" width="660" height="180" rx="26" '
            f'fill="#0d0f16" stroke="{col}" stroke-width="10"/><text x="0" y="50" {FONT} font-size="124" fill="{col}">{txt}</text></g>')


def goal(x, y, s=1.0):
    """Simple goal frame with net, seen from the front."""
    net = "".join(f'<line x1="{i}" y1="-300" x2="{i}" y2="0" stroke="#fff" stroke-opacity=".35" stroke-width="4"/>' for i in range(-260, 261, 40))
    net += "".join(f'<line x1="-260" y1="{j}" x2="260" y2="{j}" stroke="#fff" stroke-opacity=".35" stroke-width="4"/>' for j in range(-300, 1, 40))
    return (f'<g transform="translate({x},{y}) scale({s:.2f})"><rect x="-260" y="-300" width="520" height="300" fill="rgba(0,0,0,.25)"/>{net}'
            '<path d="M-270 0 V-310 H270 V0" stroke="#fff" stroke-width="22" fill="none" stroke-linejoin="round"/></g>')


def stamp(x, y, k, txt, col="#e63946", w=600):
    return (f'<g transform="translate({x},{y}) rotate(-8) scale({1.6 - 0.6 * k:.2f})" opacity="{k:.2f}">'
            f'<rect x="-{w // 2}" y="-75" width="{w}" height="130" rx="18" fill="none" stroke="{col}" stroke-width="14"/>'
            f'<text x="0" y="28" {FONT} font-size="76" fill="{col}">{txt}</text></g>')


def s0(t, a, W, D):  # scoreboard rockets 0-0 -> 149-0 on "ciento"; SOE player shrugs and grins on "propósito"
    tc, tp = wa(W, ["ciento", "149"], D * 0.2), wa(W, ["propósito", "proposito"], D * 0.8)
    n = 0 if t < tc else min(149, int(149 * ease((t - tc) / 1.4)))
    out = board(540, 820, f"{n} - 0", 1.0 + (0.06 * math.sin(t * 30) if tc <= t < tc + 1.4 else 0))
    sly = t >= tp
    out += player(540, 1300 + 8 * math.sin(t * 6), 1.0, face="joy" if sly else "smile", mouth=a if a > 0.05 else None,
                  hands=((-190, -60), (190, -60)) if sly else None, tilt=6 if sly else 0, **SOEP)
    return out


def s1(t, a, W, D):  # both teams walk in; each waves when named
    tA, tE = wa(W, ["adema"], D * 0.65), wa(W, ["emirne", "emyrne", "emir"], D * 0.85)
    xa, xe = -250 + 550 * ease(t / 0.5), 1330 - 550 * ease(t / 0.5)
    wave = lambda on: ((-150, 240), (165 + 20 * math.sin(t * 14), -120)) if on else None
    talk = a if a > 0.05 else None
    return (player(xa, 1300 + 8 * math.sin(t * 6), 0.95, face="smile", mouth=talk if t < tE else None, hands=wave(tA <= t < tA + 1), **ADEP)
            + player(xe, 1300 + 8 * math.sin(t * 6 + 1.5), 0.95, flip=True, face="smile", mouth=talk if t >= tE else None,
                     hands=wave(tE <= t < tE + 1), **SOEP))


def s2(t, a, W, D):  # SOE player furious at the referee on "furioso"; referee shocked on "árbitro"
    tf, ta = wa(W, ["furioso"], D * 0.3), wa(W, ["árbitro", "arbitro"], D * 0.55)
    angry = t >= tf
    ph = math.sin(t * 14)
    out = player(330, 1300 + (10 * abs(math.sin(t * 10)) if angry else 0), 0.9, face="shock" if angry else "smile",
                 mouth=None if angry else (a if a > 0.05 else None),
                 hands=((-185, -110 - 40 * ph), (185, -110 + 40 * ph)) if angry else None, tilt=4 * math.sin(t * 18) if angry else 0, **SOEP)
    if angry:
        k = ease((t - tf) / 0.25)
        out += f'<text x="400" y="900" {FONT} font-size="110" fill="#e63946" opacity="{k:.2f}">¡GRRR!</text>'
    out += person(790, 1300, 0.85, flip=True, face="shock" if t >= ta else "smile", **REF)
    return out


def s3(t, a, W, D):  # SOE player keeps shooting into his own goal; own-goal counter climbs on "ciento"
    tc = wa(W, ["ciento", "149"], D * 0.5)
    n = 0 if t < tc else min(149, int(149 * ease((t - tc) / 1.6)))
    cyc = (t * 1.6) % 1.0
    out = goal(540, 1080, 1.0)
    bx, by = 540 + 60 * math.sin(t * 3), 1680 - 700 * ease(cyc)
    out += ball_svg(bx, by, 55 - 15 * cyc, rot=t * 400)
    out += player(300, 1330, 0.8, face="joy", mouth=a if a > 0.05 else None,
                  hands=((-150, 240), (170, -120 + 30 * math.sin(t * 10))), **SOEP)
    out += board(780, 1420, f"{n}", 0.55, "#e63946")
    out += f'<text x="780" y="1530" {FONT} font-size="40" fill="#fff">EN PROPIA PUERTA</text>'
    return out


def s4(t, a, W, D):  # trophy pops on "récord"; RÉCORD stamp
    tr = wa(W, ["récord", "record"], D * 0.15)
    k = ease((t - tr) / 0.35) if t >= tr else 0
    out = trophy(540, 1330, 0.4 + 1.0 * k, label="149-0")
    if t >= tr:
        out += stamp(540, 830, ease((t - tr - 0.3) / 0.25), "¡RÉCORD!")
    out += player(860, 1560 - abs(math.sin(t * 5)) * 30, 0.55, face="joy", mouth=a if a > 0.05 else None, flip=True, **SOEP)
    return out


def s5(t, a, W, D):  # CTA: bouncing, squashing ball
    by = 1450 - abs(math.sin(t * 4)) * 300; sq = 1 - 0.15 * max(0, 1 - abs(math.sin(t * 4)) * 6)
    return confetti_fall(t, 37, 80) + f'<g transform="translate(540,{by:.0f}) scale({1 / sq:.2f},{sq:.2f})">{ball_svg(0, 0, 150, rot=t * 120)}</g>'


SCENES = [
    dict(bg=bg_stadium(seed=6), fn=s0, h="Perdieron 149-0", sub="A PROPÓSITO"),
    dict(bg=bg_stadium(seed=13), fn=s1, big="2002", h="Liga de Madagascar", sub="AS Adema vs SO l'Emyrne"),
    dict(bg=bg_pitch(), fn=s2, h="Furiosos con el árbitro", sub="Por un partido anterior"),
    dict(bg=bg_stadium(seed=21), fn=s3, h="Su protesta:", sub="149 goles en su propia portería"),
    dict(bg=bg_trophyroom(), fn=s4, h="Récord Guinness", sub="Más goles en propia puerta de un equipo"),
    dict(bg=bg_stadium(seed=27), fn=s5, h="¿A que no lo sabías?", sub="Sígueme: una curiosidad cada día"),
]

META = dict(
    title="Perdieron 149-0 a propósito",
    thumb="EN PROPIA PUERTA",
    description="Madagascar, 2002: el AS Adema gana 149-0 al SO l'Emyrne... y los 149 goles son en propia puerta. "
                "Los jugadores del Emyrne se los marcaron a propósito para protestar por decisiones arbitrales de un "
                "partido anterior. Es el récord Guinness de goles en propia puerta de un equipo en un partido. "
                "¿A que no lo sabías? #shorts #futbol #curiosidades #madagascar #record #historiadelfutbol",
    tags=["fútbol", "curiosidades", "149-0", "goles en propia puerta", "Madagascar", "AS Adema", "SO l'Emyrne",
          "récord Guinness", "resultado más abultado", "historia del fútbol", "shorts"],
    made_for_kids=False,
)

facts = [
    ("AS Adema 149-0 SO l'Emyrne, campeonato de Madagascar, 31-10-2002",
     "Guinness World Records 'Most own goals scored in a football (soccer) match by a team' (guinnessworldrecords.com/"
     "world-records/110280); Seattle Times/AP 'Madagascar team scores 149 own-goals in a game' (02-11-2002); "
     "BBC Sport '149-0 scoreline sets new record' (01-11-2002, citado, no leído)",
     "verificado 2026-12-07"),
    ("Los 149 goles fueron en propia puerta, marcados a propósito por el SOE como protesta por decisiones arbitrales "
     "que le perjudicaron en un partido anterior",
     "Guinness World Records (misma ficha y 'Most own goals in a domestic league football match', /101619); "
     "Seattle Times/AP 'Team protests with 149 own goals' (03-11-2002); These Football Times (11-12-2018)",
     "verificado 2026-12-07"),
    ("Guinness lo reconoce como récord de goles en propia puerta de un equipo en un partido",
     "Guinness World Records (fichas 110280 y 101619); Wikipedia 'AS Adema 149–0 SO l'Emyrne' (solo punto de partida)",
     "verificado 2026-12-07"),
]
