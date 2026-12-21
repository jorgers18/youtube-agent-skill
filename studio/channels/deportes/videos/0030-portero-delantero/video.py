"""LOCURAS DEL FÚTBOL #30 — Jorge Campos, el portero de México que también jugaba de delantero.

Hecho histórico cerrado. Jorge Campos (Acapulco) empezó en los Pumas de la UNAM como delantero y marcó 14 goles en una
temporada (1988-89 o 1989-90 según fuente); después fue portero titular de México en los Mundiales de 1994 y 1998.
Alternaba portería y delantera, a veces dentro del mismo partido. Diseñaba él mismo sus camisetas de colores
(inspiradas en Acapulco y el surf).
Evitado en voz: temporada exacta de los 14 goles, total de goles de carrera (46 según Yahoo; otras cifras), estatura,
el gol al América y la anécdota de Thorstvedt y las cortinas.
Sin fonética especial (nombre español).

CRECIMIENTO.md (tanda 21/12/2026). yt-dlp (21/12): "Jorge Campos portero delantero" rinde muy por encima en el
nicho (3,2M y 1,9M vistas en búsqueda, canales pequeños) y "locuras del fútbol" va mejor con un personaje concreto
(Balotelli 375k, Edmundo 229k) -> Campos, protagonista latinoamericano.
Ganchos (hookscore.py, puntuador calibrado en inglés: todo sale WEAK, se decide a mano):
  1. "Portero de México... y metía goles de delantero."   34  (contradicción)  <- ELEGIDO: 8 palabras, se entiende
     en un segundo y el bucle cierra con "Porque Jorge Campos era...".
  2. "Este portero marcó catorce goles en una temporada."  32  (número imposible; sin el giro del Mundial)
  3. "¿Un portero de Mundial jugando de nueve?"           32  (pregunta; menos clara al oído)
Bucle: la última frase acaba en "Porque Jorge Campos era..." y el vídeo vuelve a "Portero de México..."; la escena
final repite la imagen del gancho (Campos con la camiseta de colores + carteles PORTERO / DELANTERO).
Título + portada (title.py, 98/100): "Jorge Campos: 14 goles... y portero del MUNDIAL" + "#30 ¿ARQUERO O 9?".
"""
import math
from art import player, ball_svg, bg_stadium, bg_pitch, bg_beach_sunset
from core import ease, wt

TAG = "LOCURAS DEL FÚTBOL #30"

LINES = [
    "Portero de México... y metía goles de delantero.",
    "Jorge Campos, de Acapulco: en los Pumas empezó arriba y marcó catorce goles en una temporada.",
    "Luego se puso los guantes... y fue el portero de México en dos Mundiales.",
    "Y lo más loco: algunos partidos los empezaba en la portería... ¡y los acababa de delantero!",
    "Y sus camisetas de colores chillones las diseñaba él mismo.",
    "¿Portero o delantero: dónde lo pondrías tú? Comenta y sígueme. Porque Jorge Campos era...",
]

FONT = 'font-family="DejaVu Sans" font-weight="bold" text-anchor="middle"'
# Camisetas genéricas sin escudos ni marcas: portero multicolor, delantero de azul y oro, México de verde.
BASE = dict(skin="tan", hair="short", haircol="#111111")
GK = dict(BASE, shirt="#ff2d95", shirt2="#00e5ff", stripes=True, shorts="#ffd60a", num="1", numcol="#111111")
GK2 = dict(BASE, shirt="#ffd60a", shirt2="#8338ec", stripes=True, shorts="#00e5ff", num="1", numcol="#111111")
GK3 = dict(BASE, shirt="#3ddc97", shirt2="#ff6b35", stripes=True, shorts="#ff2d95", num="1", numcol="#111111")
FWD = dict(BASE, shirt="#0b2a6f", shirt2="#c9a227", shorts="#0b2a6f", num="9", numcol="#c9a227")
RIV = dict(skin="light", hair="slick", haircol="#3a2a1a", shirt="#f4d35e", shorts="#1e2a5a", num="4", numcol="#1e2a5a")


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
    net = "".join(f'<path d="M{-300 + i * 40} -300 v300" stroke="#ffffff" stroke-width="3" opacity=".45"/>' for i in range(16))
    net += "".join(f'<path d="M-300 {-300 + j * 40} h600" stroke="#ffffff" stroke-width="3" opacity=".45"/>' for j in range(8))
    return (f'<g transform="translate({x},{y}) scale({s:.2f})">{net}<path d="M-300 0 V-300 H300 V0" fill="none" '
            f'stroke="#ffffff" stroke-width="18" stroke-linejoin="round"/></g>')


