"""HISTORIAS DE LOS MUNDIALES #25 — Zidane, expulsado en la final de 2006 (su último partido) y Balón de Oro del torneo.

Hecho histórico cerrado. 09-07-2006, Olímpico de Berlín, final del Mundial: Italia 1-1 Francia (5-3 en penaltis).
Zidane, que había anunciado su retirada tras el Mundial, marca el 1-0 de penalti picado (a lo Panenka, el balón
bota tras el larguero y entra). En la prórroga, tras unas palabras de Materazzi, le da un cabezazo en el pecho y el
árbitro (Elizondo, avisado por el cuarto árbitro) le muestra la roja directa. Italia gana la tanda 5-3. Zidane
recibe el Balón de Oro adidas al mejor jugador del torneo.
Evitado en voz: minuto exacto del cabezazo (110 aprox.), qué le dijo Materazzi (versiones), el papel del cuarto
árbitro, el nombre del árbitro y el marcador de la tanda.
Fonética: "Zidán" y "Materasi" en LINES; en pantalla "Zidane" y "Materazzi".

CRECIMIENTO.md (tanda 19/12/2026):
Ganchos (hookscore.py, puntuador calibrado en inglés: todo sale WEAK, se decide a mano):
  1. "¡El mejor del Mundial... expulsado en la final!"  33  (contradicción)  <- ELEGIDO: la contradicción se entiende
     en un segundo y cierra el bucle con la frase 5 ("el mejor jugador del Mundial fue él").
  2. "Jugó su último partido... y acabó expulsado."     31
  3. "¿Quién se despide del fútbol con un cabezazo?"    36  (pregunta con conflicto; destripa el giro)
Bucle: la última frase acaba en "Porque esta historia empieza así..." y el vídeo arranca con el gancho.
Título + portada (title.py): "Zidane 2006: el mejor, EXPULSADO en la final" + "#25 SU ÚLTIMO PARTIDO".
"""
import math
from art import player, ball_svg, bg_stadium, bg_pitch, bg_scoreboard, trophy
from core import ease, wt, confetti_fall

TAG = "MUNDIALES #25"  # serie "Historias de los Mundiales" (chip corto: el largo parte en dos líneas)

LINES = [
    "¡El mejor del Mundial... expulsado en la final!",
    "Final del Mundial dos mil seis, en Berlín: Francia contra Italia.",
    "Zidán, en su último partido, marca un penalti a lo Panenka.",
    "Pero en la prórroga, Materasi le dice algo... y Zidán le da un cabezazo en el pecho.",
    "¡Roja directa! Italia gana en los penaltis... pero el mejor jugador del Mundial fue él.",
    "¿Tú le habrías perdonado la roja? Comenta y sígueme. Porque esta historia empieza así...",
]

# Camisetas genéricas sin escudos ni patrocinadores (en la final Francia vistió de blanco e Italia de azul).
ZIZ = dict(skin="light", hair="bald", haircol="#2b1d14", shirt="#ffffff", shorts="#ffffff", num="10", numcol="#1d3c8f")
ITA = dict(skin="light", hair="short", haircol="#1a120b", shirt="#1e5bc6", shorts="#ffffff", num="23", numcol="#ffffff")
GK = dict(skin="light", hair="short", haircol="#2b1d14", shirt="#222222", shorts="#222222", num="1", numcol="#ffd60a")
REF = dict(skin="light", hair="buzz", haircol="#2b1d14", shirt="#ffd60a", shorts="#111111", num="", numcol="#111111")
FONT = 'font-family="DejaVu Sans" font-weight="bold" text-anchor="middle"'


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


def card(x, y, s=1.0, col="#e63946", rot=0):
    return (f'<g transform="translate({x},{y}) rotate({rot:.1f}) scale({s:.2f})"><rect x="-55" y="-80" width="110" height="160" '
            f'rx="12" fill="{col}" stroke="#ffffff" stroke-width="6"/></g>')


