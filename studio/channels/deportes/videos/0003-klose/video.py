"""CURIOSIDAD #3 — Klose bate el récord de goles en Mundiales de Ronaldo (15 -> 16) en el 7-1 a Brasil, en Brasil.

Corregido por el verificador (2026-11-30): Klose YA NO es el máximo goleador histórico (en el Mundial 2026 le
superaron Mbappé, 22, y Messi, 21). El guion cuenta cuándo lo batió y que su récord duró doce años (2014-2026).
"""
import math
from art import player, ball_svg, bg_stadium, bg_pitch, bg_scoreboard, tears_crowd
from core import ease, wt, confetti_fall
from kits import BRA, GER

TAG = "CURIOSIDAD #3"

LINES = [
    "¡El récord de goles de los Mundiales cayó en la peor noche de Brasil!",
    "Mundial de dos mil catorce. Semifinal en Brasil: la anfitriona contra Alemania.",
    "Miroslav Klose marca el segundo gol alemán... ¡y llega a dieciséis en Mundiales!",
    "Supera los quince de Ronaldo, el brasileño. ¡Y se lo quita en su propia casa!",
    "Alemania ganó siete a uno, y el récord de Klose duró doce años, hasta dos mil veintiséis.",
    "¿A que no lo sabías? ¡Sígueme para una curiosidad de fútbol cada día!",
]

KLOSE = dict(skin="light", hair="short", haircol="#6b4a2b", num="11", **GER)
BRAP = dict(skin="tan", hair="buzz", haircol="#1a120c", num="9", **BRA)


def goal(x, y, s=1.0):
    net = "".join(f'<line x1="{-150 + i * 30}" y1="-200" x2="{-150 + i * 30}" y2="0" stroke="#fff" stroke-width="3" opacity=".6"/>' for i in range(11))
    net += "".join(f'<line x1="-150" y1="{-200 + j * 30}" x2="150" y2="{-200 + j * 30}" stroke="#fff" stroke-width="3" opacity=".6"/>' for j in range(7))
    return (f'<g transform="translate({x},{y}) scale({s})">{net}'
            '<path d="M-160 0 V-210 H160 V0" stroke="#fff" stroke-width="16" fill="none" stroke-linejoin="round"/></g>')


def counter(x, y, s, txt, col="#ffd60a"):
    return (f'<g transform="translate({x},{y}) scale({s:.2f})"><rect x="-150" y="-110" width="300" height="200" rx="30" fill="#111" stroke="{col}" stroke-width="12"/>'
            f'<text y="55" font-family="DejaVu Sans Mono" font-weight="bold" font-size="150" text-anchor="middle" fill="{col}">{txt}</text></g>')


def s0(t, a, W, D):  # sad Brazilian crowd; a falling "record" trophy-like badge on "cayó"
    tc = wt(W, "cay", D * 0.3); f = ease((t - tc) / 0.6) if t >= tc else 0
    badge = (f'<g transform="translate(540,{1080 + 260 * f:.0f}) rotate({35 * f:.0f})"><rect x="-210" y="-70" width="420" height="140" rx="24" fill="#ffd60a" stroke="#111" stroke-width="10"/>'
             '<text y="30" font-family="DejaVu Sans" font-weight="bold" font-size="80" text-anchor="middle" fill="#111">RÉCORD</text></g>')
    return tears_crowd(3) + badge + player(540, 1330, 0.95, face="sad", pose="sad", **BRAP)


def s1(t, a, W, D):  # Brazil and Germany walk in; wave when named
    tb, tg = wt(W, "anfitriona", D * 0.5), wt(W, "alemania", D * 0.75)
    xb, xg = -250 + 550 * ease(t / 0.5), 1330 - 550 * ease(t / 0.5)
    wave = lambda on: ((-150, 240), (165 + 20 * math.sin(t * 14), -120)) if on else None
    mb = a if (t < tg and a > 0.05) else None
    mg = a if (t >= tg and a > 0.05) else None
    return (player(xb, 1300 + 8 * math.sin(t * 6), 1.0, face="smile", mouth=mb, hands=wave(tb <= t < tb + 1.2), **BRAP)
            + player(xg, 1300 + 8 * math.sin(t * 6 + 1.5), 1.0, flip=True, face="smile", mouth=mg, hands=wave(tg <= t < tg + 1.2), **KLOSE))


def s2(t, a, W, D):  # Klose shoots on "marca"; counter 15 -> 16 on "dieciséis"
    tm, t16 = wt(W, "marca", D * 0.35), wt(W, "diecis", D * 0.75)
    shot = t >= tm; p = ease((t - tm) / 0.6) if shot else 0
    bx = 520 + 330 * p; by = 1620 - 520 * p + 260 * p * p
    n = "16" if t >= t16 else "15"; pop = 1 + (0.25 * max(0, 1 - (t - t16) * 3) if t >= t16 else 0)
    out = goal(870, 1440, 1.0) + counter(780, 1000, 0.8 * pop, n)
    out += player(330, 1260 - (abs(math.sin(t * 6)) * 60 if t >= t16 else 0), 1.0, pose="celebrate" if t >= t16 else "stand",
                  face="joy" if shot else "smile", mouth=a if a > 0.05 else None, **KLOSE)
    return out + ball_svg(bx, by, 55, rot=t * 400 if shot else 0)


