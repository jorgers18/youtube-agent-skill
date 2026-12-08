"""CURIOSIDAD #13 — Leicester City, campeón de la Premier League 2015-16 con las apuestas a 5000 a 1.

Hecho histórico cerrado. La temporada anterior (2014-15) el Leicester era colista en Navidad y se salvó ganando
siete de sus nueve últimos partidos (terminó 14.º, 41 puntos). Con Claudio Ranieri ganó la Premier 2015-16, el primer
título de liga de primera división de su historia, con 10 puntos sobre el Arsenal (81 puntos). Las casas de apuestas
lo pagaban a 5000 a 1 antes de empezar. El título se confirmó el 02-05-2016, cuando el Tottenham empató 2-2 en
Stamford Bridge ante el Chelsea; los jugadores lo vieron juntos en casa de Jamie Vardy.
Evitado en voz: la fecha exacta en que fueron colistas (Navidad vs Año Nuevo según la fuente): solo "se salvó del
descenso por los pelos".
Fonética: "Léster", "Ranieri", "Tótenam", "Vardi" en LINES; en pantalla "Leicester", "Tottenham", "Vardy".

Gancho (/yt-script hookscore, criterio de 0012, puntuador calibrado en inglés): "¡Las apuestas pagaban cinco mil a
uno! Y aun así, ganaron la liga." ~ 48/100 (cifra concreta + giro). Alternativas "Nadie apostaba por ellos... y
ganaron la Premier." ~ 40; "Si hubieras apostado diez euros, hoy tendrías cincuenta mil." ~ 44 (descartada: cálculo
que depende de la casa de apuestas).
Título + portada (/yt-package title.py, criterio de 0012): "Ganaron la Premier pagándose a 5000 a 1" + "NADIE
APOSTABA" ~ 95/100 (39 caracteres). Alternativa "El Leicester y el milagro del 5000 a 1" + "IMPOSIBLE" ~ 90.
"""
import math
from art import player, person, ball_svg, trophy, bg_stadium, bg_pitch, bg_room, bg_trophyroom
from core import ease, wt, confetti_fall

TAG = "CURIOSIDAD #13"

LINES = [
    "¡Las apuestas pagaban cinco mil a uno! Y aun así, ganaron la liga.",
    "Inglaterra, temporada dos mil quince-dieciséis. El Léster venía de salvarse del descenso por los pelos.",
    "Nadie daba nada por ellos... pero con Claudio Ranieri empezaron a ganar, y ya no pararon.",
    "¡El Léster fue campeón de la Premier por primera vez en su historia, con diez puntos de ventaja!",
    "Y los jugadores lo celebraron en casa de Vardi, viendo por la tele cómo el Tótenam no pasaba del empate.",
    "¿A que no lo sabías? ¡Sígueme para una curiosidad de fútbol cada día!",
]

# Equipación genérica azul y blanca (sin escudo ni patrocinador)
LEI = dict(shirt="#1d4fa8", shorts="#ffffff", numcol="#ffffff")
VARDY = dict(skin="light", hair="short", haircol="#3a2a1f", num="9", **LEI)
MATE = dict(skin="brown", hair="buzz", haircol="#1a1a1a", num="5", **LEI)
MATE2 = dict(skin="tan", hair="curly", haircol="#2b1d14", num="7", **LEI)
RANIERI = dict(skin="light", hair="slick", haircol="#c9c9c9", shirt="#22223b", pants="#22223b")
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


def table(y, pos, hl=1.0):
    """Mini league table: Leicester row moving to position `pos` (20 = last)."""
    o = [f'<g transform="translate(540,{y})"><rect x="-380" y="-40" width="760" height="560" rx="24" fill="#0d0f16" opacity=".88"/>']
    for i, p in enumerate(range(14, 21)):
        o.append(f'<text x="-330" y="{30 + i * 70}" {FONT} font-size="40" fill="#9aa3c0">{p}</text>'
                 f'<rect x="-280" y="{2 + i * 70}" width="560" height="40" rx="10" fill="#2a2f45"/>')
    o.append(f'<rect x="-380" y="{352}" width="760" height="4" fill="#e63946"/>'
             f'<text x="250" y="{392}" {FONT} font-size="26" fill="#e63946">DESCENSO</text>')
    ry = 2 + (pos - 14) * 70
    o.append(f'<rect x="-290" y="{ry - 6:.0f}" width="580" height="52" rx="12" fill="#1d4fa8" stroke="#ffd60a" stroke-width="{6 * hl:.1f}"/>'
             f'<text x="0" y="{ry + 34:.0f}" {FONT} font-size="38" fill="#fff">LEICESTER</text></g>')
    return "".join(o)


