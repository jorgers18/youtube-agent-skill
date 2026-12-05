"""CURIOSIDAD #7 — Dinamarca gana la Eurocopa de 1992 sin haberse clasificado (sustituyó a Yugoslavia).

Hecho histórico cerrado. Yugoslavia ganó el grupo 4 de clasificación; la Resolución 757 de la ONU (30-05-1992) la
vetó y la UEFA la excluyó a diez días del torneo (empezaba el 10-06-1992). Entró Dinamarca, segunda de ese grupo.
Semifinal: Holanda (campeona de la Euro 88) 2-2, Dinamarca 5-4 en penaltis. Final (Gotemburgo, 26-06-1992):
Dinamarca 2-0 Alemania (campeona del mundo en 1990), goles de John Jensen y Kim Vilfort.
Se evita el mito de "estaban de vacaciones en la playa" (exagerado según varios jugadores).

Gancho (/yt-script hookscore, 2026-12-05): "¡No se clasificaron para la Eurocopa... y la ganaron!" = 34/100 (WEAK;
puntuador calibrado en inglés; alternativas "¡Ganaron la Eurocopa sin clasificarse! Y les avisaron diez días
antes." = 35 y "¡Esta selección ganó la Eurocopa sin haberse clasificado!" = 34). Se queda el más corto y rotundo.
Título + portada (/yt-package title.py, 2026-12-05): "No se clasificó y ganó la Eurocopa (Dinamarca 92)" +
"DE REBOTE" = 98/100 (49 caracteres; aviso: en móvil se corta en "...Eurocopa"). "Ganó la Eurocopa sin
clasificarse: Dinamarca 1992" + "SIN CLASIFICAR" = 80 (portada repetía "sin").
"""
import math
from art import player, ball_svg, trophy, bg_stadium, bg_pitch, bg_scoreboard, bg_trophyroom
from core import ease, wt, confetti_fall
from kits import GER, NED

TAG = "CURIOSIDAD #7"

LINES = [
    "¡No se clasificaron para la Eurocopa... y la ganaron!",
    "Eurocopa de mil novecientos noventa y dos, en Suecia. Dinamarca quedó segunda en su grupo.",
    "Pero Yugoslavia, la primera, fue excluida por la guerra pocos días antes del torneo.",
    "Dinamarca entró en su lugar, ¡y eliminó a Holanda, la campeona, en los penaltis!",
    "En la final ganó dos a cero a Alemania, campeona del mundo. ¡Dinamarca, campeona de Europa!",
    "¿A que no lo sabías? ¡Sígueme para una curiosidad de fútbol cada día!",
]

# Colores de selección, sin escudos ni letras
DEN = dict(shirt="#c8102e", shorts="#ffffff", numcol="#ffffff")                    # rojo y blanco
YUG = dict(shirt="#1d3c8f", shirt2="#ffffff", shorts="#ffffff", numcol="#ffffff")  # azul y blanco
LAUDRUP = dict(skin="light", hair="short", haircol="#c9a15b", num="11", **DEN)
JENSEN = dict(skin="light", hair="buzz", haircol="#6b4a2b", num="7", **DEN)
YUGP = dict(skin="light", hair="curly", haircol="#2b1d14", num="10", **YUG)
NEDP = dict(skin="tan", hair="short", haircol="#111", num="9", **NED)
GERP = dict(skin="light", hair="short", haircol="#8a6a3a", num="18", **GER)
FONT = 'font-family="DejaVu Sans" font-weight="bold" text-anchor="middle"'


def wa(W, keys, default):
    """First time any of `keys` is said (Whisper writes numbers as digits, so pass both forms)."""
    for k in keys:
        s = wt(W, k, None)
        if s is not None:
            return s
    return default


def stamp(x, y, k, txt, col="#e63946", rot=-12):
    return (f'<g transform="translate({x},{y}) rotate({rot}) scale({1.6 - 0.6 * k:.2f})" opacity="{k:.2f}">'
            f'<rect x="-270" y="-60" width="540" height="110" rx="18" fill="none" stroke="{col}" stroke-width="12"/>'
            f'<text x="0" y="18" {FONT} font-size="48" fill="{col}">{txt}</text></g>')


def s0(t, a, W, D):  # "NO CLASIFICADA" stamp on "clasificaron"; trophy pops + confetti on "ganaron"
    tc, tg = wt(W, "clasific", D * 0.3), wt(W, "ganaron", D * 0.75)
    won = t >= tg
    out = confetti_fall(t, 7) if won else ""
    if t >= tc and not won:
        out += stamp(540, 860, ease((t - tc) / 0.25), "NO CLASIFICADA")
    if won:
        k = ease((t - tg) / 0.35)
        out += trophy(790, 1420 - 30 * math.sin(t * 4), 0.6 + 0.6 * k)
    return out + player(330, 1300 - (abs(math.sin(t * 5)) * 70 if won else 0), 0.95,
                        pose="celebrate" if won else "stand", face="joy" if won else "shock",
                        mouth=a if a > 0.05 else None, **LAUDRUP)


