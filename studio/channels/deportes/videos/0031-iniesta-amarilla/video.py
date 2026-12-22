"""HISTORIAS DE LOS MUNDIALES #31 — Iniesta, el gol de la final de 2010... y la amarilla por quitarse la camiseta.

Hecho histórico cerrado. 11-07-2010, Soccer City (Johannesburgo): España 1-0 Países Bajos tras la prórroga; Iniesta
marca en el minuto 116, se quita la camiseta y debajo lleva "Dani Jarque siempre con nosotros" (capitán del Espanyol,
fallecido en agosto de 2009 a los 26 años). El árbitro le enseña amarilla por quitarse la camiseta. España había
perdido el debut con Suiza (0-1, Durban, 16-06-2010) y fue la primera campeona que perdió su primer partido
(Argentina lo repitió en 2022, por eso no se dice "la única").
Evitado en voz: nombre del árbitro, quién dio el pase, número de amarillas de la final, que Iniesta nunca vio una roja.
Sin fonética especial (nombres españoles; "Países Bajos" se dice tal cual).

CRECIMIENTO.md (tanda 22/12/2026). yt-dlp (22/12): "Iniesta gol final 2010" rinde (672k FIFA, 245k, 171k un canal de
recreaciones animadas, 150k) -> el formato animado funciona con este tema; los grandes son clips de FIFA (no usamos clips).
Ganchos (hookscore.py, calibrado en inglés: todo WEAK, se decide a mano):
  1. "¡Ganó el Mundial... y le sacaron amarilla!"       32  (contradicción)  <- ELEGIDO: 7 palabras, se entiende al
     oído en un segundo y el bucle cierra con "Porque aquella noche, Iniesta...".
  2. "Marcó el gol de la final... y le amonestaron."     34  ("amonestaron" suena a acta, menos directo)
  3. "¿Amarilla por el gol que ganó un Mundial?"         35  (pregunta; no dice quién ni deja el bucle limpio)
Bucle: la última frase acaba en "Porque aquella noche, Iniesta..." y el vídeo vuelve a "¡Ganó el Mundial...!"; la
escena final repite la imagen del gancho (Iniesta celebrando, árbitro con la amarilla).
Título + portada (title.py, 100/100): "Iniesta 2010: gol en la final... y AMARILLA" + "#31 ¿POR QUÉ?".
"""
import math
from art import player, ball_svg, bg_stadium, bg_pitch, bg_scoreboard, bg_trophyroom, trophy
from core import ease, wt, confetti_fall

TAG = "MUNDIALES #31"

LINES = [
    "¡Ganó el Mundial... y le sacaron amarilla!",
    "Final de Sudáfrica dos mil diez: España y Países Bajos, cero a cero en la prórroga.",
    "Minuto ciento dieciséis: Iniesta recibe en el área... ¡y gol! España uno, Países Bajos cero.",
    "Se quita la camiseta: debajo, un mensaje para Dani Jarque, el capitán del Espanyol, fallecido en dos mil nueve.",
    "¡Y el árbitro le saca amarilla! Por quitarse la camiseta. Minutos después, España es campeona del mundo.",
    "¿Tú se la habrías sacado? Comenta y sígueme. Porque aquella noche, Iniesta...",
]

FONT = 'font-family="DejaVu Sans" font-weight="bold" text-anchor="middle"'
# Camisetas genéricas sin escudos ni marcas (en la final España vistió de azul oscuro y Países Bajos de naranja).
INI = dict(skin="light", hair="buzz", haircol="#3a2a1a", shirt="#16233f", shorts="#16233f", num="6", numcol="#ffd60a")
INI_T = dict(INI, shirt="#f4f4f4", num="", numcol="#111111")  # camiseta interior blanca
NED = dict(skin="light", hair="short", haircol="#c9a227", shirt="#ff7a00", shorts="#ffffff", num="3", numcol="#111111")
REF = dict(skin="tan", hair="slick", haircol="#111111", shirt="#111111", shorts="#111111", num="", numcol="#ffffff")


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


def card(x, y, s=1.0, col="#ffd60a", rot=8):
    return (f'<g transform="translate({x},{y}) rotate({rot}) scale({s:.2f})"><rect x="-60" y="-85" width="120" height="170" rx="12" '
            f'fill="{col}" stroke="#111" stroke-width="6"/></g>')


