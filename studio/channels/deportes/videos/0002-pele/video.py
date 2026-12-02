"""CURIOSIDAD #2 — Pelé, campeón del mundo con 17 años y dos goles en la final de 1958; único con tres Mundiales.

Gancho (hookscore, escala en inglés, orientativa): ver comentario en ESTADO/informe. Título revisado con title.py.
"""
import math
from art import player, ball_svg, bg_stadium, bg_pitch, bg_scoreboard, bg_trophyroom, trophy
from core import ease, wt, confetti_fall
from kits import BRA, SWE

TAG = "CURIOSIDAD #2"

LINES = [
    "¡Tenía diecisiete años y marcó dos goles en una final del Mundial!",
    "Mundial de mil novecientos cincuenta y ocho. Final: Brasil contra Suecia, la anfitriona.",
    "Un chaval de diecisiete años llamado Pelé marca dos goles. ¡Brasil gana cinco a dos!",
    "Es el goleador más joven de la historia de una final del Mundial.",
    "Y después ganó dos Mundiales más: es el único jugador con tres.",
    "¿A que no lo sabías? ¡Sígueme para una curiosidad de fútbol cada día!",
]

PELE = dict(skin="brown", hair="buzz", haircol="#111", num="10", **BRA)
SUE = dict(skin="light", hair="short", haircol="#e0c068", num="4", **SWE)


def goal(x, y, s=1.0):
    net = "".join(f'<line x1="{-150 + i * 30}" y1="-200" x2="{-150 + i * 30}" y2="0" stroke="#fff" stroke-width="3" opacity=".6"/>' for i in range(11))
    net += "".join(f'<line x1="-150" y1="{-200 + j * 30}" x2="150" y2="{-200 + j * 30}" stroke="#fff" stroke-width="3" opacity=".6"/>' for j in range(7))
    return (f'<g transform="translate({x},{y}) scale({s})">{net}'
            '<path d="M-160 0 V-210 H160 V0" stroke="#fff" stroke-width="16" fill="none" stroke-linejoin="round"/></g>')


def s0(t, a, W, D):  # young Pelé bounces with joy, "17" badge pops on "diecisiete"
    t17 = wt(W, "diecis", D * 0.2); k = ease((t - t17) / 0.35) if t >= t17 else 0
    badge = (f'<g transform="translate(830,1060) scale({k:.2f}) rotate(10)"><circle r="120" fill="#ffdf00" stroke="#111" stroke-width="10"/>'
             '<text y="45" font-family="DejaVu Sans" font-weight="bold" font-size="120" text-anchor="middle" fill="#12924a" stroke="#111" stroke-width="4">17</text></g>') if k > 0 else ""
    return (player(470, 1300 - abs(math.sin(t * 4)) * 60, 1.1, face="smile", mouth=a if a > 0.05 else None, **PELE)
            + badge + ball_svg(180, 1700 - abs(math.sin(t * 5)) * 220, 65, rot=t * 200))


def s1(t, a, W, D):  # Brazil and Sweden walk in; each waves when named
    tb, ts = wt(W, "brasil", D * 0.5), wt(W, "suecia", D * 0.7)
    xb, xs = -250 + 550 * ease(t / 0.5), 1330 - 550 * ease(t / 0.5)
    wave = lambda on: ((-150, 240), (165 + 20 * math.sin(t * 14), -120)) if on else None
    mb = a if (t < ts and a > 0.05) else None
    ms = a if (t >= ts and a > 0.05) else None
    return (player(xb, 1300 + 8 * math.sin(t * 6), 1.0, face="smile", mouth=mb, hands=wave(tb <= t < tb + 1.2), **PELE)
            + player(xs, 1300 + 8 * math.sin(t * 6 + 1.5), 1.0, flip=True, face="smile", mouth=ms, hands=wave(ts <= t < ts + 1.2), **SUE))


def s2(t, a, W, D):  # Pelé shoots on "marca": ball flies into the net; jumps on "cinco"
    tm, tc = wt(W, "marca", D * 0.4), wt(W, "cinco", D * 0.75)
    shot = t >= tm; p = ease((t - tm) / 0.6) if shot else 0
    bx = 520 + 330 * p; by = 1620 - 520 * p + 260 * p * p
    jump = abs(math.sin(t * 6)) * 70 if t >= tc else 0
    out = goal(870, 1440, 1.0)
    out += player(330, 1260 - jump, 1.0, pose="celebrate" if t >= tc else "stand", face="joy" if shot else "smile",
                  mouth=a if a > 0.05 else None, tilt=6 if shot and t < tm + 0.4 else 0, **PELE)
    return out + ball_svg(bx, by, 55, rot=t * 400 if shot else 0)