def table_row(y, pos, name, col, hl):
    fill = "#ffd60a" if hl else "#ffffff"
    return (f'<rect x="140" y="{y}" width="800" height="110" rx="18" fill="{fill}" stroke="#111" stroke-width="6"/>'
            f'<rect x="160" y="{y + 20}" width="70" height="70" rx="12" fill="{col}"/>'
            f'<text x="195" y="{y + 75}" {FONT} font-size="50" fill="#fff">{pos}</text>'
            f'<text x="270" y="{y + 75}" font-family="DejaVu Sans" font-weight="bold" font-size="56" fill="#111">{name}</text>')


def s1(t, a, W, D):  # group table drops in; Denmark row lights up on "segunda"
    ts = wt(W, "segunda", D * 0.8)
    k = ease(t / 0.5)
    tab = (f'<g transform="translate(0,{-200 * (1 - k):.0f})" opacity="{k:.2f}">'
           + table_row(980, "1", "YUGOSLAVIA", "#1d3c8f", False) + table_row(1110, "2", "DINAMARCA", "#c8102e", t >= ts) + '</g>')
    return tab + player(540, 1420 + 8 * math.sin(t * 5), 0.7, face="joy" if t >= ts else "smile",
                        mouth=a if a > 0.05 else None, hands=((-150, 240), (165 + 20 * math.sin(t * 14), -120)) if t >= ts else None,
                        **LAUDRUP)


def s2(t, a, W, D):  # Yugoslav player walks off on "excluida"; "10 DÍAS" calendar pops on "diez"
    te, td = wt(W, "exclu", D * 0.4), wa(W, ["diez", "10"], D * 0.4)
    gone = t >= te
    x = 620 + (260 * ease((t - te) / 1.5) if gone else 0)
    out = player(x, 1300 + 6 * math.sin(t * 6), 0.85, flip=gone, pose="sad" if gone else "stand",
                 face="sad" if gone else "smile", mouth=a if (a > 0.05 and not gone) else None, **YUGP)
    if t >= td:
        k = ease((t - td) / 0.3)
        out += (f'<g transform="translate(250,1100) scale({0.3 + 0.7 * k:.2f})">'
                f'<rect x="-150" y="-150" width="300" height="300" rx="26" fill="#fff" stroke="#111" stroke-width="8"/>'
                f'<rect x="-150" y="-150" width="300" height="80" rx="26" fill="#e63946"/>'
                f'<text x="0" y="60" {FONT} font-size="140" fill="#111">10</text>'
                f'<text x="0" y="125" {FONT} font-size="44" fill="#111">DÍAS</text></g>')
    return out


def s3(t, a, W, D):  # penalty: ball flies in on "penaltis"; Dane celebrates, Dutch player sad
    tp = wt(W, "penal", D * 0.7)
    scored = t >= tp
    k = ease((t - tp) / 0.5) if scored else 0
    goal = ('<g stroke="#fff" stroke-width="14" fill="none"><path d="M240 1000 V760 H840 V1000"/></g>'
            '<g stroke="#fff" stroke-width="3" opacity=".5">' + "".join(f'<line x1="{x}" y1="760" x2="{x}" y2="1000"/>' for x in range(270, 840, 40)) + '</g>')
    ball = ball_svg(540 + 200 * k, 1700 - 820 * k, 60 - 15 * k, rot=t * 300)
    ph = math.sin(t * 9)
    return (goal + (confetti_fall(t, 9) if scored else "") + ball
            + player(300, 1400 - (abs(math.sin(t * 4.5)) * 90 if scored else 0), 0.8,
                     pose="celebrate" if scored else "stand", face="joy" if scored else "smile",
                     mouth=a if a > 0.05 else None,
                     hands=((-185, -110 - 40 * ph), (185, -110 + 40 * ph)) if scored else None, **JENSEN)
            + player(800, 1400, 0.8, flip=True, pose="sad" if scored else "stand", face="sad" if scored else "smile", **NEDP))


def s4(t, a, W, D):  # scoreboard shows 2-0 on "dos"; trophy + confetti on "Europa"
    tr, te = wa(W, ["dos", "2"], D * 0.25), wt(W, "europa", D * 0.8)
    show = t >= tr
    sb = bg_scoreboard("DINAMARCA", "ALEMANIA", "2" if show else "–", "0" if show else "–", "#c8102e", "#333333",
                       "Final · Eurocopa 1992")
    flash = f'<rect width="1080" height="1920" fill="#fff" opacity="{max(0, 0.5 - (t - tr) * 1.5) if show else 0:.2f}"/>'
    out = sb + flash
    if t >= te:
        out += confetti_fall(t, 4) + trophy(540, 1660, 0.5 + 0.2 * ease((t - te) / 0.3))
    return (out + player(230, 1560 - (abs(math.sin(t * 5)) * 50 if show else 0), 0.55, pose="celebrate" if show else "stand",
                         face="joy" if show else "smile", mouth=a if a > 0.05 else None, **LAUDRUP)
            + player(850, 1560, 0.55, flip=True, pose="sad" if show else "stand", face="sad" if show else "smile", **GERP))