def s3(t, a, W, D):  # Klose (16) celebrates, Brazilian #9 (15) sad; on "casa" Klose jumps
    tq, tc = wt(W, "quince", D * 0.2), wt(W, "casa", D * 0.8)
    jump = abs(math.sin(t * 6)) * 60 if t >= tc else 0
    return (counter(300, 1000, 0.6, "16") + counter(780, 1000, 0.6, "15", "#9aa3c0")
            + player(300, 1330 - jump, 0.9, pose="celebrate", face="joy", mouth=a if a > 0.05 else None, **KLOSE)
            + player(780, 1330, 0.9, flip=True, face="sad" if t >= tq else "smile", pose="sad" if t >= tq else "stand", **BRAP))


def s4(t, a, W, D):  # scoreboard lights 1-7 on "siete"; years 2014 -> 2026 bar fills on "doce"
    ts, td = wt(W, "siete", D * 0.2), wt(W, "doce", D * 0.6)
    show = t >= ts
    sb = bg_scoreboard("BRASIL", "ALEMANIA", "1" if show else "–", "7" if show else "–", "#12924a", "#333333", "Semifinal · Mundial 2014")
    flash = f'<rect width="1080" height="1920" fill="#fff" opacity="{max(0, 0.5 - (t - ts) * 1.5) if show else 0:.2f}"/>'
    p = ease((t - td) / 1.2) if t >= td else 0
    bar = ('<rect x="140" y="1430" width="800" height="50" rx="25" fill="#222" stroke="#555" stroke-width="6"/>'
           f'<rect x="140" y="1430" width="{800 * p:.0f}" height="50" rx="25" fill="#ffd60a"/>'
           '<text x="140" y="1550" font-family="DejaVu Sans" font-weight="bold" font-size="56" fill="#fff">2014</text>'
           '<text x="940" y="1550" font-family="DejaVu Sans" font-weight="bold" font-size="56" text-anchor="end" fill="#fff">2026</text>') if t >= td else ""
    return sb + flash + bar


def s5(t, a, W, D):  # CTA: bouncing ball
    by = 1450 - abs(math.sin(t * 4)) * 300; sq = 1 - 0.15 * max(0, 1 - abs(math.sin(t * 4)) * 6)
    return confetti_fall(t, 11, 80) + f'<g transform="translate(540,{by:.0f}) scale({1 / sq:.2f},{sq:.2f})">{ball_svg(0, 0, 150, rot=t * 120)}</g>'


SCENES = [
    dict(bg=bg_stadium(seed=2), fn=s0, h="El récord cayó", sub="en la peor noche de Brasil"),
    dict(bg=bg_stadium(seed=6), fn=s1, big="2014", h="Semifinal en Brasil", sub="Brasil vs Alemania"),
    dict(bg=bg_pitch(), fn=s2, h="Miroslav Klose", sub="Goles en Mundiales"),
    dict(bg=bg_stadium(seed=8), fn=s3, h="Klose 16 · Ronaldo 15", sub="Y en su propia casa"),
    dict(bg='<rect width="1080" height="1920" fill="#05060a"/>', fn=s4, sub="Récord de Klose: 12 años"),
    dict(bg=bg_stadium(seed=9), fn=s5, h="¿Lo sabías?", sub="Sígueme: una curiosidad cada día"),
]

META = dict(
    title="Klose batió el récord de Ronaldo en el 7-1 a Brasil",
    thumb="EN SU CASA",
    description="En la semifinal del Mundial 2014, Alemania ganó 7-1 a Brasil y Miroslav Klose marcó su gol 16 en "
                "Mundiales, superando los 15 de Ronaldo Nazário en Brasil. Su récord duró hasta el Mundial 2026, "
                "cuando lo superaron Mbappé y Messi. ¿Lo sabías? #shorts #futbol #mundial #klose #curiosidades",
    tags=["fútbol", "mundial", "curiosidades", "Klose", "Ronaldo", "7-1", "Mundial 2014", "shorts"],
    made_for_kids=False,
)

facts = [
    ("Semifinal del Mundial 2014 (08-07-2014, Belo Horizonte): Brasil 1-7 Alemania; Klose marcó el 2-0 (min. 23), su gol 16 en Mundiales, superando los 15 de Ronaldo (Brasil)",
     "ESPN (global.espn.com/football/story/_/id/37369977); CBC (cbc.ca/sports/soccer/worldcup/miroslav-klose-becomes-all-time-world-cup-scoring-leader-1.2700592); "
     "Guinness World Records (guinnessworldrecords.com/news/2014/7/miroslav-klose-sets-all-time-world-cup-goals-record-as-germany-stun-brazil-58609)",
     "verificado 2026-11-30"),
    ("CAMBIADO: Klose ya NO es el máximo goleador histórico. Mundial 2026: Messi lo igualó (16) en el debut y acabó con 21; Mbappé acabó con 22 (Bota de Oro, 10 goles). "
     "Su récord duró 2014-2026 (doce años)",
     "beIN Sports (beinsports.com/es-us/football/copa-mundial-de-la-fifa-2026/articles/mbappé-supera-a-messi-...-2026-07-19); "
     "SI México (si.com/mx/mundial-2026/mbappe-se-convierte-en-el-maximo-anotador-de-la-historia-de-los-mundiales-con-22-goles); Telemetro",
     "verificado 2026-11-30 (guion corregido: el original decía 'récord 16 goles' como vigente)"),
]