def tv(x, y, txt, s=1.0, on=True):
    return (f'<g transform="translate({x},{y}) scale({s:.2f})"><rect x="-260" y="-170" width="520" height="320" rx="22" fill="#111"/>'
            f'<rect x="-235" y="-148" width="470" height="276" rx="10" fill="{"#2f8a3a" if on else "#222"}"/>'
            f'<text x="0" y="-70" {FONT} font-size="32" fill="#fff">CHELSEA - TOTTENHAM</text>'
            f'<text x="0" y="60" {FONT} font-size="120" fill="#ffd60a">{txt}</text>'
            '<rect x="-20" y="150" width="40" height="40" fill="#111"/><rect x="-110" y="186" width="220" height="20" rx="8" fill="#111"/></g>')


def s0(t, a, W, D):  # "5000 a 1" ticket slams in on "cinco"; shock -> joy on "ganaron"
    tc, tg = wa(W, ["cinco", "5000", "5.000"], D * 0.3), wa(W, ["ganaron"], D * 0.8)
    out = ""
    if t >= tc:
        k = ease((t - tc) / 0.3)
        out += board(540, 760, "5000 a 1", 0.3 + 0.7 * k, w=760)
        out += f'<text x="540" y="900" {FONT} font-size="48" fill="#fff" opacity="{k:.2f}">CUOTA PARA SER CAMPEÓN</text>'
    win = t >= tg
    ph = math.sin(t * 9)
    out += player(540, 1300 - (abs(math.sin(t * 5)) * 70 if win else 8 * math.sin(t * 6)), 1.0,
                  pose="celebrate" if win else "stand", face="joy" if win else ("shock" if t >= tc else "smile"),
                  mouth=m(a), hands=((-185, -110 - 40 * ph), (185, -110 + 40 * ph)) if win else None, **VARDY)
    return out


def s1(t, a, W, D):  # table: Leicester row climbs from last (20) to 14th on "salvarse"; player wipes brow
    ts = wa(W, ["salvar"], D * 0.6)
    k = ease((t - ts) / 1.2) if t >= ts else 0
    pos = 20 - 6 * k
    out = table(880, pos)
    phew = t >= ts
    out += player(540, 1560 + 6 * math.sin(t * 6), 0.6, face="joy" if k >= 1 else ("shock" if not phew else "smile"),
                  mouth=m(a), hands=((-150, 240), (60, -150 + 10 * math.sin(t * 12))) if phew else None, **MATE)
    return out


def s2(t, a, W, D):  # Ranieri walks in on "Ranieri"; win counter starts on "ganar"
    tr, tg = wa(W, ["ranieri"], D * 0.45), wa(W, ["ganar"], D * 0.7)
    out = ""
    if t >= tg:
        n = min(23, int(1 + (t - tg) * 9))
        out += board(540, 620, f"{n} VICTORIAS", 0.9, col="#06d6a0", w=760, fs=96)
    xr = -250 + 500 * ease((t - tr) / 0.6) if t >= tr else -400
    out += person(xr, 1300 + 6 * math.sin(t * 5), 0.9, face="smile", mouth=m(a) if t >= tr else None,
                  hands=((-150, 240), (170, -130)) if t >= tg else None, **RANIERI)
    out += player(760, 1320 - (abs(math.sin(t * 6)) * 40 if t >= tg else 0), 0.85, flip=True,
                  face="joy" if t >= tg else "smile", mouth=None if t >= tr else m(a), **VARDY)
    out += ball_svg(960, 1720 - abs(math.sin(t * 5)) * 160, 55, rot=t * 250)
    return out


def s3(t, a, W, D):  # trophy pops on "campeón"; "+10 PUNTOS" on "diez"; team celebrates
    tc, td = wa(W, ["campe"], D * 0.25), wa(W, ["diez", "10"], D * 0.75)
    out = confetti_fall(t, 13) if t >= tc else ""
    k = ease((t - tc) / 0.35) if t >= tc else 0
    out += trophy(540, 900, 0.3 + 1.0 * k, label="2016")
    if t >= td:
        out += board(540, 1080, "+10 PUNTOS", 0.4 + 0.5 * ease((t - td) / 0.3), w=720, fs=100)
    ph = math.sin(t * 9)
    cel = t >= tc
    for x, kit, off, s in ((230, MATE, 0.0, 0.7), (850, MATE2, 1.2, 0.7), (540, VARDY, 0.6, 0.8)):
        out += player(x, 1460 - (abs(math.sin(t * 5 + off)) * 80 if cel else 0), s, pose="celebrate" if cel else "stand",
                      face="joy" if cel else "smile", mouth=m(a) if kit is VARDY else None, flip=x > 540,
                      hands=((-185, -110 - 40 * ph), (185, -110 + 40 * ph)) if cel else None, **kit)
    return out


