"""CURIOSIDAD #10 — El jeque que bajó al campo y consiguió que anularan un gol a Francia (Mundial de España 1982).

Hecho histórico cerrado. Francia-Kuwait, fase de grupos del Mundial de España 1982 (Valladolid, estadio José
Zorrilla, 21-06-1982). Con 3-1 para Francia suena un silbato en la grada; los jugadores de Kuwait se paran y Alain
Giresse marca. El jeque Fahad Al-Ahmed Al-Sabah, presidente de la federación kuwaití, baja al césped a protestar y
el árbitro (Miroslav Stupar) anula el gol. Francia acabó ganando 4-1 (Bossis, al final).
En voz se evitan las sanciones (multa al jeque y castigo al árbitro: las fuentes dan cifras y versiones distintas)
y el nombre de Giresse (se queda solo en pantalla para no depender de la pronunciación).

Gancho (/yt-script hookscore, 2026-12-06): "¡Un jeque bajó al campo en pleno Mundial... y le anularon un gol a
Francia!" = 35/100 (WEAK; puntuador calibrado en inglés). Alternativas "Un jeque anuló un gol en un Mundial. Y no
era el árbitro." = 35 y "¡Este gol lo anuló un jeque que bajó de la grada!" = 34. Se queda el primero (imagen + giro).
Título + portada (/yt-package title.py, 2026-12-06): "Un jeque anuló un gol en un Mundial (1982)" + "NO ERA EL
ÁRBITRO" = 98/100 (42 caracteres; aviso móvil: se ve "Un jeque anuló un gol en un Mundial..."). Con portada
"EL JEQUE ÁRBITRO" = 80 (repite "jeque").
"""
import math
from art import player, person, ball_svg, bg_stadium, bg_pitch, bg_scoreboard
from core import ease, wt, confetti_fall
from kits import FRA

TAG = "CURIOSIDAD #10"

LINES = [
    "¡Un jeque bajó al campo en pleno Mundial... y le anularon un gol a Francia!",
    "Mundial de España, mil novecientos ochenta y dos. Francia gana tres a uno a Kuwait en Valladolid.",
    "De repente suena un silbato en la grada. Los de Kuwait se paran... y Francia marca.",
    "Entonces el jeque, presidente de la federación de Kuwait, baja al césped a protestar.",
    "¡Y el árbitro anula el gol! Aun así, Francia ganó cuatro a uno.",
    "¿A que no lo sabías? ¡Sígueme para una curiosidad de fútbol cada día!",
]

KUW = dict(shirt="#ffffff", shirt2="#0a64b4", shorts="#0a64b4", numcol="#0a64b4")  # blanco y azul, sin escudo
FRAP = dict(skin="light", hair="curly", haircol="#3a2a1f", num="12", **FRA)
KUWP = dict(skin="tan", hair="short", haircol="#1a120c", num="7", **KUW)
SHEIKH = dict(skin="tan", hair="buzz", haircol="#1a120c", shirt="#f4f4f4", pants="#f4f4f4", shoes="#5a3d1e")
REF = dict(skin="light", hair="buzz", haircol="#555555", shirt="#111111", pants="#111111")
FONT = 'font-family="DejaVu Sans" font-weight="bold" text-anchor="middle"'


def wa(W, keys, default):
    """First time any of `keys` is said (Whisper may write numbers as digits)."""
    for k in keys:
        s = wt(W, k, None)
        if s is not None:
            return s
    return default


def sheikh(x, y, s, **kw):
    """Generic cartoon sheikh: white robe plus white headdress with a black band (no real likeness)."""
    g = person(x, y, s, **SHEIKH, **kw)
    tilt = kw.get("tilt", 0)
    cloth = ('<path d="M-132 -95 Q-135 -232 0 -230 Q135 -232 132 -95 L150 70 L96 70 L104 -112 Q0 -150 -104 -112 '
             'L-96 70 L-150 70 Z" fill="#ffffff" stroke="#c9c9c9" stroke-width="5"/>'
             '<ellipse cx="0" cy="-196" rx="112" ry="24" fill="none" stroke="#111" stroke-width="16"/>')
    return g + f'<g transform="translate({x},{y}) rotate({tilt}) scale({s},{s})">{cloth}</g>'


def whistle(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s:.2f})"><rect x="-50" y="-22" width="80" height="44" rx="20" fill="#d9d9d9" '
            f'stroke="#555" stroke-width="5"/><circle cx="30" cy="0" r="30" fill="#d9d9d9" stroke="#555" stroke-width="5"/></g>')


