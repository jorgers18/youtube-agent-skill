"""LOCURAS DEL FÚTBOL #44 — Expulsado a los 2 segundos (liga dominical inglesa, 2000).

Lee Todd (Cross Farm Park Celtic) oye el silbato del inicio, tan fuerte que suelta una palabrota ("...that was loud")
y el árbitro (Peter Kearle) le saca la roja por lenguaje ofensivo: 2 segundos. Se cita como la expulsión más rápida.
Evitado en voz: nombre del rival (Taunton East Reach Rovers/Wanderers según fuente), resultado (11-2, una fuente),
sanción (35 días y 27 libras, una fuente) y fecha exacta.

CRECIMIENTO.md §11: situación imposible, "2 SEG" enorme desde el fotograma 0, 5 frases, ~55 palabras, 18-22 s,
primera frase = título en voz.
Ganchos (hookscore.py, calibrado en inglés: todo WEAK, se decide a mano):
  1. "Dos segundos jugados y ya estaba expulsado."          <- ELEGIDO: cifra en la 1.ª palabra; bucle "...porque fueron..."
  2. "Lo expulsaron por quejarse del silbato."              (sin cifra)
  3. "¿Cuál es la roja más rápida de la historia?"          (pregunta floja)
Título + portada (title.py): "2 segundos jugados y ya estaba expulsado" (40 car.) + "¡ROJA ANTES DE JUGAR!".
Cierre del canal (ESTADIO.md): barra 67/100 (próxima meta: porterías) con "¡Comenta y sales en la grada!".
"""
import math
from art import player, ball_svg, stopwatch, bg_stadium, bg_pitch, bg_scoreboard
from core import ease, wt

SUBS, GOAL = 67, 100  # suscriptores y siguiente meta (porterías y banquillos)
TAG = "LOCURAS DEL FÚTBOL #44"

LINES = [
    "Dos segundos jugados y ya estaba expulsado.",
    "Inglaterra, año dos mil, liga de aficionados: el árbitro pita el inicio con un silbato fortísimo.",
    "Un delantero se queja en voz alta de lo fuerte que ha sonado... con una palabrota.",
    "Roja directa por lenguaje ofensivo: la expulsión más rápida que se recuerda.",
    "¿Cuánto habrías durado tú? Comenta y sales en la grada... porque fueron...",
]

FONT = 'font-family="DejaVu Sans" font-weight="bold" text-anchor="middle"'
# Camisetas genéricas sin escudos.
FW = dict(skin="light", hair="short", haircol="#6b3e1e", shirt="#1d9a4a", shorts="#ffffff", num="9", numcol="#ffffff")
REF = dict(skin="tan", hair="buzz", haircol="#111111", shirt="#111111", shorts="#111111", num="", numcol="#ffffff")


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


def redcard(x, y, s=1.0, rot=0):
    return (f'<g transform="translate({x},{y}) rotate({rot:.0f}) scale({s:.2f})"><rect x="-38" y="-55" width="76" height="110" '
            f'rx="8" fill="#e00000" stroke="#111" stroke-width="5"/></g>')


def whistle(x, y, s=1.0, blast=0.0):
    o = (f'<g transform="translate({x},{y}) scale({s:.2f})"><rect x="-60" y="-22" width="70" height="44" rx="10" fill="#c0c6d0" '
         f'stroke="#111" stroke-width="5"/><circle cx="30" cy="0" r="40" fill="#c0c6d0" stroke="#111" stroke-width="5"/>')
    for i in range(3):  # ondas de sonido
        r = 70 + i * 45 + 30 * blast
        o += f'<path d="M{r * 0.7:.0f} {-r * 0.7:.0f} A{r:.0f} {r:.0f} 0 0 1 {r * 0.7:.0f} {r * 0.7:.0f}" stroke="#ffd60a" stroke-width="10" fill="none" opacity="{0.9 - 0.25 * i:.2f}" transform="translate(40,0)"/>'
    return o + '</g>'