def s4(t, a, W, D):  # living room: TV shows 2-2 on "empate"; players jump off the sofa
    te = wa(W, ["empate"], D * 0.8)
    out = tv(540, 920, "2-2" if t >= te else "2-1", 0.95)
    out += '<rect x="90" y="1480" width="900" height="160" rx="40" fill="#6d597a"/><rect x="60" y="1380" width="960" height="130" rx="50" fill="#7d6b8f"/>'
    jump = t >= te
    ph = math.sin(t * 9)
    for x, kit, off in ((260, MATE, 0.0), (540, VARDY, 0.7), (820, MATE2, 1.4)):
        out += player(x, 1300 - (abs(math.sin(t * 5 + off)) * 110 if jump else 0), 0.62, pose="celebrate" if jump else "stand",
                      face="joy" if jump else "smile", mouth=m(a) if kit is VARDY else None,
                      hands=((-185, -110 - 40 * ph), (185, -110 + 40 * ph)) if jump else None, **kit)
    return out


def s5(t, a, W, D):  # CTA: bouncing, squashing ball
    by = 1450 - abs(math.sin(t * 4)) * 300; sq = 1 - 0.15 * max(0, 1 - abs(math.sin(t * 4)) * 6)
    return confetti_fall(t, 43, 80) + f'<g transform="translate(540,{by:.0f}) scale({1 / sq:.2f},{sq:.2f})">{ball_svg(0, 0, 150, rot=t * 120)}</g>'


SCENES = [
    dict(bg=bg_stadium(seed=6), fn=s0, h="Nadie apostaba por ellos", sub="¿Y GANARON LA LIGA?"),
    dict(bg=bg_pitch(), fn=s1, big="15-16", h="Leicester City", sub="Se salvó del descenso por los pelos"),
    dict(bg=bg_stadium(seed=19), fn=s2, h="Llega Claudio Ranieri", sub="...y empiezan a ganar"),
    dict(bg=bg_trophyroom(), fn=s3, h="¡Campeones de la Premier!", sub="Por primera vez en su historia"),
    dict(bg=bg_room(wall="#dbe7ff", floor="#c9a27e"), fn=s4, h="En casa de Vardy", sub="El Tottenham no pasó del empate"),
    dict(bg=bg_stadium(seed=35), fn=s5, h="¿A que no lo sabías?", sub="Sígueme: una curiosidad cada día"),
]

META = dict(
    title="Ganaron la Premier pagándose a 5000 a 1",
    thumb="NADIE APOSTABA",
    description="En 2015 el Leicester City venía de salvarse del descenso por los pelos y las casas de apuestas pagaban "
                "su título a 5000 a 1. Con Claudio Ranieri ganó la Premier League 2015-16, la primera liga de su "
                "historia, con diez puntos de ventaja. Lo celebraron en casa de Jamie Vardy viendo el Chelsea-Tottenham. "
                "¿A que no lo sabías? #shorts #futbol #curiosidades #premierleague #leicester #ranieri",
    tags=["fútbol", "curiosidades", "Leicester City", "Premier League", "Claudio Ranieri", "Jamie Vardy",
          "5000 a 1", "milagro del Leicester", "fútbol inglés", "historia del fútbol", "shorts"],
    made_for_kids=False,
)

facts = [
    ("Antes de la temporada 2015-16 las casas de apuestas pagaban el título del Leicester a 5000 a 1",
     "Sky Sports 'Premier League 2015/16: How the odds changed as Leicester claimed the title' (03-05-2016); "
     "CBS Sports 'Everything you should know about 5,000-to-1 Premier League champ Leicester'; "
     "FourFourTwo 'On this day in 2016: 5,000-1 outsiders Leicester win Premier League title'",
     "pendiente (fuentes revisadas 2026-12-08)"),
    ("En 2014-15 era colista en Navidad y se salvó ganando 7 de sus 9 últimos partidos; terminó 14.º con 41 puntos",
     "Premier League '2014/15 Season Review' (premierleague.com/news/693677); "
     "Sky Sports 'Leicester City Premier League season review 2014/15'; theScore 'Flashback: Leicester City's great escape'",
     "pendiente (fuentes revisadas 2026-12-08)"),
    ("Con Claudio Ranieri ganó la Premier 2015-16, su primer título de liga de primera división, con 10 puntos sobre "
     "el Arsenal (81 puntos)",
     "LCFC.com 'In Numbers: The Foxes' First Top-Flight English Title' y 'Leicester's 2015/16 title win in numbers'; "
     "Sky Sports 'Leicester City 2015/16 Premier League season review' (31-05-2016); premierleague.com '2015/16 Season Review'",
     "pendiente (fuentes revisadas 2026-12-08)"),
    ("El título se confirmó el 02-05-2016 con el Chelsea 2-2 Tottenham; los jugadores lo vieron en casa de Jamie Vardy",
     "Sports Illustrated '5,000-to-1? Second to none: Leicester City wins Premier League' (02-05-2016); "
     "NPR 'Longshot Leicester City Wins English Premier League Title' (02-05-2016); FourFourTwo (misma pieza)",
     "pendiente (fuentes revisadas 2026-12-08)"),
]
