"""CURIOSIDAD #5 — Reto: 4 preguntas de fútbol, la última casi imposible.

Formato reto (rinde 9-55x la mediana según /yt-viral, 30/11/2026). Solo hechos históricos cerrados, que no
pueden cambiar con un torneo nuevo (nada de "máximo goleador" ni "más títulos").

Gancho (/yt-script hookscore, 2026-12-03): "¡Cuatro preguntas de fútbol! La última es casi imposible. ¿Llegas a
la cuarta?" = 36/100 (WEAK; el puntuador está calibrado en inglés: las alternativas "Si fallas la cuarta..." y
"¿Sabes tanto de fútbol como crees?..." sacaron 34). Se queda el formato que rinde en el nicho.
Título + portada (/yt-package title.py, 2026-12-03): "Reto: 4 preguntas de fútbol, ¿llegas a la última?" +
"SOLO EXPERTOS" = 100/100 (49 caracteres; aviso: en móvil se corta en "¿llegas a...").
"""
import math
from art import player, ball_svg, stopwatch, trophy, bg_stadium, bg_pitch, bg_trophyroom
from core import ease, wt, confetti_fall
from kits import ESP, FRA

TAG = "CURIOSIDAD #5"

LINES = [
    "¡Cuatro preguntas de fútbol! La última es casi imposible. ¿Llegas a la cuarta?",
    "Pregunta uno: ¿en qué año ganó España su primer Mundial? ... ¡En dos mil diez!",
    "Dos: ¿qué selección ganó la primera Eurocopa? ... ¡La Unión Soviética!",
    "Tres: ¿en qué Mundial se estrenaron las tarjetas amarillas y rojas? ... ¡En México setenta!",
    "Y la imposible: ¿quién marcó el primer gol de la historia de los Mundiales? ... ¡El francés Lusián Lorán!",
    "¿A que no lo sabías? ¡Sígueme para una curiosidad de fútbol cada día!",
]

URS = dict(shirt="#cc1f1f", shorts="#ffffff", numcol="#ffffff")       # rojo y blanco, sin escudo ni letras
REF = dict(shirt="#111111", shorts="#111111", numcol="#111111")       # árbitro de negro
FAN = dict(skin="light", hair="short", haircol="#3a2a1f", num="10", **ESP)
ESPP = dict(skin="tan", hair="curly", haircol="#2b1d14", num="6", **ESP)
URSP = dict(skin="light", hair="slick", haircol="#c9a15b", num="9", **URS)
REFP = dict(skin="tan", hair="buzz", haircol="#222", num="", **REF)
FRAP = dict(skin="light", hair="slick", haircol="#2b1d14", num="9", **FRA)
FONT = 'font-family="DejaVu Sans" font-weight="bold" text-anchor="middle"'


def wa(W, keys, default):
    """First time any of `keys` is said (Whisper writes numbers as digits, so pass both forms)."""
    for k in keys:
        s = wt(W, k, None)
        if s is not None:
            return s
    return default


def think(t, a, ta, x, y, s, kit, flip=False):
    """Before the answer: hand on chin, wobbling, talking. On the answer: jumps with joy."""
    if t < ta:
        hands = ((-150, 240), (55, -5)) if not flip else ((-150, 240), (55, -5))
        return player(x, y + 6 * math.sin(t * 5), s, face="smile", mouth=a if a > 0.05 else None, hands=hands,
                      tilt=4 * math.sin(t * 2.5), flip=flip, **kit)
    j = abs(math.sin((t - ta) * 7)) * 70
    return player(x, y - j, s, pose="celebrate", face="joy", mouth=a if a > 0.05 else None, flip=flip, **kit)


def countdown(t, ta, x=540, y=1030):
    """Stopwatch 3-2-1 in the 1.2 s before the answer (the '...' pause)."""
    if not (ta - 1.2 <= t < ta):
        return ""
    n = max(1, math.ceil((ta - t) / 0.4))
    return stopwatch(x, y, 0.55 + 0.05 * math.sin(t * 20), str(n))


def answer(t, ta, txt, sub="", y=1010, col="#ffd60a", w=820):
    """Answer card pops (scale + flash) when the answer is said."""
    if t < ta:
        return ""
    k = ease((t - ta) / 0.3); sc = 0.4 + 0.6 * k + 0.08 * math.sin(min(1, (t - ta) / 0.5) * math.pi)
    fs = min(120, int((w - 70) / (0.68 * len(txt))))
    sb = f'<text x="0" y="95" {FONT} font-size="44" fill="#111">{sub}</text>' if sub else ""
    h = 220 if sub else 170
    return (f'<g transform="translate(540,{y}) scale({sc:.2f})">'
            f'<rect x="{-w // 2}" y="-110" width="{w}" height="{h}" rx="34" fill="{col}" stroke="#111" stroke-width="10"/>'
            f'<text x="0" y="{20 if sub else 38}" {FONT} font-size="{fs}" fill="#111">{txt}</text>{sb}</g>')


