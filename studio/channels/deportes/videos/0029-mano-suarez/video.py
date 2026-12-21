"""HISTORIAS DE LOS MUNDIALES #29 — Luis Suárez para un gol con la mano en la línea (Uruguay-Ghana, Mundial 2010).

Hecho histórico cerrado. 02-07-2010, Soccer City (Johannesburgo), cuartos de final: Uruguay 1-1 Ghana tras la prórroga.
En la última jugada de la prórroga Suárez saca con las manos sobre la línea un remate de Ghana: roja y penalti.
Asamoah Gyan lo estrella en el larguero; Suárez lo celebra camino del vestuario. En la tanda Uruguay gana 4-2 y el
último lo marca Sebastián Abreu picándolo a lo Panenka. Uruguay pasa a semifinales.
Evitado en voz: quién remató (Adiyiah, tras un remate previo de Appiah según fuente), minutos exactos, goleadores del
1-1, la frase "la mano de Dios es mía" y que Ghana habría sido la primera semifinalista africana.
Fonética en LINES: "Gana" (Ghana), "Asamóa Yan" (Asamoah Gyan); en pantalla, nombres originales.

CRECIMIENTO.md (tanda 21/12/2026). yt-dlp (21/12): "mano de Suárez Ghana" es de lo que más rinde en el nicho
(13,4M, 360k, 180k vistas en búsqueda) frente a Iniesta 2010 (los vídeos grandes son de FIFA, con clips) -> Suárez.
Ganchos (hookscore.py, puntuador calibrado en inglés: todo sale WEAK, se decide a mano):
  1. "¡Paró un gol con la mano... y fue héroe!"       36  (contradicción)  <- ELEGIDO: 8 palabras, la promesa entera,
     y el bucle cierra con "Porque aquel día, Suárez paró...".
  2. "¡Lo expulsaron... y lo celebró como un gol!"     34  (contradicción, pero no dice qué hizo)
  3. "¿Salvarías a tu país con la mano en la línea?"  34  (pregunta con conflicto; menos inmediata)
Bucle: la última frase acaba en "Porque aquel día, Suárez paró..." y el vídeo vuelve al gancho; la escena final
repite la imagen del gancho (portería + manos + balón parado en la línea).
Título + portada (title.py, 100/100): "Suárez, Mundial 2010: la mano MÁS polémica" + "#29 ¿HÉROE?".
"""
import math
from art import player, ball_svg, bg_stadium, bg_pitch, bg_scoreboard
from core import ease, wt, confetti_fall

TAG = "MUNDIALES #29"

LINES = [
    "¡Paró un gol con la mano... y fue héroe!",
    "Mundial de Sudáfrica dos mil diez, cuartos: Uruguay y Gana, uno a uno, al final de la prórroga.",
    "Gana remata a puerta... y Luis Suárez la saca con las manos sobre la línea. ¡Roja y penalti!",
    "Asamóa Yan lo tira... ¡al larguero! Y Suárez lo celebra camino del vestuario.",
    "En los penaltis, Abreu la pica a lo Panenka: Uruguay gana cuatro a dos y pasa a semifinales.",
    "¿Trampa o lo habrías hecho tú? Comenta y sígueme. Porque aquel día, Suárez paró...",
]

FONT = 'font-family="DejaVu Sans" font-weight="bold" text-anchor="middle"'
# Camisetas genéricas sin escudos (aquel día Uruguay de celeste y Ghana de blanco).
SUA = dict(skin="light", hair="short", haircol="#1a120b", shirt="#6cb4ee", shorts="#111111", num="9", numcol="#111111")
ABR = dict(skin="light", hair="slick", haircol="#1a120b", shirt="#6cb4ee", shorts="#111111", num="13", numcol="#111111")
GHA = dict(skin="dark", hair="buzz", haircol="#111111", shirt="#ffffff", shorts="#ffffff", num="3", numcol="#111111")
GHB = dict(skin="dark", hair="short", haircol="#111111", shirt="#ffffff", shorts="#ffffff", num="", numcol="#111111")


def wa(W, keys, default):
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


def goal(x, y, s=1.0):
    """Simple white goal frame with net, centred at the goal line (x, y = bottom centre)."""
    net = "".join(f'<path d="M{-300 + i * 40} -300 v300" stroke="#ffffff" stroke-width="3" opacity=".45"/>' for i in range(16))
    net += "".join(f'<path d="M-300 {-300 + j * 40} h600" stroke="#ffffff" stroke-width="3" opacity=".45"/>' for j in range(8))
    return (f'<g transform="translate({x},{y}) scale({s:.2f})">{net}<path d="M-300 0 V-300 H300 V0" fill="none" '
            f'stroke="#ffffff" stroke-width="18" stroke-linejoin="round"/><path d="M-360 0 H360" stroke="#ffffff" stroke-width="8"/></g>')


