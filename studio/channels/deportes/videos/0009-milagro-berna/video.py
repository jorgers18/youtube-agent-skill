"""CURIOSIDAD #9 — El milagro de Berna: Alemania Occidental pierde 8-3 con Hungría y le gana la final (Mundial 1954).

Hecho histórico cerrado. Mundial de Suiza 1954: en la fase de grupos Hungría gana 8-3 a Alemania Occidental
(Basilea, 20-06-1954). Se reencuentran en la final de Berna (estadio Wankdorf, 04-07-1954): Hungría marca dos goles
en los primeros ocho minutos (Puskás 6', Czibor 8'), Alemania empata antes del minuto 20 (Morlock 10', Rahn 18') y
Helmut Rahn marca el 3-2 en el minuto 84. En Alemania se conoce como "el milagro de Berna".
En voz se evita la racha invicta de Hungría (las fuentes dicen 31 o 32 partidos). "Rahn" se escribe "Ran" en LINES.

Gancho (/yt-script hookscore, 2026-12-06): "¡Perdieron ocho a tres... y dos semanas después le ganaron la final al
mismo rival!" = 34/100 (WEAK; puntuador calibrado en inglés, las alternativas "¡Les metieron ocho goles... y luego
les ganaron la final del Mundial!" y "Este equipo perdió ocho a tres y acabó campeón del mundo." también 34).
Se queda el de giro (goleada -> final ganada al mismo rival).
Título + portada (/yt-package title.py, 2026-12-06): "Perdió 8-3 y fue campeón del mundo (1954)" + "MILAGRO EN
BERNA" = 98/100 (41 caracteres; aviso móvil: se ve "Perdió 8-3 y fue campeón del mundo..."). "Perdieron 8-3 y
ganaron la final al mismo rival (1954)" + "EL MILAGRO DE BERNA" = 98 (54 caracteres, en móvil se corta antes).
"""
import math
from art import player, ball_svg, trophy, bg_stadium, bg_pitch, bg_scoreboard
from core import ease, wt, confetti_fall
from kits import GER

TAG = "CURIOSIDAD #9"

LINES = [
    "¡Perdieron ocho a tres... y dos semanas después le ganaron la final al mismo rival!",
    "Mundial de mil novecientos cincuenta y cuatro, en Suiza. Hungría golea a Alemania: ocho a tres.",
    "Se vuelven a ver en la final de Berna... ¡y Hungría gana dos a cero en ocho minutos!",
    "Pero Alemania empata antes del minuto veinte. Y a seis minutos del final, Helmut Ran marca el tres a dos.",
    "¡Alemania, campeona del mundo! Allí lo llaman el milagro de Berna.",
    "¿A que no lo sabías? ¡Sígueme para una curiosidad de fútbol cada día!",
]

HUN = dict(shirt="#c8102e", shorts="#ffffff", numcol="#ffffff")  # colores de Hungría, sin escudo
GERP = dict(skin="light", hair="short", haircol="#3a2a1f", num="12", **GER)
RAHN = dict(skin="light", hair="short", haircol="#2b1d14", num="12", **GER)
HUNP = dict(skin="light", hair="buzz", haircol="#2b1d14", num="10", **HUN)
FONT = 'font-family="DejaVu Sans" font-weight="bold" text-anchor="middle"'


def wa(W, keys, default):
    """First time any of `keys` is said (Whisper may write numbers as digits or 'Rahn')."""
    for k in keys:
        s = wt(W, k, None)
        if s is not None:
            return s
    return default


def score_card(x, y, s, txt, col="#ffd60a"):
    return (f'<g transform="translate({x},{y}) scale({s:.2f})"><rect x="-200" y="-95" width="400" height="170" rx="26" '
            f'fill="#0d0f16" stroke="{col}" stroke-width="10"/><text x="0" y="48" {FONT} font-size="130" fill="{col}">{txt}</text></g>')


def s0(t, a, W, D):  # sad German player with "8-3"; on "final" a trophy pops and he jumps for joy
    tf = wa(W, ["final"], D * 0.6)
    won = t >= tf
    out = score_card(540, 820, 1.0 + 0.05 * math.sin(t * 8), "8-3", "#e63946") if not won else ""
    if won:
        k = ease((t - tf) / 0.4)
        out += confetti_fall(t, 9) + trophy(820, 1000, 0.2 + 0.6 * k)
    ph = math.sin(t * 9)
    return out + player(400, 1300 - (abs(math.sin(t * 4.5)) * 90 if won else 0), 1.0,
                        pose="celebrate" if won else "stand", face="joy" if won else "shock",
                        mouth=a if a > 0.05 else None,
                        hands=((-185, -110 - 40 * ph), (185, -110 + 40 * ph)) if won else ((-150, 120), (150, 120)),
                        tilt=0 if won else -6, **GERP)