def s3(t, a, W, D):  # celebration with confetti and medal-like "17" star
    ph = math.sin(t * 9)
    return (confetti_fall(t, 4) + player(540, 1250 - abs(math.sin(t * 4.5)) * 110, 1.15, pose="celebrate", face="joy",
                                         mouth=a if a > 0.05 else None, hands=((-185, -110 - 40 * ph), (185, -110 + 40 * ph)),
                                         tilt=5 * math.sin(t * 4.5), **PELE))


def s4(t, a, W, D):  # 1958 trophy from the start, two more pop on "dos"; a small Pelé points
    td = wt(W, "dos", D * 0.3); tt = wt(W, "tres", D * 0.8)
    k = ease((t - td) / 0.4) if t >= td else 0
    glow = 1 + (0.08 * math.sin(t * 10) if t >= tt else 0)
    out = trophy(250, 1320, 0.9 * glow, "1958")
    if k > 0:
        out += trophy(540, 1320, 0.9 * k * glow, "1962") + trophy(830, 1320, 0.9 * max(0, ease((t - td - 0.3) / 0.4)) * glow, "1970")
    return out + player(540, 1640, 0.5, face="joy", mouth=a if a > 0.05 else None, hands=((-150, 240), (175, -140)), **PELE)


def s5(t, a, W, D):  # CTA: bouncing ball
    by = 1450 - abs(math.sin(t * 4)) * 300; sq = 1 - 0.15 * max(0, 1 - abs(math.sin(t * 4)) * 6)
    return confetti_fall(t, 11, 80) + f'<g transform="translate(540,{by:.0f}) scale({1 / sq:.2f},{sq:.2f})">{ball_svg(0, 0, 150, rot=t * 120)}</g>'


SCENES = [
    dict(bg=bg_stadium(seed=3), fn=s0, h="Una final del Mundial", sub="con 17 años"),
    dict(bg=bg_stadium(seed=5), fn=s1, big="1958", h="Final en Suecia", sub="Brasil vs Suecia"),
    dict(bg=bg_pitch(), fn=s2, h="Pelé: 2 goles", sub="Brasil 5 - 2 Suecia"),
    dict(bg=bg_stadium(seed=7), fn=s3, h="El goleador más joven", sub="de una final: 17 años y 249 días"),
    dict(bg=bg_trophyroom(), fn=s4, big="3", h="Mundiales", sub="1958 · 1962 · 1970"),
    dict(bg=bg_stadium(seed=9), fn=s5, h="¿Lo sabías?", sub="Sígueme: una curiosidad cada día"),
]

META = dict(
    title="Pelé marcó 2 goles en una final del Mundial con 17 años",
    thumb="TENÍA 17",
    description="En la final del Mundial 1958, Brasil ganó 5-2 a Suecia y un chaval de 17 años, Pelé, marcó dos goles: "
                "sigue siendo el goleador más joven de una final. Después ganó 1962 y 1970 y es el único jugador con tres "
                "Mundiales. ¿Lo sabías? #shorts #futbol #mundial #pele #curiosidades",
    tags=["fútbol", "mundial", "curiosidades", "Pelé", "Brasil", "Mundial 1958", "shorts"],
    made_for_kids=False,
)

facts = [
    ("Final del Mundial 1958 (29-06-1958, Solna, Suecia): Brasil 5-2 Suecia, Pelé marcó 2 goles (y Vavá otros 2)",
     "Guinness World Records (guinnessworldrecords.com/world-records/112332-youngest-player-to-score-in-a-football-soccer-fifa-world-cup-final); "
     "11v11 (11v11.com/matches/sweden-v-brazil-29-june-1958-227148/); UEFA.com '1958: boy genius boosts Brazil'",
     "verificado 2026-11-30"),
    ("Pelé tenía 17 años (17 años y 249 días): goleador más joven de una final; sigue vigente tras la final de 2026 (España 1-0 Argentina, gol de Ferran Torres, 25 años)",
     "Guinness World Records (récord 112332); History.com 'Pelé helps Brazil to World Cup title'; FIFA inside.fifa.com/es/news/espana-campeona-mundial-2026-nueva-york-nueva-jersey",
     "verificado 2026-11-30"),
    ("Pelé ganó los Mundiales de 1958, 1962 y 1970 y es el único jugador con tres (en 1962 se lesionó en el 2.º partido; FIFA le dio la medalla en 2007)",
     "Guinness World Records (guinnessworldrecords.com/world-records/112115-most-wins-of-the-football-soccer-fifa-world-cup-by-a-player); "
     "FIFA inside.fifa.com/news/pele-immortal-forever-with-us; Britannica",
     "verificado 2026-11-30"),
]