def card(x, y, s=1.0, col="#e63946"):
    return f'<g transform="translate({x},{y}) scale({s:.2f}) rotate(-12)"><rect x="-55" y="-80" width="110" height="160" rx="12" fill="{col}" stroke="#111" stroke-width="6"/></g>'


def save_pose(t, a, x=540, y=1560, face="shock"):
    """Suárez on the line, both hands up, ball stopped against his hands."""
    out = goal(540, 1640, 1.25)
    out += player(x, y, 0.42, face=face, mouth=m(a), hands=((-170, -150), (170, -150)), **SUA)
    return out + ball_svg(x + 95, y - 150 + 6 * math.sin(t * 8), 44, rot=t * 60)


def s0(t, a, W, D):  # hook: goal + Suárez stops the ball with his hands; "¿HÉROE?" pops on "héroe"
    th = wa(W, ["héroe", "heroe"], D * 0.75)
    out = save_pose(t, a)
    out += board(540, 820, "SUÁREZ · 2010", 0.85, col="#ffffff", w=980, fs=100)
    if t >= th:
        out += board(540, 1030, "¿Y FUE HÉROE?", 0.3 + 0.5 * ease((t - th) / 0.3), w=900, fs=100)
    return out


def s1(t, a, W, D):  # scoreboard URU 1-1 GHA; players face off; "120'" pops on "prórroga"
    tp = wa(W, ["prórroga", "prorroga"], D * 0.8)
    out = player(280, 1620, 0.44, face="smile", mouth=m(a), **SUA)
    out += player(800, 1620, 0.44, face="smile", flip=True, **GHA)
    if t >= tp:
        out += board(540, 1300, "MIN. 120", 0.3 + 0.45 * ease((t - tp) / 0.3), col="#ffffff", w=640, fs=110)
    return out


def s2(t, a, W, D):  # header towards goal; Suárez blocks with hands on "manos"; red card on "roja"
    tm, tr = wa(W, ["manos"], D * 0.55), wa(W, ["roja"], D * 0.85)
    out = goal(540, 1640, 1.25)
    k = ease(t / max(0.4, tm)) if t < tm else 1.0
    out += player(880, 1560, 0.38, face="joy" if t < tm else "shock", flip=True, **GHB)
    out += player(500, 1560, 0.42, face="shock", mouth=m(a),
                  hands=((-170, -150), (170, -150)) if t >= tm else None, **SUA)
    bx, by = 860 - 260 * k, 1150 + 260 * k
    out += ball_svg(bx, by, 44, rot=t * 300)
    if t >= tr:
        out += card(860, 900, 0.4 + 0.6 * ease((t - tr) / 0.3))
        out += board(420, 900, "PENALTI", 0.75, col="#ffffff", w=620, fs=100)
    return out


def s3(t, a, W, D):  # Gyan shoots, ball hits the crossbar on "larguero"; Suárez celebrates by the tunnel
    tl, tc = wa(W, ["larguero"], D * 0.4), wa(W, ["celebra"], D * 0.7)
    out = goal(540, 1300, 1.0)
    k = ease(t / max(0.4, tl)) if t < tl else 1.0
    if t < tl:
        bx, by = 540, 1760 - 760 * k
    else:
        q = min(1.0, (t - tl) / 0.8)
        bx, by = 540 + 380 * q, 1000 - 200 * q + 500 * q * q
    out += player(540, 1700, 0.34, face="smile" if t < tl else "shock", mouth=m(a) if t < tc else None, flip=True, **GHA)
    out += ball_svg(bx, by, 40, rot=t * 300)
    if tl <= t < tc:
        out += board(540, 700, "¡AL LARGUERO!", 0.3 + 0.55 * ease((t - tl) / 0.3), w=960, fs=104)
    if t >= tc:
        out += board(540, 700, "SUÁREZ LO CELEBRA", 0.82, col="#6cb4ee", w=1180, fs=84)
        out += player(200, 1720, 0.3, face="joy", mouth=m(a), pose="celebrate", tilt=8 * math.sin(t * 9), **SUA)
    return out