def s1(t, a, W, D):  # Hungarian player scores again and again on "golea"; German keeper falls; balls pile up
    tg = wa(W, ["golea"], D * 0.55)
    n = 0 if t < tg else min(8, 1 + int((t - tg) / 0.18))
    balls = "".join(ball_svg(140 + (i % 4) * 90, 1700 - (i // 4) * 90, 40, rot=i * 40) for i in range(n))
    out = balls
    out += player(330, 1300 + 6 * math.sin(t * 6), 0.85, face="joy" if t >= tg else "smile",
                  mouth=a if a > 0.05 else None, pose="celebrate" if t >= tg else "stand", **HUNP)
    out += player(800, 1320, 0.85, flip=True, face="shock" if t >= tg else "smile",
                  hands=((-170, -100), (170, -100)) if t >= tg else None,
                  tilt=6 * math.sin(t * 20) if t >= tg else 0, **GERP)
    if t >= tg:
        out += score_card(540, 930, 0.8, f"{n}-3" if n < 8 else "8-3", "#e63946")
    return out


def s2(t, a, W, D):  # final at Bern: two quick goals on "dos" and "ocho"; scoreboard counts
    t1, t2 = wa(W, ["dos", "2"], D * 0.55), wa(W, ["ocho", "8"], D * 0.8)
    g = (1 if t >= t1 else 0) + (1 if t >= t2 else 0)
    sb = bg_scoreboard("HUNGRÍA", "ALEMANIA", str(g), "0", "#c8102e", "#333333", "Final · Berna, 1954")
    last = t2 if g == 2 else t1
    flash = f'<rect width="1080" height="1920" fill="#fff" opacity="{max(0, 0.45 - (t - last) * 1.5) if g else 0:.2f}"/>'
    return sb + flash + player(260, 1600 - (abs(math.sin(t * 5)) * 50 if g else 0), 0.5,
                               pose="celebrate" if g else "stand", face="joy" if g else "smile",
                               mouth=a if a > 0.05 else None, **HUNP) \
        + player(820, 1600, 0.5, flip=True, face="shock" if g else "smile", **GERP)


def s3(t, a, W, D):  # Germany equalises on "empata"; Rahn shoots on "Ran"/"tres", ball flies into the net
    te = wa(W, ["empata"], D * 0.3)
    tr = wa(W, ["ran", "rahn", "helmut", "tres", "3"], D * 0.75)
    score = "2-2" if t >= te else "2-0"
    if t >= tr:
        score = "3-2"
    goal = ('<g stroke="#fff" stroke-width="10" fill="none"><rect x="700" y="1080" width="320" height="300"/>'
            + "".join(f'<line x1="{x}" y1="1080" x2="{x}" y2="1380" stroke-width="3" opacity=".6"/>' for x in range(730, 1020, 40))
            + "".join(f'<line x1="700" y1="{y}" x2="1020" y2="{y}" stroke-width="3" opacity=".6"/>' for y in range(1110, 1380, 40))
            + '</g>')
    shot = t >= tr
    k = ease((t - tr) / 0.5) if shot else 0
    bx, by = 380 + 520 * k, 1560 - 340 * math.sin(k * math.pi / 2)
    out = goal + score_card(540, 860, 0.75, score, "#ffd60a")
    out += player(240, 1300 + 6 * math.sin(t * 6), 0.85, face="joy" if shot else "smile",
                  mouth=a if a > 0.05 else None, tilt=10 if shot and t < tr + 0.5 else 0,
                  legs=None, **RAHN)
    return out + ball_svg(bx, by, 50, rot=t * 300)


def s4(t, a, W, D):  # German player lifts the trophy; "MILAGRO" stamp on "milagro"
    tm = wa(W, ["milagro"], D * 0.6)
    ph = math.sin(t * 9)
    out = confetti_fall(t, 4) + trophy(540, 900, 0.55)
    out += player(540, 1340 - abs(math.sin(t * 4.5)) * 80, 0.95, pose="celebrate", face="joy",
                  mouth=a if a > 0.05 else None, hands=((-185, -110 - 40 * ph), (185, -110 + 40 * ph)), **RAHN)
    if t >= tm:
        k = ease((t - tm) / 0.25)
        out += (f'<g transform="translate(540,1700) rotate(-6) scale({1.5 - 0.5 * k:.2f})" opacity="{k:.2f}">'
                f'<rect x="-260" y="-70" width="520" height="120" rx="18" fill="#ffd60a"/>'
                f'<text x="0" y="22" {FONT} font-size="66" fill="#111">¡MILAGRO!</text></g>')
    return out


def s5(t, a, W, D):  # CTA: bouncing, squashing ball
    by = 1450 - abs(math.sin(t * 4)) * 300; sq = 1 - 0.15 * max(0, 1 - abs(math.sin(t * 4)) * 6)
    return confetti_fall(t, 21, 80) + f'<g transform="translate(540,{by:.0f}) scale({1 / sq:.2f},{sq:.2f})">{ball_svg(0, 0, 150, rot=t * 120)}</g>'


SCENES = [
    dict(bg=bg_stadium(seed=3), fn=s0, h="Perdieron 8-3...", sub="...y ganaron la final al mismo rival"),
    dict(bg=bg_pitch(), fn=s1, big="1954", h="Mundial de Suiza", sub="Hungría 8-3 Alemania Occidental"),
    dict(bg='<rect width="1080" height="1920" fill="#05060a"/>', fn=s2, h="La final, en Berna", sub="2-0 en ocho minutos"),
    dict(bg=bg_stadium(seed=7), fn=s3, h="La remontada", sub="Helmut Rahn marca el 3-2 (min. 84)"),
    dict(bg=bg_stadium(seed=11), fn=s4, h="Alemania, campeona", sub="El milagro de Berna"),
    dict(bg=bg_stadium(seed=15), fn=s5, h="¿A que no lo sabías?", sub="Sígueme: una curiosidad cada día"),
]

META = dict(
    title="Perdió 8-3 y fue campeón del mundo (1954)",
    thumb="MILAGRO EN BERNA",
    description="En el Mundial de Suiza 1954, Hungría goleó 8-3 a Alemania Occidental en la fase de grupos. Dos semanas "
                "después se volvieron a ver en la final de Berna: Hungría ganaba 2-0 a los ocho minutos, pero Alemania "
                "empató antes del minuto 20 y Helmut Rahn marcó el 3-2 en el minuto 84. Alemania fue campeona del mundo "
                "por primera vez. Allí lo llaman el milagro de Berna. ¿A que no lo sabías? "
                "#shorts #futbol #mundial #curiosidades #alemania #hungria",
    tags=["fútbol", "curiosidades", "mundial", "Mundial 1954", "milagro de Berna", "Alemania", "Hungría",
          "Puskás", "Helmut Rahn", "historia del fútbol", "shorts"],
    made_for_kids=False,
)

facts = [
    ("Fase de grupos del Mundial de Suiza 1954: Hungría 8-3 Alemania Occidental (Basilea, 20-06-1954)",
     "FIFA (inside.fifa.com 'The Walter, weather, miracle men in numbers'; página del torneo Suiza 1954); "
     "Al Jazeera 'World Cup 1954: West Germany, Hungary and the Miracle of Berne' (26-10-2022); 11v11.com",
     "verificado 2026-12-06 (8-3 el 20-06-1954, final el 04-07-1954)"),
    ("Final, Berna (Wankdorf), 04-07-1954 (dos semanas después): Hungría 2-0 en los primeros ocho minutos "
     "(Puskás 6', Czibor 8'); Alemania empata (Morlock 10', Rahn 18'); Rahn marca el 3-2 en el minuto 84",
     "DFB Datencenter (dfb.de/en/data-center/fifa-world-cup/1954-in-switzerland/final/germany-hungary-136877); "
     "FIFA.com 'El milagro de Berna' (inside.fifa.com/es/news/milagro-berna-1194258); 11v11.com (Germany v Hungary, "
     "04 July 1954)",
     "verificado 2026-12-06 (8-3 el 20-06-1954, final el 04-07-1954)"),
    ("Alemania Occidental, campeona del mundo por primera vez; en Alemania se conoce como 'el milagro de Berna'",
     "FIFA.com (misma pieza); Al Jazeera (misma pieza); swissinfo.ch 'The miracle of Bern'",
     "verificado 2026-12-06 (8-3 el 20-06-1954, final el 04-07-1954)"),
]
