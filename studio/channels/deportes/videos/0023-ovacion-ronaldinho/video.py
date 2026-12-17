"""CURIOSIDAD #23 — El Bernabéu aplaude a Ronaldinho (Real Madrid 0-3 FC Barcelona, Liga, 19-11-2005).

Hecho histórico cerrado. Eto'o abre el marcador en la primera parte (pase de Messi, 18 años) y Ronaldinho marca el
0-2 y el 0-3 (min. 59 y 77) en jugadas individuales por la izquierda. Parte del público madridista se pone en pie y
le aplaude. El único precedente de un jugador del Barça ovacionado así en el Bernabéu era Maradona, el 26-06-1983
(vuelta de la final de la Copa de la Liga).
Evitado en voz: el momento exacto de la ovación (FC Barcelona la sitúa al final; Sky Italia/Sportskeeda tras el 0-3
o en su salida: se dice solo "tras su segundo gol, parte de la afición se levantó"), los nombres de los defensas
(Sergio Ramos) y el Balón de Oro de ese mes.
Fonética: "Ronaldiño" en LINES (Kokoro leería "nh" separado); en pantalla va "Ronaldinho".

Gancho (/yt-script hookscore, 2026-12-17, puntuador calibrado en inglés): "¡El estadio del Real Madrid se puso en
pie... para aplaudir a un jugador del Barça!" = 36/100 (WEAK, en línea con los anteriores del canal).
Título + portada (/yt-package title.py, 2026-12-17): "Ronaldinho, aplaudido en el Bernabéu" + "0-3" = 94/100
(36 caracteres). Alternativa: "El Bernabéu aplaudió a un jugador del Barça" + "0-3" = 80/100 (corte en móvil).
"""
import math
from art import player, person, ball_svg, bg_stadium, bg_pitch, bg_scoreboard, confetti
from core import ease, wt, confetti_fall

TAG = "CURIOSIDAD #23"

LINES = [
    "¡El estadio del Real Madrid se puso en pie... para aplaudir a un jugador del Barça!",
    "Fue en noviembre de dos mil cinco, en el Bernabéu. El Barça ganó cero a tres.",
    "Ronaldiño marcó dos golazos, regateando a la defensa del Madrid.",
    "Y tras su segundo gol, parte de la afición madridista se levantó... y le aplaudió.",
    "Antes, solo un jugador del Barça había recibido esa ovación allí: Maradona, en mil novecientos ochenta y tres.",
    "¿A que no lo sabías? ¡Sígueme para una curiosidad de fútbol cada día!",
]

# Camisetas genéricas sin escudos ni patrocinadores.
DINHO = dict(skin="brown", hair="curly", haircol="#1a120b", shirt="#a50044", shirt2="#004d98", stripes=True,
             shorts="#004d98", num="10", numcol="#ffd60a")
MAD = dict(skin="light", hair="short", haircol="#3b2a1e", shirt="#ffffff", shorts="#ffffff", num="4", numcol="#1d3c8f")
DIEGO = dict(skin="tan", hair="curly", haircol="#111111", shirt="#a50044", shirt2="#004d98", stripes=True,
             shorts="#004d98", num="10", numcol="#ffffff")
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


def fans(t, up=0.0, n=7, y=1560, clap=False):
    """Row of white-shirted fans; `up` 0-1 makes them stand, `clap` animates the hands together."""
    out = ""
    for i in range(n):
        x = 90 + i * 150
        dy = 120 * (1 - up)
        if clap and up > 0.5:
            c = abs(math.sin(t * 9 + i))
            h = ((-40 - 60 * c, -40), (40 + 60 * c, -40))
        else:
            h = None
        out += person(x, y + dy, 0.32, skin=["light", "tan", "light", "brown", "light", "tan", "light"][i % 7],
                      hair=["short", "slick", "buzz", "curly"][i % 4], shirt="#ffffff", pants="#2b2d42",
                      face="smile" if up > 0.5 else "sad", hands=h)
    return out


def s0(t, a, W, D):  # Dinho talks; the crowd stands and claps on "pie" / "aplaudir"
    tp = wa(W, ["pie"], D * 0.4)
    up = 0.0 if t < tp else ease((t - tp) / 0.5)
    out = player(540, 1080, 0.5, face="joy", mouth=m(a), pose="celebrate", **DINHO)
    out += fans(t, up, clap=True)
    return out


def s1(t, a, W, D):  # date board on "dos mil", score board on "tres"
    td, ts = wa(W, ["dos", "2005", "mil"], D * 0.3), wa(W, ["tres", "0-3", "3"], D * 0.85)
    out = ""
    if t >= td:
        out += board(540, 1000, "19-11-2005", 0.3 + 0.7 * ease((t - td) / 0.3), w=820)
    if t >= ts:
        out += board(540, 1290, "0 - 3", 0.3 + 0.7 * ease((t - ts) / 0.3), col="#ffffff", w=560, fs=130)
    out += player(260, 1480, 0.5, face="joy" if t >= ts else "smile", mouth=m(a), **DINHO)
    out += player(820, 1480, 0.5, face="sad" if t >= ts else "smile", flip=True, **MAD)
    return out