def goal(x, y, s=1.0):
    net = "".join(f'<path d="M{-300 + i * 40} -300 v300" stroke="#ffffff" stroke-width="3" opacity=".45"/>' for i in range(16))
    net += "".join(f'<path d="M-300 {-300 + j * 40} h600" stroke="#ffffff" stroke-width="3" opacity=".45"/>' for j in range(8))
    return (f'<g transform="translate({x},{y}) scale({s:.2f})">{net}<path d="M-300 0 V-300 H300 V0" fill="none" '
            f'stroke="#ffffff" stroke-width="18" stroke-linejoin="round"/></g>')


def tribute_shirt(x, y, s=1.0):
    """Undershirt with the tribute (hand-lettered style, generic)."""
    return (f'<g transform="translate({x},{y}) scale({s:.2f})"><rect x="-240" y="-110" width="480" height="220" rx="30" fill="#ffffff" '
            f'stroke="#16233f" stroke-width="8"/><text x="0" y="-30" {FONT} font-size="44" fill="#16233f">DANI JARQUE</text>'
            f'<text x="0" y="30" {FONT} font-size="34" fill="#16233f">SIEMPRE CON</text>'
            f'<text x="0" y="78" {FONT} font-size="34" fill="#16233f">NOSOTROS</text></g>')


def hook_image(t, a, W, D, tc):
    """Iniesta celebrating in the white undershirt (left), referee raising the yellow card (right)."""
    out = player(330, 1560, 0.44, face="joy", mouth=m(a), pose="celebrate", tilt=6 * math.sin(t * 6), **INI_T)
    if t >= tc:
        k = ease((t - tc) / 0.35)
        hy = 240 - 440 * k
        out += player(780, 1560, 0.4, face="smile", flip=True, hands=((-150, 240), (170, hy)), **REF)
        out += card(780 - 170 * 0.4, 1560 + hy * 0.4 - 60, 0.5 + 0.4 * k)
        out += board(540, 960, "¡AMARILLA!", 0.3 + 0.5 * ease((t - tc) / 0.3), w=760, fs=120)
    else:
        out += player(780, 1560, 0.4, face="smile", flip=True, **REF)
    return out


def s0(t, a, W, D):  # hook: "¡Ganó el Mundial... y le sacaron amarilla!"
    tm = 0.0  # trophy visible from the first frame
    out = ""
    if t >= tm:
        out += trophy(330, 1330, 0.4 + 0.08 * math.sin(t * 6))  # trophy held over his head
    out += hook_image(t, a, W, D, min(0.25, wa(W, ["amarilla"], 0.25)))  # card from the first second
    return out


def s1(t, a, W, D):  # final, 0-0 in extra time: scoreboard background, two players face off
    out = player(300, 1640, 0.4, face="smile", mouth=m(a), **INI)
    out += player(780, 1640, 0.4, face="smile", flip=True, **NED)
    out += ball_svg(540, 1830 - 40 * abs(math.sin(t * 4)), 36, rot=t * 200)
    tp = wa(W, ["prórroga", "prorroga"], D * 0.75)
    if t >= tp:
        out += board(540, 1380, "PRÓRROGA", 0.3 + 0.5 * ease((t - tp) / 0.3), col="#ffffff", w=760, fs=110)
    return out


def s2(t, a, W, D):  # minute 116: Iniesta shoots, ball into the net on "gol"
    tmin = wa(W, ["dieciséis", "dieciseis"], D * 0.2)
    tg = wa(W, ["gol"], D * 0.55)
    out = goal(540, 1180, 0.9)
    k = ease((t - tg + 0.5) / 0.5) if t >= tg - 0.5 else 0.0
    out += ball_svg(420 + 180 * k, 1620 - 560 * k, 40, rot=t * 400)
    out += player(320, 1640, 0.42, face="joy" if t >= tg else "smile", mouth=m(a),
                  pose="celebrate" if t >= tg else "stand", **INI)
    out += player(800, 1600, 0.38, face="shock" if t >= tg else "smile", flip=True, **NED)
    if t >= tmin:
        out += board(540, 700, "MIN. 116", 0.3 + 0.5 * ease((t - tmin) / 0.3), col="#ffffff", w=640, fs=120)
    if t >= tg:
        out += board(540, 1420, "ESPAÑA 1-0", 0.3 + 0.5 * ease((t - tg) / 0.3), w=820, fs=110)
    return out


def s3(t, a, W, D):  # shirt off: tribute message to Dani Jarque
    tq = wa(W, ["camiseta"], D * 0.15)
    tj = wa(W, ["jarque"], D * 0.45)
    shirt = INI_T if t >= tq else INI
    out = player(540, 1580, 0.44, face="sad" if t >= tj else "smile", mouth=None if t >= tj else m(a),
                 pose="celebrate" if t >= tq else "stand", **shirt)
    if t >= tj:
        out += tribute_shirt(540, 880, 0.3 + 0.75 * ease((t - tj) / 0.4))
    return out


