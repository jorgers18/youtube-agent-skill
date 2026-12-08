"""CURIOSIDAD #14 — El gol de Nayim: la Recopa de 1995 ganada con una vaselina de unos 40 metros en el último minuto.

Hecho histórico cerrado. Final de la Recopa de Europa 1994-95, 10-05-1995, Parque de los Príncipes (París):
Real Zaragoza 2-1 Arsenal (vigente campeón) tras prórroga. 1-1 al final del tiempo reglamentario (gol de Hartson para
el Arsenal); en el último minuto de la prórroga Nayim (Mohamed Alí Amar), centrocampista del Zaragoza y ex del
Tottenham, vio adelantado a David Seaman y le marcó por encima desde cerca de la banda derecha, a unos 40 metros.
Evitado en voz: "desde el centro del campo" (la canción de la afición del Tottenham lo dice, pero UEFA habla de unos
40 m y otras fuentes de 40 o 45 yardas); el minuto exacto (119 o 120 según la fuente): solo "último minuto"/"se
acababa la prórroga"; el goleador del 1-0 (no confirmado en las fuentes leídas); el nombre de Seaman en voz (solo en
pantalla, para no añadir alias de pronunciación).

Gancho (/yt-script hookscore, 2026-12-08, puntuador calibrado en inglés): "¡Ganó una final europea con un gol desde
unos cuarenta metros, en el último minuto!" ~ 39/100 (WEAK, igual que los ganchos de 0012-0013 con este puntuador).
Alternativas "Quedaban segundos para los penaltis. Y marcó desde 40 metros." = 39; "¿Marcarías desde 40 metros en el
último minuto de una final? Él lo hizo." = 39.
Título + portada (/yt-package title.py, 2026-12-08): "El gol desde 40 metros que ganó una final" + "ÚLTIMO
SEGUNDO" = 98/100 (41 caracteres; aviso: en móvil se corta en "...que ganó una"). Alternativas "Nayim: el gol de 40
metros que ganó la Recopa" = 98; "Marcó desde 40 metros en el último minuto" + "FINAL EUROPEA" = 98.
"""
import math
from art import player, ball_svg, trophy, bg_stadium, bg_pitch, bg_scoreboard, bg_room
from core import ease, wt, confetti_fall

TAG = "CURIOSIDAD #14"

LINES = [
    "¡Ganó una final europea con un gol desde unos cuarenta metros, en el último minuto!",
    "París, mil novecientos noventa y cinco. Final de la Recopa: Zaragoza y Arsenal, uno a uno.",
    "Se acababa la prórroga cuando Nayim vio al portero adelantado... y chutó desde lejísimos.",
    "¡El balón voló por encima del portero, y el Zaragoza ganó la Recopa!",
    "Y lo más curioso: Nayim había jugado en el Tottenham, el gran rival del Arsenal.",
    "¿A que no lo sabías? ¡Sígueme para una curiosidad de fútbol cada día!",
]

# Equipaciones genéricas (sin escudos ni patrocinadores)
ZAR = dict(shirt="#ffffff", shirt2="#1d4fa8", shorts="#1d4fa8", numcol="#1d4fa8")
ARS = dict(shirt="#d62828", shirt2="#ffffff", shorts="#ffffff", numcol="#ffffff")
SPURS = dict(shirt="#ffffff", shorts="#14213d", numcol="#14213d")
NAYIM = dict(skin="tan", hair="short", haircol="#1a1a1a", num="8")
SEAMAN = dict(skin="light", hair="short", haircol="#3a2a1f", num="1", shirt="#3a7d44", shirt2="#1b4d2a",
              shorts="#1b4d2a", numcol="#ffffff")
ARSP = dict(skin="light", hair="buzz", haircol="#c49a6c", num="6", **ARS)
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