def stadium_bar(t, t0, y=800):
    """Cierre del canal: barra del estadio + '¡Comenta y sales en la grada!'."""
    k = ease((t - t0) / 0.35)
    fw = 884 * (SUBS / GOAL) * ease((t - t0) / 0.8)
    return (f'<g transform="translate(540,{y}) scale({0.4 + 0.6 * k:.2f}) translate(-540,{-y})">'
            f'<rect x="60" y="{y - 150}" width="960" height="410" rx="34" fill="#0d0f16" stroke="#3ddc97" stroke-width="10"/>'
            f'<text x="540" y="{y - 80}" {FONT} font-size="44" fill="#ffffff">EL ESTADIO DE LA AFICIÓN</text>'
            f'<rect x="90" y="{y - 40}" width="900" height="90" rx="45" fill="#1a1d2b" stroke="#ffffff" stroke-width="6"/>'
            f'<rect x="98" y="{y - 32}" width="{fw:.0f}" height="74" rx="37" fill="#3ddc97"/>'
            f'<text x="540" y="{y + 24}" {FONT} font-size="50" fill="#ffffff" stroke="#111" stroke-width="3" paint-order="stroke">'
            f'{SUBS} / {GOAL} · PORTERÍAS</text>'
            f'<text x="540" y="{y + 140}" {FONT} font-size="64" fill="#ffd60a">¡COMENTA Y SALES</text>'
            f'<text x="540" y="{y + 222}" {FONT} font-size="64" fill="#ffd60a">EN LA GRADA!</text></g>')


# Cifra en grande desde el fotograma 0 (en el fondo: sin fundido).
HOOK_TXT = (f'<text x="540" y="600" {FONT} font-size="230" fill="#ff3b1f" stroke="#111" stroke-width="16" '
            f'paint-order="stroke">2 SEG</text><text x="540" y="740" {FONT} font-size="110" fill="#ffffff" stroke="#111" '
            f'stroke-width="10" paint-order="stroke">EXPULSADO</text>')
HOOK_BG = bg_stadium(night=True, seed=44) + HOOK_TXT


def hook_image(t, a):
    up = -200 - 20 * math.sin(t * 8)
    o = player(300, 1700, 0.40, face="shock", hands=((-150, -230), (150, -230)), **FW)
    o += player(770, 1700 + 4 * math.sin(t * 5), 0.42, face="smile", mouth=m(a), flip=True, hands=((-150, 200), (170, up)), **REF)
    o += redcard(770 - 170 * 0.42, 1700 + up * 0.42 - 45, 1.0, rot=-10)
    return o


def s0(t, a, W, D):  # gancho: "2 SEG EXPULSADO" desde el fotograma 0
    o = hook_image(t, a)
    o += stopwatch(540, 1050, 0.55, "0:02")
    return o


def s1(t, a, W, D):  # Inglaterra 2000, liga de aficionados, silbato fortísimo
    tp = wa(W, ["pita"], D * 0.6)
    o = board(540, 640, "INGLATERRA · 2000", 0.75, col="#ffffff", w=1150, fs=96)
    o += board(540, 850, "LIGA DE AFICIONADOS", 0.6, col="#8ecae6", w=1350, fs=90)
    blast = ease((t - tp) / 0.2) * (1 + 0.3 * math.sin(t * 30)) if t >= tp else 0
    o += player(540, 1680, 0.44, face="smile", mouth=m(a), hands=((-150, 240), (40, -10)), **REF)
    if t >= tp:
        o += whistle(600, 1660 - 60, 0.9, blast)
        o += board(540, 1080, "¡PIIIIII!", 0.3 + 0.5 * ease((t - tp) / 0.3), col="#ffd60a", w=900, fs=130)
    return o


def s2(t, a, W, D):  # el delantero se queja con una palabrota
    tw = wa(W, ["palabrota"], D * 0.75)
    o = player(540, 1650, 0.46, face="shock" if t < tw else "joy", mouth=m(a), hands=((-120, -60), (120, -60)), **FW)
    o += board(540, 620, "¡QUÉ FUERTE HA SONADO!", 0.7, col="#ffffff", w=1450, fs=86)
    if t >= tw:
        o += board(540, 880, "#@%&!", 0.3 + 0.6 * ease((t - tw) / 0.3), col="#ff3b1f", w=700, fs=140)
    return o