def s4(t, a, W, D):  # yellow card, then champions (confetti + trophy)
    tc = wa(W, ["campeona"], D * 0.75)
    if t < tc:
        out = hook_image(t, a, W, D, wa(W, ["amarilla"], D * 0.1))
    else:
        out = trophy(540, 1050, 0.75)
        out += player(540, 1600, 0.42, face="joy", mouth=m(a), pose="celebrate", tilt=6 * math.sin(t * 7), **INI)
        out += confetti_fall(t - tc, seed=31, n=90)
        out += board(540, 1300, "¡CAMPEONES!", 0.3 + 0.5 * ease((t - tc) / 0.3), w=860, fs=110)
    return out


def s5(t, a, W, D):  # CTA + loop: same image as the hook
    return hook_image(t, a, W, D, 0.0)


SCENES = [
    dict(bg=bg_stadium(night=True, seed=31), fn=s0, h="¡Campeón... y amarilla!", sub="Final del Mundial 2010"),
    dict(bg=bg_scoreboard("ESPAÑA", "P. BAJOS", "0", "0", "#16233f", "#ff7a00", "SOCCER CITY · 11-07-2010"),
         fn=s1, h="La final", sub="Sudáfrica 2010"),
    dict(bg=bg_stadium(night=True, seed=116), fn=s2, h="Andrés Iniesta", sub="Minuto 116"),
    dict(bg=bg_pitch(), fn=s3, h="Bajo la camiseta", sub="Un mensaje para Dani Jarque"),
    dict(bg=bg_trophyroom(), fn=s4, h="Amarilla... y Copa", sub="España, campeona del mundo"),
    dict(bg=bg_stadium(night=True, seed=2010), fn=s5, h="¿Se la habrías sacado?", sub="Comenta y sígueme"),
]

META = dict(
    title="Iniesta 2010: gol en la final... y AMARILLA",
    thumb="#31 ¿POR QUÉ?",
    description="Iniesta marcó el gol de la final del Mundial 2010 (España 1-0 Países Bajos) en el minuto 116... y vio "
                "amarilla por quitarse la camiseta con el mensaje a Dani Jarque. Historias de los Mundiales #31.\n"
                "#shorts #iniesta #mundial2010 #seleccionespañola #futbol",
    tags=["Iniesta", "gol de Iniesta", "final Mundial 2010", "España campeona del mundo", "Dani Jarque",
          "Historias de los Mundiales", "curiosidades fútbol", "shorts"],
    pinned="¿Tú se la habrías sacado? Esta noche, Locuras del fútbol #32. Sígueme para no perdértelo.",
    related="Historias de los Mundiales #29 (la mano de Suárez, también en Sudáfrica 2010) o la recopilación "
            "'24 curiosidades del fútbol'",
    made_for_kids=False,
)

facts = [
    ("Final del Mundial 2010 (11-07-2010, Johannesburgo): España 1-0 Países Bajos en la prórroga, gol de Iniesta en el min. 116",
     "ESPN Deportes ('El día que Andrés Iniesta salió dos veces campeón del mundo'); FIFA Inside ('Le jour de gloire d'une "
     "brillante antistar'); RFEF.es ('Jarque, 7 años en el recuerdo de Johannesburgo') (vía buscador, 22/12)",
     "verificado"),
    ("Debajo llevaba una camiseta con 'Dani Jarque siempre con nosotros'; Jarque, capitán del Espanyol, murió en agosto de 2009",
     "ESPN Deportes (mismo artículo: murió en agosto de 2009, 26 años, problemas cardiacos); 442 Perfil ('Iniesta se lo "
     "dedicó a Dani Jarque'); El Universo / MedioTiempo (Iniesta entregó la camiseta al Espanyol) (vía buscador)",
     "verificado"),
    ("Vio la amarilla por quitarse la camiseta al celebrar el gol",
     "Soccerway ES ('Andrés Iniesta, el discreto héroe español que nunca recibió una tarjeta roja': su última amonestación "
     "con la selección fue en esa final por quitarse la camiseta); ESPN Deportes (vía buscador). DUDOSO leve: confirmar "
     "con el acta FIFA del partido",
     "verificado"),
    ("España perdió el debut con Suiza (0-1, Durban, 16-06-2010) y aun así fue campeona",
     "Swissinfo ('Switzerland stun Spain in World Cup shock'); CBS News/AP ('Switzerland Shocks Spain 1-0'); Sportskeeda "
     "(campeones que no ganaron el debut). En voz no se usa ('primera campeona que perdió el debut' se quitó por espacio)",
     "verificado"),
]