def goal(x, y, w, h):
    """Goal frame with net, (x, y) = centre of the crossbar."""
    o = [f'<g transform="translate({x},{y})"><rect x="{-w / 2}" y="0" width="{w}" height="{h}" fill="rgba(255,255,255,.12)"/>']
    for i in range(1, 10):
        o.append(f'<line x1="{-w / 2 + i * w / 10:.0f}" y1="0" x2="{-w / 2 + i * w / 10:.0f}" y2="{h}" stroke="#fff" stroke-width="2" opacity=".5"/>')
    for j in range(1, 5):
        o.append(f'<line x1="{-w / 2}" y1="{j * h / 5:.0f}" x2="{w / 2}" y2="{j * h / 5:.0f}" stroke="#fff" stroke-width="2" opacity=".5"/>')
    o.append(f'<path d="M{-w / 2} {h} V0 H{w / 2} V{h}" stroke="#fff" stroke-width="16" fill="none" stroke-linecap="round"/></g>')
    return "".join(o)


def arc(p0, p1, k, lift):
    """Point on a lob from p0 to p1 at progress k, lifted `lift` px at the top; returns (x, y, height 0..1)."""
    hgt = 4 * k * (1 - k)
    return p0[0] + (p1[0] - p0[0]) * k, p0[1] + (p1[1] - p0[1]) * k - lift * hgt, hgt


def s0(t, a, W, D):  # dotted lob draws itself; "40 m" board on "cuarenta"; Nayim celebrates on "último"
    tc, tu = wa(W, ["cuarenta", "40"], D * 0.45), wa(W, ["último", "ultimo"], D * 0.8)
    out = ""
    k = min(1, max(0, t / (D * 0.9)))
    for i in range(int(k * 18)):
        x, y, _ = arc((140, 1180), (960, 1060), i / 18, 360)
        out += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="9" fill="#ffd60a" opacity=".8"/>'
    bx, by, hg = arc((140, 1180), (960, 1060), k, 360)
    out += ball_svg(bx, by, 40 + 25 * hg, rot=t * 300)
    if t >= tc:
        out += board(540, 1000, "40 m", 0.3 + 0.7 * ease((t - tc) / 0.3), w=460)
    win = t >= tu
    ph = math.sin(t * 9)
    out += player(540, 1380 - (abs(math.sin(t * 5)) * 70 if win else 6 * math.sin(t * 6)), 0.85,
                  pose="celebrate" if win else "stand", face="joy" if win else ("shock" if t >= tc else "smile"),
                  mouth=m(a), hands=((-185, -110 - 40 * ph), (185, -110 + 40 * ph)) if win else None, **NAYIM, **ZAR)
    return out


def s1(t, a, W, D):  # scoreboard lights 1-1 on "uno"; two players face off below
    tu = wa(W, ["uno", "1"], D * 0.8)
    show = t >= tu
    out = bg_scoreboard("ZARAGOZA", "ARSENAL", "1" if show else "–", "1" if show else "–", "#1d4fa8", "#d62828",
                        "Final de la Recopa · París")
    out += f'<rect width="1080" height="1920" fill="#fff" opacity="{max(0, 0.35 - (t - tu) * 1.5) if show else 0:.2f}"/>'
    out += player(300, 1500 + 6 * math.sin(t * 6), 0.55, face="smile", mouth=m(a), **NAYIM, **ZAR)
    out += player(780, 1500 + 6 * math.sin(t * 6 + 1), 0.55, flip=True, face="shock" if show else "smile", **ARSP)
    out += ball_svg(540, 1700, 45, rot=t * 120)
    return out