def s0(t, a, W, D):  # four "?" cards pop in on "cuatro"; the 4th turns red and shakes on "imposible"
    tc, ti = wt(W, "cuatro", 0.0), wt(W, "imposible", D * 0.5)
    out = ""
    for i in range(4):
        k = ease((t - tc - 0.15 * i) / 0.3)
        if k <= 0:
            continue
        x = 180 + 240 * i; y = 960 + 12 * math.sin(t * 6 + i)
        hard = i == 3 and t >= ti
        sh = 10 * math.sin(t * 40) if hard and t < ti + 0.8 else 0
        out += (f'<g transform="translate({x + sh:.0f},{y:.0f}) scale({k:.2f}) rotate({-6 + 4 * i})">'
                f'<rect x="-90" y="-110" width="180" height="220" rx="24" fill="{"#e63946" if hard else "#ffd60a"}" stroke="#111" stroke-width="9"/>'
                f'<text x="0" y="50" {FONT} font-size="150" fill="{"#fff" if hard else "#111"}">{"!" if hard else "?"}</text></g>')
    return out + think(t, a, 1e9, 540, 1380, 1.0, FAN)


def s1(t, a, W, D):  # Spain: thinking -> trophy + "2010" on the answer
    ta = wa(W, ["2010", "diez"], D * 0.8)
    tro = trophy(860, 1560 - abs(math.sin(t * 5)) * 40, 0.8 * ease((t - ta) / 0.4)) if t >= ta else ""
    return (think(t, a, ta, 330, 1440, 0.95, ESPP) + tro + countdown(t, ta) + answer(t, ta, "2010", "Sudáfrica"))


def s2(t, a, W, D):  # first Euro: trophy with "?" -> "URSS · 1960" and a red player celebrating
    ta = wa(W, ["soviét", "soviet", "unión", "union"], D * 0.8)
    cup = trophy(800, 1530, 0.9 + 0.04 * math.sin(t * 4), "1960" if t >= ta else "?")
    return (cup + think(t, a, ta, 330, 1440, 0.95, URSP) + countdown(t, ta)
            + answer(t, ta, "UNIÓN SOVIÉTICA", "Eurocopa 1960", col="#ffffff"))


def s3(t, a, W, D):  # referee raises yellow on "amarillas", red on "rojas"; "MÉXICO 70" on the answer
    ty, tr = wt(W, "amarill", D * 0.35), wt(W, "roja", D * 0.5)
    ta = wa(W, ["méxico", "mexico", "70"], D * 0.85)
    up = t >= ty
    hands = ((-150, 240), (150, -150)) if up else None
    card = ""
    if up:
        col = "#e63946" if t >= tr else "#ffd60a"
        cx, cy = 540 + 150 * 0.95, 1440 - 150 * 0.95
        card = f'<rect x="{cx - 40:.0f}" y="{cy - 140:.0f}" width="80" height="115" rx="10" fill="{col}" stroke="#111" stroke-width="6" transform="rotate(8 {cx:.0f} {cy:.0f})"/>'
    ref = player(540, 1440 + 5 * math.sin(t * 5), 0.95, face="smile", mouth=a if a > 0.05 else None, hands=hands,
                 tilt=-5 if up else 0, **REFP)
    return ref + card + countdown(t, ta, 830, 1030) + answer(t, ta, "MÉXICO 1970", "primer Mundial con tarjetas")


def s4(t, a, W, D):  # old ball rolls in; on the answer the French no. 9 celebrates and "LUCIEN LAURENT" pops
    ta = wa(W, ["francés", "frances", "lucien", "laurent", "lusián", "lorán"], D * 0.85)
    bx = -100 + 820 * ease(t / 1.5)
    ball = ball_svg(bx, 1800, 55, old=True, rot=bx * 1.5)
    if t < ta:
        q = f'<text x="760" y="{1360 + 15 * math.sin(t * 5):.0f}" {FONT} font-size="260" fill="#fff" stroke="#111" stroke-width="10" paint-order="stroke">?</text>'
        return ball + q + think(t, a, ta, 330, 1440, 0.95, FRAP) + countdown(t, ta, 760, 1030)
    return (confetti_fall(t - ta, 6, 70) + ball + think(t, a, ta, 540, 1440, 0.95, FRAP)
            + answer(t, ta, "LUCIEN LAURENT", "Francia 4-1 México · 1930", y=1065, col="#ffffff"))


