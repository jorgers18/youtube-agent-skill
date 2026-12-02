"""CURIOSIDAD #1 — Hakan Şükür, el gol más rápido de un Mundial (11 s, 2002).

Reference video for the studio: every producer should read this file before writing a new one.
"""
import math
from art import player, ball_svg, stopwatch, bg_stadium, bg_pitch, bg_scoreboard
from core import ease, wt, confetti_fall
from kits import TUR, KOR

TAG = "CURIOSIDAD #1"

LINES = [
    "¡Este gol llegó en once segundos! Y fue en un Mundial.",
    "Mundial de dos mil dos. Partido por el tercer puesto: Turquía contra Corea del Sur.",
    "Corea saca de centro... pierde el balón. ¡Y el delantero turco no perdona!",
    "¡Hakan Shukur marca a los once segundos! El gol más rápido de la historia de los Mundiales.",
    "Turquía ganó tres a dos, ¡y terminó tercera del mundo!",
    "¿A que no lo sabías? ¡Sígueme para una curiosidad de fútbol cada día!",
]

SUKUR = dict(skin="light", hair="buzz", haircol="#3a2a1f", num="9", **TUR)
KORP = dict(skin="tan", hair="short", num="20", **KOR)


def s0(t, a, W, D):  # stopwatch counts to 0:11 while "once segundos" is said; ball bounces
    tw = wt(W, "segundos", D * 0.5)
    sec = min(11, int(11 * ease(t / max(0.3, tw + 0.3))))
    return stopwatch(540, 1380, 1.35 + 0.08 * a, f"0:{sec:02d}") + ball_svg(200, 1700 - abs(math.sin(t * 5)) * 260, 70, rot=t * 220)


def s1(t, a, W, D):  # both walk in; each waves when their country is named and "talks"
    tT, tK = wt(W, "turqu", D * 0.5), wt(W, "corea", D * 0.75)
    xs, xk = -250 + 550 * ease(t / 0.5), 1330 - 550 * ease(t / 0.5)
    wave = lambda on: ((-150, 240), (165 + 20 * math.sin(t * 14), -120)) if on else None
    ms = a if (t < tK and a > 0.05) else None
    mk = a if (t >= tK and a > 0.05) else None
    return (player(xs, 1300 + 8 * math.sin(t * 6), 1.0, face="smile", mouth=ms, hands=wave(tT <= t < tT + 1), **SUKUR)
            + player(xk, 1300 + 8 * math.sin(t * 6 + 1.5), 1.0, flip=True, face="smile", mouth=mk, hands=wave(tK <= t < tK + 1), **KORP))


def s2(t, a, W, D):  # Korea loses the ball on "pierde"; Şükür runs in with it on "turco"
    tl, tt = wt(W, "pierde", D * 0.4), wt(W, "turco", D * 0.75)
    lost = t >= tl
    bx = 650 if not lost else 650 + 900 * ease((t - tl) / 0.7)
    by = 1700 if not lost else 1700 - 120 * math.sin(min(1, (t - tl) / 0.7) * math.pi)
    out = player(560 + (120 * ease((t - tl) / 0.5) if lost else 0), 1250 + 6 * math.sin(t * 5), 1.05,
                 face="shock" if lost else "smile", mouth=None if lost or a < 0.05 else a,
                 hands=((-170, -90), (170, -90)) if lost else None, tilt=4 * math.sin(t * 20) if lost and t < tl + 0.6 else 0, **KORP)
    if t >= tt:
        sx = -250 + 500 * ease((t - tt) / 0.5); bx, by = sx + 150, 1700
        out += player(sx, 1300 - 20 * abs(math.sin(t * 12)), 0.95, face="joy", mouth=a if a > 0.05 else None, tilt=8, **SUKUR)
    return out + ball_svg(bx, by, 70, rot=(bx - 650) * 1.2)