def s2(t, a, W, D):  # keeper off his line, ring on "portero"; Nayim shoots on "chutó"
    tp, tc = wa(W, ["portero"], D * 0.5), wa(W, ["chutó", "chuto", "chut"], D * 0.75)
    out = goal(540, 700, 520, 170)
    gk_y = 1010
    if t >= tp:
        r = 150 + 12 * math.sin(t * 10)
        out += (f'<circle cx="540" cy="{gk_y - 20}" r="{r:.0f}" fill="none" stroke="#ffd60a" stroke-width="10" stroke-dasharray="26 16"/>'
                f'<text x="820" y="{gk_y - 40}" {FONT} font-size="44" fill="#ffd60a" stroke="#111" stroke-width="3">¡FUERA!</text>')
    out += player(540, gk_y, 0.45, face="shock" if t >= tc else "smile", **SEAMAN)
    kick = t >= tc
    out += player(800, 1420, 0.65, flip=True, face="joy" if kick else "smile", mouth=m(a), tilt=-8 if kick else 0,
                  hands=((-150, 180), (170, -60)) if kick else None, **NAYIM, **ZAR)
    if kick:
        k = min(1, (t - tc) / 1.2)
        bx, by, hg = arc((760, 1730), (560, 760), k, 420)
        out += ball_svg(bx, by, 34 + 30 * hg, rot=t * 400)
    else:
        out += ball_svg(760, 1730, 34)
    return out


def s3(t, a, W, D):  # ball drops into the net on "voló"; trophy + Nayim celebrating on "Recopa"
    tv, tr = wa(W, ["voló", "volo"], D * 0.2), wa(W, ["recopa"], D * 0.8)
    out = confetti_fall(t, 17) if t >= tr else ""
    out += goal(540, 760, 700, 300)
    k = min(1, max(0, (t - tv) / 0.9))
    bx, by = 980 - 300 * ease(k), 720 + 220 * ease(k)
    jump = t >= tv
    out += player(540, 1200 - (60 * math.sin(min(1, (t - tv) / 0.6) * math.pi) if jump else 0), 0.5,
                  face="shock" if jump else "smile", tilt=-12 if jump else 0,
                  hands=((-150, 240), (160, -230)) if jump else None, **SEAMAN)
    out += ball_svg(bx, by, 48, rot=t * 300)
    if t >= tr:
        kt = ease((t - tr) / 0.35)
        out += trophy(830, 1690, 0.2 + 0.55 * kt, label="1995")
    cel = t >= tr
    ph = math.sin(t * 9)
    out += player(250, 1460 - (abs(math.sin(t * 5)) * 80 if cel else 0), 0.6, pose="celebrate" if cel else "stand",
                  face="joy", mouth=m(a), hands=((-185, -110 - 40 * ph), (185, -110 + 40 * ph)) if cel else None,
                  **NAYIM, **ZAR)
    return out


def s4(t, a, W, D):  # "EX TOTTENHAM" board and kit swap on "Tottenham"; Arsenal player shocked on "rival"
    tt, tr = wa(W, ["tottenham", "tótenam", "totenham"], D * 0.55), wa(W, ["rival"], D * 0.8)
    out = ""
    spurs = t >= tt
    if spurs:
        out += board(540, 820, "EX TOTTENHAM", 0.3 + 0.6 * ease((t - tt) / 0.3), col="#ffffff", w=860, fs=96)
    kit = SPURS if spurs else ZAR
    out += player(320, 1380 + 6 * math.sin(t * 6), 0.75, face="joy" if spurs else "smile", mouth=m(a),
                  hands=((-150, 240), (170, -130)) if spurs else None, **NAYIM, **kit)
    if t >= tr:
        x = 1300 - 520 * ease((t - tr) / 0.5)
        out += player(x, 1400, 0.72, flip=True, face="shock", hands=((-160, -150), (160, -150)), **ARSP)
    return out


def s5(t, a, W, D):  # CTA: bouncing, squashing ball
    by = 1450 - abs(math.sin(t * 4)) * 300; sq = 1 - 0.15 * max(0, 1 - abs(math.sin(t * 4)) * 6)
    return confetti_fall(t, 44, 80) + f'<g transform="translate(540,{by:.0f}) scale({1 / sq:.2f},{sq:.2f})">{ball_svg(0, 0, 150, rot=t * 120)}</g>'