def s3(t, a, W, D):  # roja directa: la expulsión más rápida
    tr = wa(W, ["roja"], 0.1)
    th = wa(W, ["rápida"], D * 0.6)
    k = ease((t - tr) / 0.3)
    o = player(300, 1680, 0.40, face="shock", flip=False, **FW)
    o += player(770, 1680, 0.42, face="smile", mouth=m(a), flip=True, hands=((-150, 240), (170, -220)), **REF)
    o += redcard(770 - 170 * 0.42, 1680 - 220 * 0.42 - 45, 0.6 + 0.4 * k, rot=-10)
    o += board(540, 640, "ROJA DIRECTA", 0.8, col="#ff3b1f", w=1000, fs=110)
    if t >= th:
        o += board(540, 880, "LA MÁS RÁPIDA", 0.3 + 0.5 * ease((t - th) / 0.3), col="#ffd60a", w=1100, fs=110)
    return o


def s4(t, a, W, D):  # pregunta + "comenta" -> barra del estadio; bucle: imagen del gancho
    tc = wa(W, ["comenta"], D * 0.45)
    if t < tc:
        o = player(540, 1700, 0.4, face="smile", mouth=m(a), hands=((-150, 240), (170, -200)), **FW)
        o += (f'<text x="540" y="430" {FONT} font-size="84" fill="#ffffff" stroke="#111" stroke-width="10" '
              f'paint-order="stroke">¿CUÁNTO</text><text x="540" y="530" {FONT} font-size="84" fill="#ffffff" '
              f'stroke="#111" stroke-width="10" paint-order="stroke">HABRÍAS DURADO?</text>')
        return o
    o = HOOK_BG + hook_image(t, a)  # el último fotograma es el del gancho
    if t < D - 0.35:
        o += stadium_bar(t, tc, y=1000)
    return o


SCENES = [
    dict(bg=HOOK_BG, fn=s0),
    dict(bg=bg_stadium(night=False, seed=2000), fn=s1, h="Pitido inicial", sub="Inglaterra, año 2000"),
    dict(bg=bg_pitch(), fn=s2, h="¡Se le escapó!"),
    dict(bg=bg_stadium(night=True, seed=2), fn=s3, h="¡Récord!"),
    dict(bg=bg_scoreboard("ÁRBITRO", "DELANTERO", "1", "0", "#111111", "#1d9a4a", "SEGUNDOS JUGADOS: 2"), fn=s4),
]

META = dict(
    title="2 segundos jugados y ya estaba expulsado",
    thumb="¡ROJA ANTES DE JUGAR!",
    description="Inglaterra, año 2000, liga dominical de aficionados: el árbitro pita el inicio con un silbato tan fuerte "
                "que el delantero Lee Todd suelta una palabrota quejándose del ruido. Roja directa por lenguaje ofensivo "
                "a los 2 segundos: la expulsión más rápida que se recuerda. Locuras del fútbol #44.\n"
                "Y comenta: sales en la grada de El Estadio de la Afición.\n"
                "#shorts #futbol #tarjetaroja #record #arbitro #curiosidadesfutbol",
    tags=["expulsión más rápida", "roja a los 2 segundos", "Lee Todd", "tarjeta roja más rápida", "anécdotas árbitros",
          "Locuras del fútbol", "curiosidades fútbol", "shorts fútbol"],
    pinned="¿Cuánto habrías durado tú? Mañana, episodio 3 del estadio: desempate del nombre. Comenta y sales en la grada",
    related="Mi estadio ya tiene césped (55/100)",
    made_for_kids=False,
)

facts = [
    ("Lee Todd (Cross Farm Park Celtic), en un partido de liga dominical inglesa, fue expulsado a los 2 segundos por "
     "lenguaje ofensivo: se quejó con una palabrota de lo fuerte que había pitado el árbitro (Peter Kearle) el inicio",
     "The Irish Times ('Game on, and he's off' y 'Red card of the year'); beIN Sports ('The Fastest Red Card in Football "
     "History', 16-2-2025) (vía buscador, 27/12)",
     "verificado"),
    ("Año 2000 (entrevista de Todd en The Times, octubre de 2000) y se cita como la expulsión más rápida de la historia",
     "beIN Sports (16-2-2025); The Irish Times ('Red card of the year', sin fecha visible en el buscador)",
     "verificado"),
]
