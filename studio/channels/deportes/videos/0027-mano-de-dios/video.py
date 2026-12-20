"""HISTORIAS DE LOS MUNDIALES #27 — Maradona, la Mano de Dios y el Gol del Siglo, separados por cuatro minutos.

Hecho histórico cerrado. 22-06-1986, Estadio Azteca (Ciudad de México), cuartos de final del Mundial: Argentina 2-1
Inglaterra. Min. 51: Maradona salta con el portero Peter Shilton y marca con la mano izquierda; el árbitro da el gol.
Cuatro minutos después (min. 55) arranca desde su campo, deja atrás a varios ingleses y marca el que FIFA.com eligió
en 2002 "Gol del Siglo". Argentina acaba campeona del mundo en 1986.
Evitado en voz: cuántos jugadores regateó (5 o 6 según fuente), el nombre del árbitro, el gol de Lineker, la frase
exacta "un poco con la cabeza y un poco con la mano de Dios" y la confesión de 2005.
Fonética: "Chílton" en LINES; en pantalla "Shilton".

CRECIMIENTO.md (tanda 20/12/2026). yt-dlp (20/12): los Shorts de "mano de Dios / gol del siglo" rinden (118k, 68k, 48k
vistas en búsqueda); "mundial curiosidades" flojo salvo historias con nombre propio -> tema con nombre fuerte.
Ganchos (hookscore.py, puntuador calibrado en inglés: todo sale WEAK, se decide a mano):
  1. "¡El peor y el mejor gol, en cuatro minutos!"   34  (contradicción + número)  <- ELEGIDO: la contradicción se
     entiende en un segundo y el bucle cierra con "Porque aquel día, Maradona marcó...".
  2. "Con la mano... y después, el gol del siglo."    34  (destripa el giro)
  3. "¿Un gol con la mano valió en un Mundial?"       36  (pregunta directa; sin el segundo gol pierde la mitad)
Bucle: la última frase acaba en "Porque aquel día, Maradona marcó..." y el vídeo vuelve al gancho; la escena final
repite la imagen del gancho (cronómetro de 4 minutos + balón).
Título + portada (title.py, 100/100): "Maradona en México 86: la MANO y el gol imposible" + "#27 4 MINUTOS".
"""
import math
from art import player, ball_svg, bg_stadium, bg_pitch, bg_scoreboard, bg_trophyroom, trophy, stopwatch
from core import ease, wt, confetti_fall

TAG = "MUNDIALES #27"  # serie "Historias de los Mundiales" (chip corto, como el #25)

LINES = [
    "¡El peor y el mejor gol, en cuatro minutos!",
    "Mundial de México ochenta y seis, cuartos de final: Argentina contra Inglaterra.",
    "Maradona salta con el portero Chílton... y la mete con la mano. ¡Y el árbitro lo da por bueno!",
    "Cuatro minutos después, arranca desde su campo, se va de varios ingleses... ¡y marca el gol del siglo!",
    "Argentina gana dos a uno... y acaba campeona del mundo.",
    "¿Tú lo habrías anulado? Comenta y sígueme. Porque aquel día, Maradona marcó...",
]

FONT = 'font-family="DejaVu Sans" font-weight="bold" text-anchor="middle"'
# Camisetas genéricas sin escudos ni patrocinadores (aquel día Argentina jugó de azul e Inglaterra de blanco).
D10 = dict(skin="tan", hair="curly", haircol="#1a120b", shirt="#1d3c8f", shorts="#ffffff", num="10", numcol="#ffffff")
ENG = dict(skin="light", hair="short", haircol="#6b4a2b", shirt="#ffffff", shorts="#1e2a5a", num="", numcol="#1e2a5a")
GK = dict(skin="light", hair="short", haircol="#3a2a1a", shirt="#9aa3a8", shorts="#222222", num="1", numcol="#111111")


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