SCENES = [
    dict(bg=bg_stadium(seed=8), fn=s0, h="Un gol de 40 metros", sub="¡en el último minuto!"),
    dict(bg='<rect width="1080" height="1920" fill="#05060a"/>', fn=s1, big="1995", h="Final de la Recopa"),
    dict(bg=bg_pitch(), fn=s2, h="Seaman, adelantado", sub="Fin de la prórroga"),
    dict(bg=bg_stadium(seed=21), fn=s3, h="¡Golazo de Nayim!", sub="El Zaragoza gana la Recopa"),
    dict(bg=bg_room(wall="#dbe7ff", floor="#9aa3c0"), fn=s4, h="Nayim venía del Tottenham", sub="El gran rival del Arsenal"),
    dict(bg=bg_stadium(seed=35), fn=s5, h="¿A que no lo sabías?", sub="Sígueme: una curiosidad cada día"),
]

META = dict(
    title="El gol desde 40 metros que ganó una final",
    thumb="ÚLTIMO SEGUNDO",
    description="10 de mayo de 1995, Parque de los Príncipes de París. Final de la Recopa entre el Real Zaragoza y el "
                "Arsenal, vigente campeón. Con 1-1 y la prórroga a punto de acabar, Nayim ve adelantado a David Seaman "
                "y le marca por encima desde unos 40 metros. El Zaragoza gana la Recopa... y Nayim había jugado en el "
                "Tottenham, el gran rival del Arsenal. ¿A que no lo sabías? #shorts #futbol #curiosidades #realzaragoza "
                "#nayim #recopa",
    tags=["fútbol", "curiosidades", "Nayim", "Real Zaragoza", "Arsenal", "Recopa 1995", "gol de Nayim",
          "David Seaman", "golazos", "historia del fútbol", "shorts"],
    made_for_kids=False,
)

facts = [
    ("Final de la Recopa 1994-95: 10-05-1995, Parque de los Príncipes (París), Real Zaragoza 2-1 Arsenal tras "
     "prórroga; el Arsenal era el vigente campeón (ganó la Recopa 1994 al Parma)",
     "UEFA.com '1994/95: Nayim's bolt from the blue sinks Arsenal'; Wikipedia '1995 UEFA Cup Winners' Cup final' "
     "(punto de partida); Vavel ES '20 aniversario de la Recopa: el gol de Nayim' (08-05-2015); "
     "UEFA.com '1993/94: Arsenal frustrate Parma's double hopes'",
     "pendiente"),
    ("Empate 1-1 al final del tiempo reglamentario (Hartson empató para el Arsenal) y se fue a la prórroga",
     "UEFA.com '1994/95: Nayim's bolt from the blue sinks Arsenal'; Libertad Digital 'Zaragoza-Arsenal 1995: la "
     "noche mágica de un equipo de ensueño' (08-05-2020)",
     "pendiente"),
    ("En el último minuto de la prórroga Nayim vio adelantado a Seaman y le marcó por encima desde unos 40 metros, "
     "cerca de la banda derecha (fuentes: 40 m UEFA; 40-45 yardas otras)",
     "UEFA.com (misma pieza: 'astonishing lob from the right-hand touchline', 'some 40 metres'); FourFourTwo 'The "
     "Greatest Goal I Ever Saw... Nayim from the halfway line, 1995'; Vavel ES (minuto 119); UEFA.com 'Nayim was "
     "looking at Seaman the whole night'",
     "pendiente"),
    ("Nayim había jugado antes en el Tottenham Hotspur, el gran rival del Arsenal (derbi del norte de Londres)",
     "UEFA.com ('a former Tottenham Hotspur FC player'); The National (23-01-2026) 'Nayim on that goal v Arsenal'; "
     "FourFourTwo (misma pieza)",
     "pendiente"),
]