def s4(t, a, W, D):  # shootout: Abreu chips it (ball loops) on "pica"; "4-2" + confetti on "cuatro"
    tp, tc = wa(W, ["pica"], D * 0.25), wa(W, ["cuatro"], D * 0.6)
    out = ""
    if t >= tc:
        out += confetti_fall(t - tc, 29, 70)
    out += goal(540, 1300, 1.0)
    if t >= tp:
        q = min(1.0, (t - tp) / 0.9)
        out += ball_svg(540, 1650 - 520 * q + 380 * q * q, 38, rot=t * 100)
        out += player(820, 1260, 0.26, face="shock", tilt=-60 * min(1.0, q * 2), flip=True, **GHB)
    else:
        out += player(540, 1260, 0.26, face="smile", flip=True, **GHB)
    out += player(260, 1700, 0.36, face="joy" if t >= tc else "smile", mouth=m(a),
                  pose="celebrate" if t >= tc else "stand", **ABR)
    out += board(540, 700, "¡A LO PANENKA!" if t < tc else "URUGUAY 4-2", 0.82, w=980, fs=100)
    return out


def s5(t, a, W, D):  # CTA + loop: same image as the hook (hands on the line)
    out = save_pose(t, a, face="smile")
    return out + board(540, 860, "¿TRAMPA O HÉROE?", 0.85, w=1100, fs=96)


SCENES = [
    dict(bg=bg_stadium(night=True, seed=29), fn=s0, h="¡Paró un gol con la mano!", sub="Y en su país, héroe"),
    dict(bg=bg_scoreboard("URUGUAY", "GHANA", "1", "1", "#6cb4ee", "#111111", note="CUARTOS · SUDÁFRICA 2010"), fn=s1,
         h="Mundial de Sudáfrica 2010", sub="Uruguay vs Ghana"),
    dict(bg=bg_pitch(), fn=s2, h="La mano de Suárez", sub="Roja y penalti"),
    dict(bg=bg_stadium(night=True, seed=120), fn=s3, h="El penalti de Gyan", sub="La última jugada"),
    dict(bg=bg_stadium(night=False, seed=2010), fn=s4, h="La tanda de penaltis", sub="Abreu decide"),
    dict(bg=bg_stadium(night=True, seed=7), fn=s5, h="¿Trampa o héroe?", sub="Comenta y sígueme"),
]

META = dict(
    title="Suárez, Mundial 2010: la mano MÁS polémica",
    thumb="#29 ¿HÉROE?",
    description="Luis Suárez, Mundial 2010: en cuartos contra Ghana paró un gol con la mano en la última jugada, Gyan falló "
                "el penalti y Uruguay pasó. Historias de los Mundiales #29.\n#shorts #suarez #mundial #uruguay #futbol",
    tags=["Luis Suárez", "mano de Suárez", "Uruguay Ghana 2010", "Mundial 2010", "Asamoah Gyan", "Abreu Panenka",
          "Historias de los Mundiales", "curiosidades fútbol", "shorts"],
    pinned="¿Trampa o lo habrías hecho tú? Esta noche, Locuras del fútbol #30. Sígueme para no perdértelo.",
    related="Historias de los Mundiales #27 (la Mano de Dios de Maradona) o la recopilación '24 curiosidades del fútbol'",
    made_for_kids=False,
)

facts = [
    ("02-07-2010, Soccer City (Johannesburgo), cuartos del Mundial: Uruguay-Ghana, 1-1 tras la prórroga",
     "11v11 ('Uruguay v Ghana, 02 July 2010'); ESPN Africa ('FIFA World Cup Classic Clashes - Ghana vs Uruguay, 2010'); "
     "SI.com (2020) (vía buscador, 21/12)",
     "verificado"),
    ("En la última jugada de la prórroga Suárez para con las manos sobre la línea un remate a gol: roja y penalti",
     "SI.com ('Luis Suárez handball Uruguay Ghana 2010'); Goal.com ('Ghana vs Uruguay: Suárez handball explained'); "
     "Mail & Guardian ('The second hand of God') (vía buscador)",
     "verificado"),
    ("Asamoah Gyan estrella el penalti en el larguero; Suárez lo celebra camino del vestuario/túnel",
     "FourFourTwo (entrevista a Gyan); ESPN Africa; SI.com (vía buscador)",
     "verificado"),
    ("Uruguay gana la tanda 4-2; el último lo marca Abreu a lo Panenka; Uruguay pasa a semifinales",
     "ESPN Africa; Ghanasoccernet ('My favourite game: Uruguay v Ghana'); Mail & Guardian (vía buscador)",
     "verificado"),
]