def s0(t, a, W, D):  # Zidane with the trophy-board "MEJOR DEL MUNDIAL", then a red card on "expulsado"
    te = wa(W, ["expulsado"], D * 0.45)
    out = board(540, 880, "EL MEJOR", 0.9, w=640, fs=120)
    out += player(540, 1300, 0.5, face="shock" if t >= te else "joy", mouth=m(a), **ZIZ)
    if t >= te:
        k = ease((t - te) / 0.35)
        out += card(840, 1060, 0.4 + 1.1 * k, rot=-8 + 4 * math.sin(t * 6))
    return out


def s1(t, a, W, D):  # scoreboard FRA-ITA; players face off on "Francia"
    tf = wa(W, ["francia"], D * 0.6)
    k = ease((t - tf) / 0.35) if t >= tf else 0.0
    out = player(220 + 60 * k, 1620, 0.46, face="smile", mouth=m(a), **ZIZ)
    out += player(860 - 60 * k, 1620, 0.46, face="smile", flip=True, **ITA)
    return out


def s2(t, a, W, D):  # Panenka: keeper dives one way, ball lobs down the middle on "Panenka"
    tp = wa(W, ["panenka"], D * 0.7)
    out = ""
    if t < tp:
        out += board(540, 840, "ÚLTIMO PARTIDO", 0.85, col="#ffffff", w=980, fs=100)
    k = ease((t - tp) / 0.6) if t >= tp else 0.0
    out += player(540 - 260 * k, 1080, 0.4, face="shock" if k > 0.3 else "smile", tilt=-60 * k, **GK)
    bx, by = 540, 1650 - 600 * k + 180 * math.sin(math.pi * k) * -1
    out += ball_svg(bx, by, 55, rot=t * 200)
    out += player(780, 1560, 0.4, face="joy" if k > 0.8 else "smile", mouth=m(a), flip=True, **ZIZ)
    if k > 0.8:
        out += board(540, 840, "¡GOL! 1-0", 0.9, w=700, fs=120)
    return out


def s3(t, a, W, D):  # extra time: Materazzi talks, Zidane turns and headbutts him on "cabezazo"
    tm, tc = wa(W, ["materasi", "materazzi"], D * 0.25), wa(W, ["cabezazo"], D * 0.7)
    hit = ease((t - tc) / 0.25) if t >= tc else 0.0
    out = board(540, 880, "PRÓRROGA", 0.85, col="#ffffff", w=720, fs=110)
    out += player(380 + 90 * hit, 1300, 0.44, face="shock" if hit else ("sad" if t >= tm else "smile"), mouth=m(a),
                  tilt=28 * hit, **ZIZ)
    out += player(720 + 60 * hit, 1300 + 40 * hit, 0.44, face="shock" if hit else "smile", flip=True,
                  tilt=-50 * hit, mouth=m(a) if tm <= t < tc else None, **ITA)
    if hit:
        out += board(540, 1060, "¡ZAS!", 0.3 + 0.6 * hit, col="#e63946", w=520, fs=120)
    return out


def s4(t, a, W, D):  # referee raises the red card; then "ITALIA CAMPEONA"; then the best-player trophy for Zidane
    tr, tp, tb = wa(W, ["roja"], D * 0.05), wa(W, ["penaltis"], D * 0.45), wa(W, ["mejor"], D * 0.75)
    up = ease((t - tr) / 0.3) if t >= tr else 0.0
    hands = ((-170, 60), (150, -260 * up + 60 * (1 - up)))
    out = player(300, 1330, 0.42, face="sad", mouth=m(a) if t < tp else None, flip=True, hands=hands, **REF)
    out += card(300 - 150 * 0.42, 1330 + hands[1][1] * 0.42 - 60, 0.8 * up)
    out += player(770, 1380, 0.42, face="joy" if t >= tb else "sad", **ZIZ)
    if t >= tp and t < tb:
        out += board(540, 900, "ITALIA CAMPEONA", 0.3 + 0.55 * ease((t - tp) / 0.3), col="#3a86ff", w=1100, fs=100)
    if t >= tb:
        out += trophy(770, 1130, 0.75 * ease((t - tb) / 0.35), label="MEJOR JUGADOR")
    return out