def s5(t, a, W, D):  # CTA: bouncing, squashing ball
    by = 1450 - abs(math.sin(t * 4)) * 300; sq = 1 - 0.15 * max(0, 1 - abs(math.sin(t * 4)) * 6)
    return confetti_fall(t, 17, 80) + f'<g transform="translate(540,{by:.0f}) scale({1 / sq:.2f},{sq:.2f})">{ball_svg(0, 0, 150, rot=t * 120)}</g>'


SCENES = [
    dict(bg=bg_trophyroom(), fn=s0, h="Campeona sin clasificarse", sub="DE REBOTE"),
    dict(bg=bg_stadium(seed=5), fn=s1, big="1992", h="Eurocopa de Suecia", sub="Grupo de clasificación"),
    dict(bg=bg_pitch(), fn=s2, h="Yugoslavia, excluida", sub="Sanciones de la ONU por la guerra"),
    dict(bg=bg_stadium(seed=7), fn=s3, h="Semifinal", sub="Dinamarca elimina a Holanda en los penaltis"),
    dict(bg='<rect width="1080" height="1920" fill="#05060a"/>', fn=s4, sub="Dinamarca, campeona de Europa"),
    dict(bg=bg_stadium(seed=12), fn=s5, h="¿A que no lo sabías?", sub="Sígueme: una curiosidad cada día"),
]

META = dict(
    title="No se clasificó y ganó la Eurocopa (Dinamarca 92)",
    thumb="DE REBOTE",
    description="Dinamarca no se clasificó para la Eurocopa de 1992: quedó segunda de su grupo tras Yugoslavia. "
                "Pero Yugoslavia fue excluida por las sanciones de la ONU pocos días antes del torneo, Dinamarca ocupó su "
                "plaza, eliminó a Holanda en los penaltis y ganó la final 2-0 a Alemania, la campeona del mundo. "
                "¿A que no lo sabías? #shorts #futbol #eurocopa #curiosidades #dinamarca",
    tags=["fútbol", "curiosidades", "Eurocopa", "Eurocopa 1992", "Dinamarca", "Yugoslavia", "Alemania",
          "Schmeichel", "Laudrup", "shorts"],
    made_for_kids=False,
)

facts = [
    ("Dinamarca fue segunda del grupo 4 de clasificación de la Euro 92, tras Yugoslavia, y no se clasificó",
     "UEFA.com 'EURO 1992: all you need to know' (uefa.com/uefaeuro/history/news/025a-0eb91faf9bf0-942d69c5a0a8-1000--euro-1992-all-you-need-to-know); "
     "UEFA.com 'Dinamarca sorprende y es campeona' (uefa.com/uefaeuro/history/news/0253-0d7b2f92133a-f5a52946fcba-1000--dinamarca-sorprende-y-es-campeona); "
     "Soccerway ES 'Suecia 1992: los daneses, no clasificados, suplen a Yugoslavia'",
     "verificado 2026-12-05"),
    ("Yugoslavia, excluida por la Resolución 757 de la ONU (30-05-1992) por la guerra; la UEFA la apartó a diez "
     "días del inicio (10-06-1992) y entró Dinamarca",
     "UEFA.com (mismas piezas); Soccerway ES (misma pieza); Wikipedia 'UEFA Euro 1992' (solo apoyo)",
     "verificado 2026-12-05 (en voz: pocos días antes, las fuentes dudan entre 10 y 11)"),
    ("Semifinal: Países Bajos (campeón de la Euro 88) 2-2 Dinamarca, 4-5 en penaltis",
     "UEFA.com informe 'Netherlands vs Denmark' (uefa.com/uefaeuro/match/6097--netherlands-vs-denmark/postmatch/report/); "
     "UEFA.com 'Dinamarca gana en los penaltis'",
     "verificado 2026-12-05"),
    ("Final, Gotemburgo, 26-06-1992: Dinamarca 2-0 Alemania (campeona del mundo en 1990); goles de Jensen y Vilfort",
     "UEFA.com informe 'Denmark vs Germany' (uefa.com/uefaeuro/match/6098--denmark-vs-germany/postmatch/report/); "
     "UEFA.com 'Dinamarca completó su cuento de hadas ante Alemania'; Wikipedia 'UEFA Euro 1992 final' (solo apoyo)",
     "verificado 2026-12-05"),
]