def glove(x, y, s=1.0):
    """Cartoon raised fist (the 'hand'), plain skin colour."""
    return (f'<g transform="translate({x},{y}) scale({s:.2f})"><rect x="-60" y="-70" width="120" height="110" rx="40" fill="#c68642" '
            f'stroke="#5a3a1a" stroke-width="6"/><rect x="-30" y="30" width="60" height="90" rx="20" fill="#c68642" '
            f'stroke="#5a3a1a" stroke-width="6"/><path d="M-60 -30 h120 M-60 0 h120" stroke="#5a3a1a" stroke-width="5"/></g>')


def s0(t, a, W, D):  # hook: stopwatch "4'" between a fist (peor) and a gold star-board (mejor)
    tp, tm = wa(W, ["peor"], D * 0.15), wa(W, ["mejor"], D * 0.45)
    out = stopwatch(540, 820, 0.9 + 0.05 * math.sin(t * 6), "4'")
    if t >= tp:
        out += glove(230, 1080, 0.6 + 0.4 * ease((t - tp) / 0.3))
        out += board(230, 1260, "PEOR", 0.6, col="#e63946", w=420, fs=110)
    if t >= tm:
        out += board(850, 1180, "MEJOR", 0.3 + 0.35 * ease((t - tm) / 0.3), w=480, fs=110)
    out += player(540, 1500, 0.42, face="joy", mouth=m(a), pose="celebrate", **D10)
    return out + ball_svg(860, 1820 - 120 * abs(math.sin(t * 5)), 50, rot=t * 200)


def s1(t, a, W, D):  # scoreboard ARG-ING; players face off on "Inglaterra"
    ti = wa(W, ["inglaterra"], D * 0.7)
    k = ease((t - ti) / 0.35) if t >= ti else 0.0
    out = player(220 + 60 * k, 1620, 0.46, face="smile", mouth=m(a), **D10)
    out += player(860 - 60 * k, 1620, 0.46, face="smile", flip=True, **ENG)
    return out


def s2(t, a, W, D):  # jump with the keeper, fist up on "mano"; ball in; "GOL VÁLIDO" on "bueno"
    tj, th, tb = wa(W, ["salta"], D * 0.1), wa(W, ["mano"], D * 0.5), wa(W, ["bueno"], D * 0.85)
    up = ease((t - tj) / 0.4) if t >= tj else 0.0
    hit = ease((t - th) / 0.5) if t >= th else 0.0
    out = ""
    hand = ((-150, 240), (150, -260)) if t >= th else None
    out += player(620, 1500 - 160 * up, 0.42, face="shock" if hit else "smile", flip=True,
                  hands=((-150, 240), (-120, -220)), **GK)
    out += player(420, 1500 - 180 * up, 0.42, face="joy" if hit > 0.8 else "smile", mouth=m(a), hands=hand, **D10)
    bx, by = 520 + 180 * hit, 1080 + 560 * hit
    out += ball_svg(bx, by, 40, rot=t * 200)
    if th <= t < tb:
        out += board(540, 820, "¡CON LA MANO!", 0.3 + 0.55 * ease((t - th) / 0.3), col="#e63946", w=980, fs=104)
    if t >= tb:
        out += board(540, 820, "GOL VÁLIDO", 0.3 + 0.6 * ease((t - tb) / 0.3), w=860, fs=110)
    return out


def s3(t, a, W, D):  # the run: Maradona dribbles left to right past three static English players; "GOL DEL SIGLO"
    tr, ts = wa(W, ["arranca"], D * 0.2), wa(W, ["siglo"], D * 0.85)
    run = ease((t - tr) / max(0.5, ts - tr)) if t >= tr else 0.0
    x = 120 + 820 * run
    out = ""
    for i, ex in enumerate((330, 560, 790)):
        passed = x > ex
        out += player(ex, 1560 + (40 if i == 1 else 0), 0.34, face="shock" if passed else "smile",
                      tilt=-25 if passed else 0, flip=True, **ENG)
    out += player(x, 1500, 0.4, face="joy" if t >= ts else "smile", mouth=m(a), tilt=8 * math.sin(t * 10), **D10)
    out += ball_svg(x + 70, 1690 - 30 * abs(math.sin(t * 9)), 34, rot=t * 400)
    if t < ts:
        out += board(540, 860, "4 MINUTOS DESPUÉS", 0.8, col="#ffffff", w=1200, fs=82)
    else:
        out += board(540, 860, "¡GOL DEL SIGLO!", 0.3 + 0.6 * ease((t - ts) / 0.3), w=1040, fs=100)
    return out


