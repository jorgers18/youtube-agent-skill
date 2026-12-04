"""CURIOSIDAD #4 — La primera final de un Mundial (1930) se jugó con dos balones: uno por tiempo.

Verificado 2026-11-30: cada selección puso el balón de un tiempo (Argentina el 1.º, Uruguay el 2.º). Las fuentes
NO coinciden en quién lo decidió (FIFA, el árbitro Langenus o un sorteo), así que el guion no lo dice. Tampoco se
afirma que el balón decidiera el resultado.
"""
import math
from art import player, ball_svg, bg_stadium, bg_pitch, bg_scoreboard
from core import ease, wt, confetti_fall
from kits import URU, ARG

TAG = "CURIOSIDAD #4"

LINES = [
    "¡La primera final de un Mundial se jugó con dos balones!",
    "Mundial de mil novecientos treinta, en Montevideo: Uruguay contra Argentina.",
    "No se ponían de acuerdo con el balón, así que cada tiempo se jugó con uno.",
    "Con el balón argentino, la primera parte acabó dos a uno para Argentina.",
    "Con el balón uruguayo, ¡Uruguay remontó y ganó cuatro a dos!",
    "¿A que no lo sabías? ¡Sígueme para una curiosidad de fútbol cada día!",
]

URUP = dict(skin="tan", hair="slick", haircol="#111", num="9", **URU)
ARGP = dict(skin="light", hair="short", haircol="#2b1d14", num="9", **ARG)


def s0(t, a, W, D):  # two old leather balls bounce out of phase; "x2" pops on "dos"
    td = wt(W, "dos", D * 0.7); k = ease((t - td) / 0.3) if t >= td else 0
    b1 = ball_svg(330, 1550 - abs(math.sin(t * 4)) * 300, 110, old=True, rot=t * 150)
    b2 = ball_svg(750, 1550 - abs(math.sin(t * 4 + 1.6)) * 300, 110, old=True, rot=-t * 150)
    x2 = (f'<g transform="translate(540,1150) scale({k:.2f})"><circle r="110" fill="#ffd60a" stroke="#111" stroke-width="10"/>'
          '<text y="45" font-family="DejaVu Sans" font-weight="bold" font-size="120" text-anchor="middle" fill="#111">x2</text></g>') if k > 0 else ""
    return b1 + b2 + x2


def s1(t, a, W, D):  # Uruguay and Argentina walk in; wave when named
    tu, ta = wt(W, "uruguay", D * 0.6), wt(W, "argentina", D * 0.8)
    xu, xa = -250 + 550 * ease(t / 0.5), 1330 - 550 * ease(t / 0.5)
    wave = lambda on: ((-150, 240), (165 + 20 * math.sin(t * 14), -120)) if on else None
    mu = a if (t < ta and a > 0.05) else None
    ma = a if (t >= ta and a > 0.05) else None
    return (player(xu, 1300 + 8 * math.sin(t * 6), 1.0, face="smile", mouth=mu, hands=wave(tu <= t < tu + 1.2), **URUP)
            + player(xa, 1300 + 8 * math.sin(t * 6 + 1.5), 1.0, flip=True, face="smile", mouth=ma, hands=wave(ta <= t < ta + 1.2), **ARGP))


def s2(t, a, W, D):  # each holds his own ball up and shakes head; on "cada" labels 1.º / 2.º appear
    tc = wt(W, "cada", D * 0.6); k = ease((t - tc) / 0.35) if t >= tc else 0
    sh = 6 * math.sin(t * 14) if t < tc else 0
    up = ((-150, 240), (150, -170))
    out = (player(300, 1350, 0.85, tilt=sh, face="smile", mouth=a if (a > 0.05 and t < tc) else None, hands=up, **URUP)
           + player(780, 1350, 0.85, flip=True, tilt=-sh, face="smile", mouth=a if (a > 0.05 and t >= tc) else None, hands=up, **ARGP))
    out += ball_svg(300 + 150 * 0.85, 1350 - 170 * 0.85 - 70, 60, old=True) + ball_svg(780 - 150 * 0.85, 1350 - 170 * 0.85 - 70, 60, old=True)
    if k > 0:
        for x, txt, col in ((660, "1.er tiempo", "#6cb4ee"), (420, "2.º tiempo", "#6cb4ee")):
            pass
        out += (f'<g transform="translate(655,1010) scale({k:.2f})"><rect x="-150" y="-45" width="300" height="80" rx="20" fill="#fff" stroke="#111" stroke-width="6"/>'
                '<text y="15" font-family="DejaVu Sans" font-weight="bold" font-size="40" text-anchor="middle" fill="#111">1.er tiempo</text></g>'
                f'<g transform="translate(425,1010) scale({k:.2f})"><rect x="-150" y="-45" width="300" height="80" rx="20" fill="#6cb4ee" stroke="#111" stroke-width="6"/>'
                '<text y="15" font-family="DejaVu Sans" font-weight="bold" font-size="40" text-anchor="middle" fill="#111">2.º tiempo</text></g>')
    return out