def stamp(x, y, k, txt, col="#e63946", w=560):
    return (f'<g transform="translate({x},{y}) rotate(-8) scale({1.6 - 0.6 * k:.2f})" opacity="{k:.2f}">'
            f'<rect x="-{w // 2}" y="-75" width="{w}" height="130" rx="18" fill="none" stroke="{col}" stroke-width="14"/>'
            f'<text x="0" y="28" {FONT} font-size="78" fill="{col}">{txt}</text></g>')


def s0(t, a, W, D):  # sheikh walks in on "jeque" and talks; "ANULADO" stamp on "anularon"
    tj, tn = wa(W, ["jeque"], D * 0.1), wa(W, ["anular"], D * 0.7)
    x = -250 + 620 * ease((t - tj) / 0.7) if t >= tj else -250
    out = ball_svg(800, 1650, 60, rot=t * 60)
    out += sheikh(x, 1280 + 8 * math.sin(t * 6), 0.95, face="smile", mouth=a if a > 0.05 else None,
                  hands=((-150, 240), (175 + 20 * math.sin(t * 12), -110)) if t >= tn else None)
    if t >= tn:
        out += stamp(540, 820, ease((t - tn) / 0.25), "¡ANULADO!")
    return out


def s1(t, a, W, D):  # France vs Kuwait walk in; scoreboard card ticks to 3-1 on "tres"/"uno"
    t3 = wa(W, ["tres", "3"], D * 0.55)
    xf, xk = -250 + 550 * ease(t / 0.5), 1330 - 550 * ease(t / 0.5)
    on = t >= t3
    card = ('<g transform="translate(540,940)"><rect x="-300" y="-95" width="600" height="170" rx="26" fill="#0d0f16" '
            'stroke="#ffd60a" stroke-width="10"/>'
            f'<text x="0" y="48" {FONT} font-size="120" fill="#ffd60a">{"3 - 1" if on else "0 - 0"}</text></g>')
    return (card + player(xf, 1300 + 8 * math.sin(t * 6), 0.95, face="joy" if on else "smile", mouth=a if a > 0.05 else None,
                          pose="celebrate" if on else "stand", **FRAP)
            + player(xk, 1300 + 8 * math.sin(t * 6 + 1.5), 0.95, flip=True, face="sad" if on else "smile", **KUWP))


def s2(t, a, W, D):  # whistle shakes on "silbato"; Kuwait player freezes on "paran"; French player shoots on "marca"
    ts, tp, tm = wa(W, ["silbato"], D * 0.35), wa(W, ["paran"], D * 0.6), wa(W, ["marca"], D * 0.85)
    out = ""
    if t >= ts:
        k = ease((t - ts) / 0.2)
        out += whistle(820, 860 + 6 * math.sin(t * 40), 1.4 * k)
        out += f'<text x="820" y="760" {FONT} font-size="70" fill="#fff" opacity="{k:.2f}">¡PIIII!</text>'
    stop = t >= tp
    out += player(300, 1250, 0.85, face="shock" if stop else "smile", hands=((-160, -60), (160, -60)) if stop else None,
                  tilt=0 if stop else 4 * math.sin(t * 8), **KUWP)
    shot = t >= tm
    k = ease((t - tm) / 0.6) if shot else 0
    out += player(760, 1300 - (20 * abs(math.sin(t * 10)) if not shot else 0), 0.85, flip=True,
                  face="joy" if shot else "smile", mouth=a if a > 0.05 else None, **FRAP)
    bx, by = 620 - 80 * k, 1700 - 1100 * k
    return out + ball_svg(bx, by, 55 - 20 * k, rot=t * 300)


def s3(t, a, W, D):  # sheikh storms onto the pitch on "baja", arms waving on "protestar"; referee looks shocked
    tb, tpr = wa(W, ["baja"], D * 0.55), wa(W, ["protest"], D * 0.85)
    x = -250 + 560 * ease((t - tb) / 0.6) if t >= tb else -250
    angry = t >= tpr
    ph = math.sin(t * 14)
    out = sheikh(x, 1280 + (10 * abs(math.sin(t * 10)) if angry else 0), 0.9, face="smile", mouth=a if a > 0.05 else None,
                 hands=((-185, -110 - 40 * ph), (185, -110 + 40 * ph)) if angry else None)
    out += person(800, 1300, 0.85, flip=True, face="shock" if t >= tb else "smile", **REF) + whistle(673, 1500, 0.6)
    return out