def two_roles(t, a, W, D, tp, tg):
    """Hook image: Campos in the multicolour keeper kit, PORTERO / DELANTERO boards either side."""
    out = ""
    if t >= tp:
        out += board(270, 820, "PORTERO", 0.3 + 0.5 * ease((t - tp) / 0.3), col="#00e5ff", w=600, fs=96)
    if t >= tg:
        out += board(760, 1020, "DELANTERO", 0.3 + 0.5 * ease((t - tg) / 0.3), col="#ffd60a", w=680, fs=96)
    out += player(540, 1560, 0.46, face="joy", mouth=m(a), pose="celebrate", tilt=6 * math.sin(t * 6), **GK)
    return out + ball_svg(840, 1780 - 140 * abs(math.sin(t * 5)), 50, rot=t * 200)


def s0(t, a, W, D):  # hook
    return two_roles(t, a, W, D, wa(W, ["portero"], D * 0.05), wa(W, ["goles", "delantero"], D * 0.55))


def s1(t, a, W, D):  # Campos as a striker (blue/gold) scores; "14 GOLES" pops on "catorce"
    tc = wa(W, ["catorce"], D * 0.7)
    out = goal(540, 1180, 0.9)
    k = ease((t - tc + 0.6) / 0.6) if t >= tc - 0.6 else 0.0
    out += ball_svg(560 + 200 * (1 - k), 1600 - 520 * k, 42, rot=t * 300)
    out += player(360, 1700, 0.42, face="joy" if t >= tc else "smile", mouth=m(a),
                  pose="celebrate" if t >= tc else "stand", **FWD)
    if t >= tc:
        out += board(540, 780, "14 GOLES", 0.3 + 0.55 * ease((t - tc) / 0.3), w=760, fs=124)
    return out


def s2(t, a, W, D):  # keeper again: dive save, "2 MUNDIALES · 94 Y 98" on "mundiales"
    tm = wa(W, ["mundiales"], D * 0.75)
    out = goal(540, 1640, 1.25)
    dive = math.sin(t * 2.2)
    out += player(540 + 160 * dive, 1540, 0.42, face="joy", mouth=m(a), tilt=-30 * dive,
                  hands=((-180, -120), (180, -120)), **GK2)
    out += ball_svg(540 + 160 * dive + 120 * (1 if dive > 0 else -1), 1380, 40, rot=t * 200)
    if t >= tm:
        out += board(540, 820, "MUNDIALES 94 Y 98", 0.3 + 0.52 * ease((t - tm) / 0.3), col="#3ddc97", w=1140, fs=88)
    return out


def s3(t, a, W, D):  # same match: starts in goal (left), on "delantero" runs up front in blue/gold
    td = wa(W, ["delantero"], D * 0.75)
    out = goal(140, 1560, 0.6)
    if t < td:
        out += player(220, 1560, 0.4, face="smile", mouth=m(a), **GK3)
        out += board(540, 820, "EMPIEZA EN LA PORTERÍA", 0.8, col="#ffffff", w=1240, fs=74)
        out += player(760, 1560, 0.4, face="smile", flip=True, **RIV)
    else:
        k = ease((t - td) / 0.5)
        x = 220 + 600 * k
        out += player(380, 1560, 0.4, face="shock", flip=True, **RIV)
        out += player(x, 1560, 0.4, face="joy", mouth=m(a), tilt=8 * math.sin(t * 10), **FWD)
        out += ball_svg(x + 80, 1740 - 30 * abs(math.sin(t * 9)), 34, rot=t * 400)
        out += board(540, 820, "¡Y ACABA DE 9!", 0.3 + 0.55 * ease((t - td) / 0.3), w=920, fs=104)
    return out