def s3(t, a, W, D):  # half-time scoreboard 1-2 lights up on "dos"; Argentine ball spins
    td = wt(W, "dos", D * 0.6); show = t >= td
    sb = bg_scoreboard("URUGUAY", "ARGENTINA", "1" if show else "–", "2" if show else "–", "#6cb4ee", "#9fcff5", "Descanso · Final 1930")
    flash = f'<rect width="1080" height="1920" fill="#fff" opacity="{max(0, 0.4 - (t - td) * 1.5) if show else 0:.2f}"/>'
    return sb + flash + ball_svg(540, 1500, 90, old=True, rot=t * 90) + player(840, 1600, 0.45, face="joy" if show else "smile",
                                                                              mouth=a if a > 0.05 else None, **ARGP)


def s4(t, a, W, D):  # Uruguay celebrates on "remontó"; 4-2 card pops on "cuatro"
    tr, tc = wt(W, "remont", D * 0.4), wt(W, "cuatro", D * 0.75)
    k = ease((t - tc) / 0.35) if t >= tc else 0
    ph = math.sin(t * 9); party = t >= tr
    card = (f'<g transform="translate(540,1000) scale({k:.2f})"><rect x="-260" y="-100" width="520" height="190" rx="30" fill="#111" stroke="#6cb4ee" stroke-width="12"/>'
            '<text y="50" font-family="DejaVu Sans Mono" font-weight="bold" font-size="140" text-anchor="middle" fill="#ffb703">4 - 2</text></g>') if k > 0 else ""
    return ((confetti_fall(t, 6) if party else "") + card
            + player(540, 1330 - (abs(math.sin(t * 4.5)) * 100 if party else 0), 1.05, pose="celebrate" if party else "stand",
                     face="joy" if party else "smile", mouth=a if a > 0.05 else None,
                     hands=((-185, -110 - 40 * ph), (185, -110 + 40 * ph)) if party else None, **URUP)
            + ball_svg(860, 1680, 70, old=True, rot=t * 200))


def s5(t, a, W, D):  # CTA: two balls bouncing
    out = confetti_fall(t, 11, 80)
    for x, ph in ((360, 0), (720, 1.6)):
        by = 1450 - abs(math.sin(t * 4 + ph)) * 300
        out += ball_svg(x, by, 120, old=True, rot=t * 120)
    return out


SCENES = [
    dict(bg=bg_stadium(seed=11), fn=s0, h="Una final", sub="con dos balones"),
    dict(bg=bg_stadium(seed=12), fn=s1, big="1930", h="La primera final", sub="Uruguay vs Argentina"),
    dict(bg=bg_pitch(), fn=s2, h="¿Con qué balón?", sub="Uno por tiempo"),
    dict(bg='<rect width="1080" height="1920" fill="#05060a"/>', fn=s3, h="Balón argentino"),
    dict(bg=bg_stadium(seed=13), fn=s4, h="Balón uruguayo", sub="Uruguay, primer campeón"),
    dict(bg=bg_stadium(seed=14), fn=s5, h="¿A que no lo sabías?", sub="Sígueme: una curiosidad cada día"),
]

META = dict(
    title="La primera final del Mundial se jugó con 2 balones",
    thumb="UNO POR TIEMPO",
    description="En la final del Mundial 1930 en Montevideo, Uruguay y Argentina no se pusieron de acuerdo con el "
                "balón: se jugó un tiempo con cada uno. Argentina ganaba 2-1 al descanso y Uruguay remontó 4-2. "
                "¿A que no lo sabías? #shorts #futbol #mundial #curiosidades",
    tags=["fútbol", "mundial", "curiosidades", "Mundial 1930", "Uruguay", "Argentina", "shorts"],
    made_for_kids=False,
)

facts = [
    ("Final del Mundial 1930 (30-07-1930, Estadio Centenario, Montevideo): Uruguay 4-2 Argentina; primera final de la historia",
     "Sky Sports 'World Cups remembered: Uruguay 1930' (skysports.com/football/news/11096/11379696); FIFA inside.fifa.com/news/world-first-for-uruguay-2053846",
     "verificado 2026-11-30"),
    ("No hubo acuerdo sobre el balón: el 1.er tiempo se jugó con el de Argentina y el 2.º con el de Uruguay",
     "Sky Sports (misma pieza: 'the Argentine team would provide the ball for the first half and the Uruguayans their own for the second'); "
     "WION (wionews.com 'Death Threats, Different Balls, One Winner'); theScore (thescore.com/wcqconca/news/490835)",
     "verificado 2026-11-30 (quién lo decidió NO es concluyente entre fuentes: no se menciona)"),
    ("Al descanso Argentina ganaba 2-1; Uruguay marcó 3 en la segunda parte",
     "Sky Sports; Wikipedia '1930 FIFA World Cup final' (solo como apoyo)",
     "verificado 2026-11-30"),
]
