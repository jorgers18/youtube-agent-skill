"""LOCURAS DEL FÚTBOL #32 — Balotelli: le arde la casa por unos fuegos artificiales y al día siguiente marca en el derbi.

Hecho histórico cerrado. Octubre de 2011: la víspera del derbi, unos fuegos artificiales lanzados en el baño provocan un
incendio en la casa alquilada de Mario Balotelli (Cheshire); acuden los bomberos. Él dijo que los encendió un amigo.
El domingo 23-10-2011, Manchester United 1-6 Manchester City en Old Trafford: Balotelli marca el primero y enseña una
camiseta interior con "Why always me?". Días después fue la cara de una campaña de seguridad con fuegos artificiales en
Manchester (antes de la Noche de Guy Fawkes).
Evitado en voz: quién encendió los cohetes (fuentes discrepan: él culpó a un amigo), "mayor victoria de la historia del
derbi" (el City ya ganó 1-6 en Old Trafford en 1926), nombre de la campaña (TREACLE / Safe4Autumn según fuente),
segundo gol de Balotelli y minutos.
Fonética en LINES: "Balotéli", "Mánchester Siti", "Mánchester Iunáited", "Old Tráford", "Guái ólgüeis mi".
En pantalla, nombres originales.

CRECIMIENTO.md (tanda 22/12/2026). yt-dlp (22/12): "locuras del fútbol" rinde con un personaje concreto: "5 grandes
locuras de Mario Balotelli" 375k, Edmundo 229k, Cantona 45k -> Balotelli y su locura más conocida.
Ganchos (hookscore.py, calibrado en inglés: todo WEAK, se decide a mano):
  1. "Le ardió la casa... y al día siguiente marcó."     34  (contradicción)  <- ELEGIDO: 9 palabras, la promesa
     entera, y el bucle cierra con "Porque a Balotéli..." -> "Le ardió la casa...".
  2. "Quemó su baño... y ganó el derbi seis a uno."      34  (atribuye el fuego a él: dudoso, él culpó a un amigo)
  3. "¿Qué ponía bajo la camiseta de Balotelli?"         35  (pregunta; sin conflicto visible en el primer segundo)
Bucle: la última frase acaba en "Porque a Balotéli..." y vuelve al gancho; la escena final repite la imagen del
gancho (casa con fuego a un lado, Balotelli celebrando con el balón al otro).
Título + portada (title.py, 100/100): "Balotelli 2011: le ardió la casa y marcó al DERBI" + "#32 ¿POR QUÉ YO?".
"""
import math
from art import player, ball_svg, bg_stadium, bg_room, bg_scoreboard, bg_neon_city, bg_pitch
from core import ease, wt, confetti_fall

TAG = "LOCURAS DEL FÚTBOL #32"

LINES = [
    "Le ardió la casa... y al día siguiente marcó.",
    "Octubre de dos mil once: unos fuegos artificiales en el baño incendian la casa de Mario Balotéli.",
    "Vienen los bomberos... y al día siguiente juega el derbi en Old Tráford, el campo del Mánchester Iunáited.",
    "Marca el primero, se levanta la camiseta y debajo pone: «Guái ólgüeis mi», ¿por qué siempre yo?",
    "El Mánchester Siti gana seis a uno... ¡y días después Balotéli protagoniza una campaña de seguridad con petardos!",
    "¿Locura o genialidad? Comenta y sígueme. Porque a Balotéli...",
]

FONT = 'font-family="DejaVu Sans" font-weight="bold" text-anchor="middle"'
# Camisetas genéricas sin escudos ni marcas: City de celeste, United de rojo.
BAL = dict(skin="dark", hair="buzz", haircol="#111111", shirt="#6cabdd", shorts="#ffffff", num="45", numcol="#ffffff")
BAL_T = dict(BAL, shirt="#ffffff", num="", numcol="#111111")  # camiseta interior blanca
UTD = dict(skin="light", hair="short", haircol="#3a2a1a", shirt="#d62828", shorts="#ffffff", num="5", numcol="#ffffff")
FIRE = dict(skin="light", hair="short", haircol="#3a2a1a", shirt="#1d2b44", shorts="#1d2b44", num="", numcol="#ffd60a",
            legs="#1d2b44")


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


def flames(x, y, s, t):
    o = ""
    for i, (dx, h, col) in enumerate(((-60, 170, "#ff3b1f"), (0, 230, "#ff7a00"), (60, 160, "#ff3b1f"), (0, 130, "#ffd60a"))):
        hh = h * (1 + 0.12 * math.sin(t * 11 + i * 1.7))
        o += (f'<path d="M{dx - 55} 0 Q{dx - 60} {-hh * 0.5:.0f} {dx} {-hh:.0f} Q{dx + 60} {-hh * 0.5:.0f} {dx + 55} 0 Z" '
              f'fill="{col}" opacity=".92"/>')
    return f'<g transform="translate({x},{y}) scale({s:.2f})">{o}</g>'