def s5(t, a, W, D):  # CTA: red card + bouncing ball (echoes the hook image for the loop)
    by = 1450 - abs(math.sin(t * 4)) * 300; sq = 1 - 0.15 * max(0, 1 - abs(math.sin(t * 4)) * 6)
    out = confetti_fall(t, 25, 70) + card(540, 1000, 1.6, rot=-8 + 4 * math.sin(t * 5))
    return out + f'<g transform="translate(540,{by:.0f}) scale({1 / sq:.2f},{sq:.2f})">{ball_svg(0, 0, 130, rot=t * 120)}</g>'


SCENES = [
    dict(bg=bg_stadium(seed=25), fn=s0, h="¡Expulsado en la final!", sub="Y era el mejor del Mundial"),
    dict(bg=bg_scoreboard("FRANCIA", "ITALIA", "", "", "#1d3c8f", "#1e5bc6", note="FINAL · BERLÍN 2006"), fn=s1,
         h="Final del Mundial 2006", sub="Francia vs Italia"),
    dict(bg=bg_pitch(), fn=s2, h="Zidane", sub="Penalti a lo Panenka"),
    dict(bg=bg_stadium(night=True, seed=110), fn=s3, h="El cabezazo", sub="A Materazzi, en la prórroga"),
    dict(bg=bg_stadium(night=False, seed=6), fn=s4, h="Roja directa", sub="Y aun así, el mejor del torneo"),
    dict(bg=bg_stadium(seed=2006), fn=s5, h="¿Le perdonas la roja?", sub="Comenta y sígueme"),
]

META = dict(
    title="Zidane 2006: el mejor, EXPULSADO en la final",
    thumb="#25 SU ÚLTIMO PARTIDO",
    description="Zidane en la final del Mundial 2006: su último partido, gol a lo Panenka, cabezazo a Materazzi en la "
                "prórroga y roja directa. Italia ganó en los penaltis… y él fue elegido el mejor jugador del torneo. "
                "Historias de los Mundiales #25.\n#shorts #zidane #mundial #futbol #historiasdelosmundiales",
    tags=["Zidane", "cabezazo Zidane", "Materazzi", "final Mundial 2006", "Francia", "Italia", "tarjeta roja",
          "Historias de los Mundiales", "curiosidades fútbol", "shorts"],
    pinned="¿Tú le habrías perdonado la roja a Zidane? Mañana, Historias de los Mundiales #27. Sígueme para no perdértelo.",
    related="Historias de los Mundiales #24 — La primera tarjeta roja de un Mundial (0024-primera-roja) "
            "o la recopilación '24 curiosidades del fútbol'",
    made_for_kids=False,
)

facts = [
    ("09-07-2006, Olímpico de Berlín: final del Mundial Italia 1-1 Francia, Italia campeona 5-3 en penaltis",
     "FIFA.com (FIFA World Cup Germany 2006, match report); BBC Sport (09-07-2006 'Italy win World Cup')",
     "verificado"),
    ("Era el último partido de Zidane: había anunciado que se retiraba al acabar el Mundial",
     "The Guardian (27-04-2006, Zidane anuncia su retirada); BBC Sport / El País (10-07-2006)",
     "verificado"),
    ("Zidane marcó el 1-0 de penalti picado (a lo Panenka; el balón tocó el larguero y botó dentro)",
     "FIFA.com (informe de la final); UEFA.com / The Guardian (crónica 09-07-2006)",
     "verificado"),
    ("En la prórroga, tras unas palabras de Materazzi, Zidane le dio un cabezazo en el pecho y vio la roja directa",
     "BBC Sport (10-07-2006); The Guardian (crónica de la final); FIFA (sanción disciplinaria 20-07-2006)",
     "verificado"),
    ("Zidane recibió el Balón de Oro (adidas Golden Ball) al mejor jugador del Mundial 2006",
     "FIFA.com (premios Alemania 2006); BBC Sport (10-07-2006 'Zidane wins Golden Ball')",
     "verificado"),
]