def s2(t, a, W, D):  # dribble: Dinho runs right past two defenders, the ball follows; "x2" on "dos"
    t2 = wa(W, ["dos", "golazos"], D * 0.3)
    k = min(1.0, t / max(1.0, D * 0.9))
    x = 180 + 620 * ease(k)
    out = player(560, 1300, 0.38, face="shock" if x > 520 else "smile", flip=True, tilt=-12 if x > 560 else 0, **MAD)
    out += player(860, 1300, 0.38, face="shock" if x > 780 else "smile", flip=True, tilt=-12 if x > 820 else 0,
                  **dict(MAD, num="5"))
    out += player(x, 1360, 0.42, face="joy", mouth=m(a), tilt=8 * math.sin(t * 8),
                  hands=((-170, 60), (170, 60)), **DINHO)
    out += ball_svg(x + 110, 1560, 40, rot=t * 400)
    if t >= t2:
        out += board(540, 780, "2 GOLES", 0.3 + 0.6 * ease((t - t2) / 0.3), w=720, fs=120)
    return out


def s3(t, a, W, D):  # the ovation: fans rise on "levantó", clap on "aplaudió"
    tl, tc = wa(W, ["levantó", "levanto"], D * 0.5), wa(W, ["aplaudió", "aplaudio"], D * 0.85)
    up = 0.0 if t < tl else ease((t - tl) / 0.5)
    out = player(540, 980, 0.42, face="joy" if t >= tc else "smile", mouth=m(a),
                 hands=((-170, -120), (170, -120)) if t >= tc else None, **DINHO)
    out += fans(t, up, clap=t >= tc)
    if t >= tc:
        out += board(540, 380, "¡OVACIÓN!", 0.3 + 0.6 * ease((t - tc) / 0.3), w=760, fs=120)
    return out


def s4(t, a, W, D):  # Maradona 1983: the "10" appears on "Maradona", year board on "ochenta"
    tm, ty = wa(W, ["maradona"], D * 0.6), wa(W, ["ochenta", "1983", "tres"], D * 0.9)
    out = ""
    if t >= tm:
        k = ease((t - tm) / 0.4)
        out += player(540, 1260 + 300 * (1 - k), 0.48, face="joy", mouth=m(a), pose="celebrate", **DIEGO)
    else:
        out += board(540, 1100, "¿ANTES?", 0.9, col="#ffffff", w=640, fs=120)
    if t >= ty:
        out += board(540, 560, "1983", 0.3 + 0.7 * ease((t - ty) / 0.3), w=520, fs=130)
    return out


def s5(t, a, W, D):  # CTA: bouncing, squashing ball
    by = 1450 - abs(math.sin(t * 4)) * 300; sq = 1 - 0.15 * max(0, 1 - abs(math.sin(t * 4)) * 6)
    return confetti_fall(t, 46, 80) + f'<g transform="translate(540,{by:.0f}) scale({1 / sq:.2f},{sq:.2f})">{ball_svg(0, 0, 150, rot=t * 120)}</g>'


SCENES = [
    dict(bg=bg_stadium(seed=23), fn=s0, h="Aplausos del rival", sub="El Bernabéu, en pie"),
    dict(bg='<rect width="1080" height="1920" fill="#05060a"/>', fn=s1, big="2005", h="Real Madrid 0-3 Barça", sub="En el Bernabéu"),
    dict(bg=bg_pitch(), fn=s2, h="Ronaldinho", sub="Dos golazos"),
    dict(bg=bg_stadium(night=True, seed=7), fn=s3, h="La ovación", sub="Parte de la afición, en pie"),
    dict(bg=bg_stadium(night=False, seed=83), fn=s4, h="Solo otro antes", sub="Maradona, en 1983"),
    dict(bg=bg_stadium(seed=69), fn=s5, h="¿A que no lo sabías?", sub="Sígueme: una curiosidad cada día"),
]

META = dict(
    title="Ronaldinho, aplaudido en el Bernabéu",
    thumb="0-3",
    description="19 de noviembre de 2005: el Barça gana 0-3 en el Bernabéu y Ronaldinho marca dos golazos. Parte de "
                "la afición del Real Madrid se pone en pie y le aplaude. Antes, solo Maradona, en 1983, había "
                "recibido esa ovación allí con la camiseta del Barça. ¿A que no lo sabías? "
                "#shorts #futbol #curiosidades #ronaldinho #elclasico",
    tags=["fútbol", "curiosidades", "Ronaldinho", "Bernabéu", "El Clásico", "Real Madrid", "FC Barcelona",
          "Maradona", "historia del fútbol", "shorts"],
    made_for_kids=False,
)

facts = [
    ("19-11-2005, Liga, Santiago Bernabéu: Real Madrid 0-3 FC Barcelona (Eto'o y dos de Ronaldinho, min. 59 y 77)",
     "FC Barcelona (fcbarcelona.es, '15 años de un Clásico histórico'); Yahoo Sports 'Iconic Performances'; Sky Italia (19-11-2021)",
     "verificado"),
    ("Los dos goles de Ronaldinho fueron jugadas individuales superando a defensas del Madrid",
     "Sky Italia (dribla a Sergio Ramos en ambos); Planet Football 'forensic analysis'; fcbarcelona.es",
     "verificado"),
    ("Parte del público madridista se puso en pie y aplaudió a Ronaldinho (momento exacto discrepa: final del partido "
     "según FCB; tras el 0-3 o su salida según Sky Italia/Sportskeeda)",
     "fcbarcelona.com 'On this day'; Goal Italia; Sky Italia; Sportskeeda",
     "verificado"),
    ("Único precedente: Maradona, ovacionado en el Bernabéu con el Barça el 26-06-1983 (vuelta final Copa de la Liga)",
     "FIFA.com 'Applauding the enemy'; Sportskeeda; Trivela",
     "verificado"),
]