def house(x, y, s, t, fire=True):
    o = (f'<g transform="translate({x},{y}) scale({s:.2f})"><rect x="-200" y="-260" width="400" height="260" fill="#e9d8a6" '
         f'stroke="#5c3b0a" stroke-width="8"/><path d="M-240 -260 L0 -440 L240 -260 Z" fill="#9b2226" stroke="#5c3b0a" '
         f'stroke-width="8"/><rect x="-140" y="-210" width="100" height="90" fill="#ffb703" stroke="#5c3b0a" stroke-width="6"/>'
         f'<rect x="40" y="-210" width="100" height="90" fill="#9be7ff" stroke="#5c3b0a" stroke-width="6"/>'
         f'<rect x="-40" y="-120" width="80" height="120" fill="#5c3b0a"/></g>')
    if fire:
        o += flames(x - 90 * s, y - 210 * s, 0.6 * s, t)
        o += "".join(f'<circle cx="{x - 90 * s + 30 * math.sin(t * 2 + i):.0f}" cy="{y - 380 * s - ((t * 120 + i * 90) % 360):.0f}" '
                     f'r="{40 + 10 * i}" fill="#555" opacity=".35"/>' for i in range(3))
    return o


def rocket(x, y, t, col="#ff2d95"):
    return (f'<g transform="translate({x},{y}) rotate({20 * math.sin(t * 5):.0f})"><rect x="-14" y="-70" width="28" height="90" '
            f'rx="6" fill="{col}"/><path d="M-14 -70 L0 -100 L14 -70 Z" fill="#ffd60a"/></g>')


def hook_image(t, a, W, D):
    """House on fire (left), Balotelli celebrating with the ball (right)."""
    out = house(300, 1500, 1.0, t)
    out += player(780, 1560, 0.42, face="joy", mouth=m(a), pose="celebrate", tilt=6 * math.sin(t * 6), **BAL)
    return out + ball_svg(900, 1800 - 120 * abs(math.sin(t * 5)), 44, rot=t * 200)


def s0(t, a, W, D):  # hook
    out = hook_image(t, a, W, D)
    tm = wa(W, ["marcó", "marco"], D * 0.6)
    if t >= tm:
        out += board(780, 1000, "¡GOL!", 0.3 + 0.5 * ease((t - tm) / 0.3), w=520, fs=130)
    return out


def s1(t, a, W, D):  # bathroom: rockets go off, fire on "incendian"
    tf = wa(W, ["incendian", "baño", "bano"], D * 0.45)
    out = ""
    for i, x in enumerate((360, 540, 720)):
        y = 1380 - (((t * 400) + i * 150) % 600)
        out += rocket(x, y, t + i, col=("#ff2d95", "#3ddc97", "#00e5ff")[i])
    if t >= tf:
        out += flames(540, 1300, 1.2 * ease((t - tf) / 0.4) + 0.05, t)
        out += board(540, 820, "¡FUEGO!", 0.3 + 0.5 * ease((t - tf) / 0.3), col="#ff7a00", w=640, fs=124)
    out += player(840, 1560, 0.4, face="shock", flip=True, **BAL)
    return out


def s2(t, a, W, D):  # firefighter puts it out; next day, Old Trafford ("DERBI" board)
    td = wa(W, ["derbi"], D * 0.5)
    if t < td:
        out = house(380, 1500, 0.95, t, fire=True)
        out += (f'<path d="M790 1360 Q600 {1180 + 30 * math.sin(t * 8):.0f} 380 1300" stroke="#5ec8ff" stroke-width="34" '
                f'fill="none" stroke-linecap="round" opacity=".85"/>')
        out += player(860, 1560, 0.4, face="smile", mouth=m(a), flip=True, hands=((-150, 240), (-170, -40)), **FIRE)
        out += board(540, 820, "BOMBEROS", 0.8, col="#ff3b1f", w=760, fs=110)
    else:
        out = player(320, 1600, 0.42, face="smile", mouth=m(a), **BAL)
        out += player(760, 1600, 0.42, face="smile", flip=True, **UTD)
        out += board(540, 880, "AL DÍA SIGUIENTE", 0.3 + 0.5 * ease((t - td) / 0.3), col="#ffffff", w=1100, fs=96)
    return out


def s3(t, a, W, D):  # scores, lifts the shirt: "WHY ALWAYS ME?"
    tc = wa(W, ["camiseta"], D * 0.35)
    shirt = BAL_T if t >= tc else BAL
    out = player(540, 1580, 0.46, face="smile", mouth=m(a), pose="celebrate" if t >= tc else "stand", **shirt)
    if t >= tc:
        k = ease((t - tc) / 0.35)
        out += (f'<g transform="translate(540,900) scale({0.3 + 0.7 * k:.2f})"><rect x="-400" y="-120" width="800" height="240" '
                f'rx="30" fill="#ffffff" stroke="#6cabdd" stroke-width="10"/><text x="0" y="-10" {FONT} font-size="88" '
                f'fill="#111111">WHY ALWAYS</text><text x="0" y="80" {FONT} font-size="88" fill="#111111">ME?</text></g>')
    else:
        out += ball_svg(540, 1200, 60, rot=t * 300)
    return out