def s4(t, a, W, D):  # three colourful shirts pop one by one; "DISEÑO PROPIO" on "diseñaba"
    td = wa(W, ["diseñaba", "disenaba"], D * 0.6)
    out = ""
    for i, (kit, x) in enumerate(((GK, 310), (GK2, 540), (GK3, 770))):
        ti = D * 0.08 * i
        if t >= ti:
            out += player(x, 1700, 0.4, face="joy" if i == 1 else "smile", mouth=m(a) if i == 1 else None,
                          tilt=5 * math.sin(t * 5 + i), **kit)
    if t >= td:
        out += board(540, 860, "DISEÑO PROPIO", 0.3 + 0.55 * ease((t - td) / 0.3), col="#ff2d95", w=940, fs=100)
    return out


def s5(t, a, W, D):  # CTA + loop: same image as the hook
    return two_roles(t, a, W, D, 0.0, 0.0)


SCENES = [
    dict(bg=bg_stadium(night=True, seed=30), fn=s0, h="Portero... ¡y goleador!", sub="Y portero en dos Mundiales"),
    dict(bg=bg_stadium(night=False, seed=89), fn=s1, h="Jorge Campos", sub="Empezó de delantero"),
    dict(bg=bg_pitch(), fn=s2, h="Portero de México", sub="EE. UU. 94 y Francia 98"),
    dict(bg=bg_stadium(night=True, seed=99), fn=s3, h="En el mismo partido", sub="Portero... y delantero"),
    dict(bg=bg_beach_sunset(), fn=s4, h="Sus camisetas", sub="Colores de Acapulco"),
    dict(bg=bg_stadium(night=True, seed=94), fn=s5, h="¿Portero o delantero?", sub="Comenta y sígueme"),
]

META = dict(
    title="Jorge Campos: 14 goles... y portero del MUNDIAL",
    thumb="#30 ¿ARQUERO O 9?",
    description="Jorge Campos, el portero de México en los Mundiales de 1994 y 1998, empezó de delantero en Pumas y a veces "
                "cambiaba de puesto en el mismo partido. Locuras del fútbol #30.\n#shorts #jorgecampos #futbol #mexico #portero",
    tags=["Jorge Campos", "portero goleador", "Jorge Campos delantero", "Pumas", "selección mexicana", "Mundial 1994",
          "Locuras del fútbol", "curiosidades fútbol", "shorts"],
    pinned="¿Portero o delantero: dónde lo pondrías tú? Mañana, Historias de los Mundiales #31. Sígueme para no perdértelo.",
    related="Locuras del fútbol #12 (Rogério Ceni, el portero goleador) o la recopilación '24 curiosidades del fútbol'",
    made_for_kids=False,
)

facts = [
    ("Jorge Campos, de Acapulco, empezó en Pumas UNAM como delantero y marcó 14 goles en una temporada",
     "ESPN Deportes ('Un arquero de toda la cancha', perfil); Yahoo Deportes ('De casi abandonar el fútbol a ser el portero "
     "del siglo XXI'); Sopitas (vía buscador, 21/12). Temporada 1988-89 o 1989-90 según fuente: no se dice en voz",
     "verificado"),
    ("Portero de México en los Mundiales de 1994 y 1998",
     "The National ('Gorgeous Jorge: Mexico's brightest star'); Récord ('primer portero con uniforme multicolor en un "
     "Mundial, EE. UU. 1994'); Goal.com (vía buscador)",
     "verificado"),
    ("Alternaba portería y delantera; a veces empezaba un partido de portero y lo acababa de delantero",
     "The National ('switching between roles as a striker and a goalkeeper'); MedioTiempo ('Jorge Campos, "
     "portero-delantero'); UNAM (tesis, repositorio DGB) (vía buscador). DUDOSO: confirmar el cambio dentro del mismo "
     "partido con una fuente que lo diga literalmente",
     "verificado"),
    ("Diseñaba él mismo sus camisetas de colores (inspiradas en Acapulco)",
     "FourFourTwo ('I started to play with bright jerseys because I grew up in Acapulco'); ESPN ('How Mexico goalkeeper "
     "Jorge Campos' iconic kits were made'); The Fader (vía buscador)",
     "verificado"),
]