def s5(t, a, W, D):  # CTA: bouncing ball, fan waves
    by = 1180 - abs(math.sin(t * 4)) * 200
    wave = ((-150, 240), (165 + 20 * math.sin(t * 14), -120))
    return (confetti_fall(t, 11, 80) + ball_svg(820, by, 95, rot=t * 120)
            + player(380, 1440 + 8 * math.sin(t * 6), 0.95, face="smile", mouth=a if a > 0.05 else None, hands=wave, **FAN))


DAY = bg_stadium(seed=7).replace("#0b1a3a", "#3a7bd5").replace("#1d3b6e", "#a9dcff")
SCENES = [
    dict(bg=bg_stadium(seed=1), fn=s0, big="4", h="Preguntas de fútbol", sub="La última, casi imposible"),
    dict(bg=bg_pitch(), fn=s1, big="1", h="¿En qué año ganó España su primer Mundial?"),
    dict(bg=bg_trophyroom(), fn=s2, big="2", h="¿Quién ganó la primera Eurocopa?"),
    dict(bg=bg_stadium(seed=5), fn=s3, big="3", h="¿En qué Mundial se estrenaron las tarjetas?"),
    dict(bg=DAY, fn=s4, big="4", h="¿Quién marcó el primer gol de los Mundiales?", sub="LA IMPOSIBLE"),
    dict(bg='<rect width="1080" height="1920" fill="#05060a"/>', fn=s5, h="¿Cuántas acertaste?", sub="Una curiosidad cada día"),
]

META = dict(
    title="Reto: 4 preguntas de fútbol, ¿llegas a la última?",
    thumb="SOLO EXPERTOS",
    description="Cuatro preguntas de fútbol de menos a más difícil: el primer Mundial de España, la primera "
                "Eurocopa, el estreno de las tarjetas y el primer gol de la historia de los Mundiales. "
                "¿Cuántas acertaste? Dímelo en los comentarios. #shorts #futbol #reto #quiz #curiosidades #mundial",
    tags=["fútbol", "reto", "quiz de fútbol", "preguntas de fútbol", "curiosidades", "mundial", "eurocopa",
          "Lucien Laurent", "shorts"],
    made_for_kids=False,
)

facts = [
    ("España ganó su primer Mundial en 2010 (final 11-07-2010, Soccer City, Johannesburgo, Sudáfrica): 1-0 a Países Bajos, gol de Iniesta en el 116'",
     "UPI 'WORLD CUP: Spain 1, Netherlands 0 (OT)' (upi.com/Sports_News/2010/07/11/...); Mail & Guardian "
     "'Spain win World Cup after Iniesta strikes' (mg.co.za/2010-07-12-...); DFB Datencenter (final Países Bajos-España)",
     "pendiente"),
    ("La primera Eurocopa (Copa de Naciones de Europa 1960) la ganó la Unión Soviética: 2-1 a Yugoslavia en la prórroga, "
     "10-07-1960, Parque de los Príncipes (París), gol de Ponedelnik",
     "UEFA.com 'Ponedelnik heads USSR to EURO 1960 final glory against Yugoslavia' y 'EURO 1960 final highlights: USSR make history'; "
     "FourFourTwo 'On this day at the Euros, July 10'",
     "pendiente"),
    ("Las tarjetas amarilla y roja (idea de Ken Aston) se estrenaron en un Mundial en México 1970",
     "Smithsonian Magazine 'Who invented the yellow card?'; History.com (Gregory Wakeman); Olympics.com 'football yellow card rules history'",
     "pendiente (OJO: en 1970 no hubo ninguna expulsión, la primera roja de un Mundial fue Caszely en 1974; el guion "
     "solo dice que se ESTRENARON las tarjetas, no que se mostrara una roja)"),
    ("El primer gol de la historia de los Mundiales lo marcó el francés Lucien Laurent, minuto 19 del Francia 4-1 México, "
     "13-07-1930, Montevideo",
     "FIFA (inside.fifa.com 'Lucien Laurent, the first World Cup goalscorer'); Guinness World Records 'First FIFA World Cup goal'; CBC Sports",
     "pendiente"),
]