def s4(t, a, W, D):  # 1-6 on the scoreboard background, then the safety campaign poster
    tc = wa(W, ["campaña", "campana"], D * 0.6)
    if t < tc:
        out = player(540, 1620, 0.42, face="joy", mouth=m(a), pose="celebrate", tilt=6 * math.sin(t * 7), **BAL)
        out += confetti_fall(t, seed=32, n=60)
    else:
        k = ease((t - tc) / 0.35)
        out = (f'<g transform="translate(540,1420) scale({0.3 + 0.7 * k:.2f})"><rect x="-330" y="-230" width="660" height="400" '
               f'rx="24" fill="#ffd60a" stroke="#111" stroke-width="10"/><text x="0" y="-120" {FONT} font-size="72" '
               f'fill="#111">¡CUIDADO</text><text x="0" y="-40" {FONT} font-size="72" fill="#111">CON LOS</text>'
               f'<text x="0" y="40" {FONT} font-size="72" fill="#111">PETARDOS!</text></g>')
        out += player(540, 1600, 0.34, face="smile", mouth=m(a), **BAL)
    return out


def s5(t, a, W, D):  # CTA + loop: same image as the hook
    return hook_image(t, a, W, D)


SCENES = [
    dict(bg=bg_stadium(night=True, seed=32), fn=s0, h="Le ardió la casa...", sub="...y al día siguiente marcó"),
    dict(bg=bg_room(wall="#cde7f0", floor="#d9d9d9"), fn=s1, h="Mario Balotelli", sub="Octubre de 2011"),
    dict(bg=bg_neon_city(seed=11), fn=s2, h="Bomberos... y derbi", sub="Old Trafford"),
    dict(bg=bg_stadium(night=False, seed=45), fn=s3, h="Su celebración", sub="«¿Por qué siempre yo?»"),
    dict(bg=bg_scoreboard("UNITED", "CITY", "1", "6", "#d62828", "#6cabdd", "OLD TRAFFORD · 23-10-2011"),
         fn=s4, h="United 1 - City 6", sub="Y luego, ¡campaña antipetardos!"),
    dict(bg=bg_stadium(night=True, seed=2011), fn=s5, h="¿Locura o genialidad?", sub="Comenta y sígueme"),
]

META = dict(
    title="Balotelli 2011: le ardió la casa y marcó al DERBI",
    thumb="#32 ¿POR QUÉ YO?",
    description="Balotelli: la víspera del derbi de Manchester de 2011 unos fuegos artificiales incendiaron su casa... y al "
                "día siguiente marcó en el 1-6 de Old Trafford con su camiseta 'Why always me?'. Locuras del fútbol #32.\n"
                "#shorts #balotelli #manchestercity #futbol #premierleague",
    tags=["Balotelli", "Why always me", "Balotelli fuegos artificiales", "derbi de Manchester", "United 1-6 City",
          "Locuras del fútbol", "curiosidades fútbol", "shorts"],
    pinned="¿Locura o genialidad? Mañana, Historias de los Mundiales #33. Sígueme para no perdértelo.",
    related="Locuras del fútbol #30 (Jorge Campos, el portero que jugaba de delantero) o la recopilación "
            "'24 curiosidades del fútbol'",
    made_for_kids=False,
)

facts = [
    ("La víspera del derbi (octubre de 2011), unos fuegos artificiales en el baño provocaron un incendio en casa de "
     "Balotelli y acudieron los bomberos",
     "Sky Sports ('Remembering when a firework set Mario Balotelli's house on fire'); The Week ('Fireworks as Balotelli asks "
     "why always me?'); Goal ('Mythbuster: Balotelli set his own house on fire') (vía buscador, 22/12). Quién los encendió: "
     "él dijo que un amigo -> no se dice en voz",
     "verificado"),
    ("Manchester United 1-6 Manchester City (Old Trafford, 23-10-2011); Balotelli marcó el primero y enseñó 'Why always me?'",
     "Yahoo Sports ('Balotelli scores on Man Utd, reveals Why always me? shirt'); mancity.com ('City DNA: Mario Balotelli - "
     "Why always me?'); Flashscore ('Flashback: the iconic Manchester derby') (vía buscador)",
     "verificado"),
    ("Días después fue la cara de una campaña de seguridad con fuegos artificiales en Manchester",
     "mancity.com ('Mario Balotelli on firework safety', octubre 2011); City AM ('It's a cracker: Balotelli face of firework "
     "safety drive'); The Drum (25-10-2011) (vía buscador). Nombre de la campaña omitido (TREACLE / Safe4Autumn)",
     "verificado"),
]