def s3(t, a, W, D):  # celebration: jumps, arms pumping, confetti
    ph = math.sin(t * 9)
    return (confetti_fall(t, 4) + player(540, 1250 - abs(math.sin(t * 4.5)) * 120, 1.15, pose="celebrate", face="joy",
                                         mouth=a if a > 0.05 else None, hands=((-185, -110 - 40 * ph), (185, -110 + 40 * ph)),
                                         tilt=5 * math.sin(t * 4.5), **SUKUR)
            + stopwatch(880, 1000, 0.5 + 0.06 * math.sin(t * 10), "11"))


def s4(t, a, W, D):  # scoreboard lights up 3-2 on "tres"; bronze medal pops
    tr = wt(W, "tres", D * 0.3); show = t >= tr; k = ease((t - tr) / 0.3) if show else 0
    sb = bg_scoreboard("TURQUÍA", "COREA", "3" if show else "–", "2" if show else "–", "#d62828", "#1d3c8f", "Tercer puesto · Mundial 2002")
    flash = f'<rect width="1080" height="1920" fill="#fff" opacity="{max(0, 0.5 - (t - tr) * 1.5) if show else 0:.2f}"/>'
    medal = (f'<g transform="translate(860,1560) scale({0.2 + 0.8 * k:.2f})"><path d="M-40 -160 L0 -60 L40 -160" stroke="#d62828" stroke-width="30" fill="none"/>'
             '<circle cx="0" cy="0" r="80" fill="#cd7f32" stroke="#8a5a20" stroke-width="10"/>'
             '<text x="0" y="28" font-family="DejaVu Sans" font-weight="bold" font-size="80" text-anchor="middle" fill="#fff">3</text></g>') if show else ""
    return sb + flash + player(330, 1560 - (abs(math.sin(t * 5)) * 50 if show else 0), 0.55, pose="celebrate" if show else "stand",
                                face="joy" if show else "smile", mouth=a if a > 0.05 else None, **SUKUR) + medal


def s5(t, a, W, D):  # CTA: bouncing, squashing ball
    by = 1450 - abs(math.sin(t * 4)) * 300; sq = 1 - 0.15 * max(0, 1 - abs(math.sin(t * 4)) * 6)
    return confetti_fall(t, 11, 80) + f'<g transform="translate(540,{by:.0f}) scale({1 / sq:.2f},{sq:.2f})">{ball_svg(0, 0, 150, rot=t * 120)}</g>'


SCENES = [
    dict(bg=bg_stadium(seed=1), fn=s0, h="Un gol en un Mundial", sub="NI PESTAÑEES"),
    dict(bg=bg_stadium(seed=2), fn=s1, big="2002", h="Partido por el tercer puesto", sub="Turquía vs Corea del Sur"),
    dict(bg=bg_pitch(), fn=s2, h="Corea saca de centro...", sub="...y pierde el balón"),
    dict(bg=bg_stadium(seed=4), fn=s3, h="Hakan Şükür", sub="El gol más rápido de la historia de los Mundiales"),
    dict(bg='<rect width="1080" height="1920" fill="#05060a"/>', fn=s4, sub="Turquía, tercera del mundo"),
    dict(bg=bg_stadium(seed=9), fn=s5, h="¿Lo sabías?", sub="Sígueme: una curiosidad cada día"),
]

META = dict(
    title="El gol más rápido de un Mundial: 11 segundos",
    thumb="NI PESTAÑEES",
    description="Hakan Şükür marcó a los 11 segundos en el Turquía-Corea del Sur del Mundial 2002, el gol más rápido "
                "de la historia de los Mundiales. ¿Lo sabías? #shorts #futbol #mundial #curiosidades",
    tags=["fútbol", "mundial", "curiosidades", "Hakan Şükür", "Turquía", "Mundial 2002", "shorts"],
    made_for_kids=False,
)

facts = [
    ("Gol de Şükür a los 11 s (10,8 s) ante Corea del Sur, 3.er puesto del Mundial 2002, Turquía ganó 3-2",
     "FIFA; prensa deportiva", "verificado 2026-11-30 salvo que el Mundial 2026 lo haya batido: COMPROBAR"),
]