def s4(t, a, W, D):  # "2-1" then trophy + confetti on "campeona"
    tc = wa(W, ["campeona"], D * 0.6)
    out = board(540, 760, "ARGENTINA 2-1", 0.85, w=1000, fs=104)
    out += player(300, 1560, 0.42, face="joy", mouth=m(a), pose="celebrate", **D10)
    if t >= tc:
        k = ease((t - tc) / 0.35)
        out = confetti_fall(t - tc, 27, 80) + out + trophy(760, 1380, 0.9 * k, label="CAMPEONA 1986")
    return out


def s5(t, a, W, D):  # CTA + loop: same image as the hook (4' stopwatch + bouncing ball)
    by = 1500 - abs(math.sin(t * 4)) * 280
    out = stopwatch(540, 860, 1.0 + 0.05 * math.sin(t * 6), "4'")
    return out + ball_svg(540, by, 110, rot=t * 120)


SCENES = [
    dict(bg=bg_stadium(seed=27), fn=s0, h="¡Dos goles en 4 minutos!", sub="El peor... y el mejor"),
    dict(bg=bg_scoreboard("ARGENTINA", "INGLATERRA", "", "", "#1d3c8f", "#b0122a", note="CUARTOS · MÉXICO 1986"), fn=s1,
         h="Mundial de México 1986", sub="Argentina vs Inglaterra"),
    dict(bg=bg_pitch(), fn=s2, h="Maradona vs Shilton", sub="La mano... y el gol sube"),
    dict(bg=bg_stadium(night=False, seed=55), fn=s3, h="El Gol del Siglo", sub="Desde su propio campo"),
    dict(bg=bg_trophyroom(), fn=s4, h="Argentina 2-1", sub="Y campeona del mundo"),
    dict(bg=bg_stadium(seed=1986), fn=s5, h="¿Lo habrías anulado?", sub="Comenta y sígueme"),
]

META = dict(
    title="Maradona en México 86: la MANO y el gol imposible",
    thumb="#27 4 MINUTOS",
    description="Maradona, Mundial de México 1986: contra Inglaterra marcó con la mano y, cuatro minutos después, el "
                "Gol del Siglo. Historias de los Mundiales #27.\n#shorts #maradona #mundial #futbol #manodedios",
    tags=["Maradona", "mano de Dios", "gol del siglo", "Mundial 1986", "Argentina Inglaterra", "historia del fútbol",
          "Historias de los Mundiales", "curiosidades fútbol", "shorts"],
    pinned="¿Tú lo habrías anulado? Esta noche, Locuras del fútbol #28. Sígueme para no perdértelo.",
    related="Historias de los Mundiales #25 (Zidane 2006) o la recopilación '24 curiosidades del fútbol'",
    made_for_kids=False,
)

facts = [
    ("22-06-1986, Estadio Azteca, cuartos de final del Mundial de México: Argentina 2-1 Inglaterra",
     "Wikipedia 'Argentina v England (1986 FIFA World Cup)' (punto de partida); ESPN ('Argentina 2-1 England 1986 World "
     "Cup'); Yahoo Sports ('June 22 flashback'); UEFA.com ('30 years on: Maradona's Hand of God') (vía buscador, 20/12)",
     "verificado"),
    ("Min. 51: Maradona salta con el portero Peter Shilton y marca con la mano; el árbitro concede el gol",
     "ESPN ('Maradona's Hand of God goal in 1986'); Goal.com ('The Hand of God, the most infamous goal'); beIN Sports "
     "(2026) (vía buscador)",
     "verificado"),
    ("Cuatro minutos después marca el 'Gol del Siglo' arrancando en su campo; votado así en FIFA.com en 2002",
     "FIFA.com ('Video Vault: Goal of the Century'); ESPN FC ('two historic goals in 1986'); SI.com (vía buscador)",
     "verificado"),
    ("Argentina fue campeona del Mundial de 1986", "FIFA.com; ESPN", "verificado"),
]