def s4(t, a, W, D):  # referee crosses arms on "anula" (big NO GOL); scoreboard 4-1 on "cuatro"
    tn, t4 = wa(W, ["anula"], D * 0.2), wa(W, ["cuatro", "4"], D * 0.75)
    if t < t4:
        out = person(540, 1300, 1.0, face="smile", mouth=a if a > 0.05 else None,
                     hands=((90, -40), (-90, -40)) if t >= tn else None, **REF)
        if t >= tn:
            out += stamp(540, 800, ease((t - tn) / 0.25), "NO GOL", w=460)
        return out
    sb = bg_scoreboard("FRANCIA", "KUWAIT", "4", "1", "#1d3c8f", "#0a64b4", "Valladolid · Mundial 1982")
    flash = f'<rect width="1080" height="1920" fill="#fff" opacity="{max(0, 0.45 - (t - t4) * 1.5):.2f}"/>'
    return sb + flash + player(330, 1560 - abs(math.sin(t * 5)) * 50, 0.55, pose="celebrate", face="joy",
                                mouth=a if a > 0.05 else None, **FRAP)


def s5(t, a, W, D):  # CTA: bouncing, squashing ball
    by = 1450 - abs(math.sin(t * 4)) * 300; sq = 1 - 0.15 * max(0, 1 - abs(math.sin(t * 4)) * 6)
    return confetti_fall(t, 31, 80) + f'<g transform="translate(540,{by:.0f}) scale({1 / sq:.2f},{sq:.2f})">{ball_svg(0, 0, 150, rot=t * 120)}</g>'


SCENES = [
    dict(bg=bg_stadium(seed=5), fn=s0, h="Un jeque anuló un gol", sub="NO ERA EL ÁRBITRO"),
    dict(bg=bg_stadium(seed=8), fn=s1, big="1982", h="Mundial de España", sub="Francia vs Kuwait · Valladolid"),
    dict(bg=bg_pitch(), fn=s2, h="Suena un silbato...", sub="...en la grada. Gol de Giresse"),
    dict(bg=bg_stadium(seed=12), fn=s3, h="El jeque baja al campo", sub="Presidente de la federación de Kuwait"),
    dict(bg='<rect width="1080" height="1920" fill="#2b3150"/>', fn=s4, h="Gol anulado", sub="Francia ganó igual 4-1"),
    dict(bg=bg_stadium(seed=17), fn=s5, h="¿A que no lo sabías?", sub="Sígueme: una curiosidad cada día"),
]

META = dict(
    title="Un jeque anuló un gol en un Mundial (1982)",
    thumb="NO ERA EL ÁRBITRO",
    description="Mundial de España 1982, Francia-Kuwait en Valladolid. Con 3-1 para Francia suena un silbato en la "
                "grada, los jugadores de Kuwait se paran y Alain Giresse marca. Entonces el jeque Fahad Al-Ahmed "
                "Al-Sabah, presidente de la federación de Kuwait, baja al césped a protestar... y el árbitro anula el "
                "gol. Francia ganó igualmente 4-1. ¿A que no lo sabías? "
                "#shorts #futbol #mundial #curiosidades #españa82 #francia #kuwait",
    tags=["fútbol", "curiosidades", "mundial", "Mundial 1982", "España 82", "Francia", "Kuwait", "jeque",
          "gol anulado", "Giresse", "Valladolid", "historia del fútbol", "shorts"],
    made_for_kids=False,
)

facts = [
    ("Francia-Kuwait, fase de grupos del Mundial de España 1982, Valladolid (estadio José Zorrilla), 21-06-1982; "
     "Francia ganaba 3-1 en el momento del incidente",
     "beIN Sports 'The Sheikh Who Walked to the Pitch and Disallowed a Goal during the World Cup' (02-06-2026); "
     "Arab News 'Kuwait's crowning glory turns into a nightmare at Spain 1982 World Cup' (arabnews.com/node/1690661); "
     "Goal.com ES 'El jeque que anuló un gol a Francia'",
     "pendiente (fecha 2026-12-06)"),
    ("Suena un silbato en la grada, los jugadores de Kuwait se detienen y Alain Giresse marca",
     "Sports Illustrated 'World Cup countdown: Prince Fahid's stunning intervention' (22-04-2018); "
     "Goal.com ES (misma pieza); El Tiempo 'Historia de cómo un jeque árabe pidió anular gol en el Mundial de España 82'",
     "pendiente (fecha 2026-12-06)"),
    ("El jeque Fahad Al-Ahmed Al-Jaber Al-Sabah, presidente de la federación de Kuwait, baja al campo a protestar "
     "y el árbitro (Miroslav Stupar) anula el gol",
     "beIN Sports (misma pieza); Sports Illustrated (misma pieza); Arab News (misma pieza)",
     "pendiente (fecha 2026-12-06)"),
    ("Resultado final: Francia 4-1 Kuwait (el 4-1 lo marcó Bossis al final)",
     "Goal.com ES (misma pieza); beIN Sports (misma pieza); Arab News (misma pieza)",
     "pendiente (fecha 2026-12-06)"),
]
