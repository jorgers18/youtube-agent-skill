"""LOCURAS DEL FÚTBOL #37 — Sam Bartram, el portero que se quedó solo en la niebla (Navidad de 1937).

Hecho histórico cerrado. Chelsea-Charlton Athletic (First Division, Stamford Bridge, 25-12-1937). Una niebla espesa
obliga al árbitro a suspender el partido (1-1, hacia el minuto 60-61). El portero del Charlton, Sam Bartram, no se
entera y sigue en su portería; un policía sale de la niebla y le dice que el partido se suspendió hace un cuarto de
hora. Cuando vuelve al vestuario, sus compañeros ya están cambiados.
Evitado en voz: el minuto de la suspensión (60/61 según fuente) y el marcador (solo va en el marcador del fondo).
Los "15 minutos" salen de la autobiografía de Bartram (el policía: "se suspendió hace un cuarto de hora"); Snopes
dice que la prensa de 1937 respalda lo esencial. Se dice "un cuarto de hora" atribuido al policía.
Fonética en LINES: "Chélsi", "Chárlton". En pantalla, nombres originales.

CRECIMIENTO.md §11: situación imposible (un portero jugando un partido que ya no existe), "15 MIN" enorme desde el
fotograma 0, 5 frases, 62 palabras, objetivo 20-23 s, primera frase = título en voz. Tema navideño (25-12).
Ganchos (hookscore.py, calibrado en inglés: todo WEAK, se decide a mano):
  1. "Quince minutos en la portería... sin partido."        33  <- ELEGIDO: cifra en la 1.ª palabra + imposible;
     el bucle cierra con "...y él siguió..." -> "Quince minutos en la portería...".
  2. "El partido había acabado y el portero seguía."       31  (sin cifra)
  3. "¿Se puede jugar un partido que ya no existe?"          32  (pregunta; tarda)
Título + portada (title.py): "15 minutos en la portería sin partido" (37 car., 96/100) + "SOLO EN LA NIEBLA".
Cierre del canal (ESTADIO.md): al decir "comenta", barra del estadio (44/50) con "¡Comenta y sales en la grada!";
desaparece en los últimos 0,35 s para que el bucle empalme con la imagen del gancho.
"""
import math
from art import player, person, ball_svg, bg_stadium, bg_pitch, bg_scoreboard
from core import ease, wt

TAG = "LOCURAS DEL FÚTBOL #37"
SUBS, GOAL = 44, 50  # suscriptores (curl 23/12/2026) y meta del césped

LINES = [
    "Quince minutos en la portería... sin partido.",
    "Navidad de mil novecientos treinta y siete: Chélsi contra Chárlton, y entra una niebla tremenda.",
    "El árbitro suspende el partido... pero el portero del Chárlton no se entera.",
    "Se queda solo, esperando, hasta que un policía le dice: se suspendió hace un cuarto de hora.",
    "¿Te habría pasado a ti? Comenta y sales en la grada... y él siguió...",
]

FONT = 'font-family="DejaVu Sans" font-weight="bold" text-anchor="middle"'
# Camisetas genéricas sin escudos: Chelsea azul, Charlton rojo; portero del Charlton de verde oscuro (1937).
CHE = dict(skin="light", hair="short", haircol="#3a2a1a", shirt="#1f4fbf", shorts="#ffffff", num="9", numcol="#ffffff")
CHA = dict(skin="light", hair="short", haircol="#6b4a2a", shirt="#d62828", shorts="#ffffff", num="7", numcol="#ffffff")
GK = dict(skin="light", hair="curly", haircol="#c46a2a", shirt="#2f5d3a", shorts="#111111", num="1", numcol="#ffffff")
REF = dict(skin="light", hair="buzz", haircol="#444444", shirt="#111111", shorts="#111111", num="", numcol="#ffffff")
COP = dict(skin="light", hair="buzz", haircol="#3a2a1a", shirt="#1b2440", pants="#1b2440", cap="#1b2440")


def wa(W, keys, default):
    """First time any of `keys` is said (Whisper writes numbers as digits, so pass both forms)."""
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
            f'{SUBS} / {GOAL} · CÉSPED</text>'
            f'<text x="540" y="{y + 140}" {FONT} font-size="64" fill="#ffd60a">¡COMENTA Y SALES</text>'
            f'<text x="540" y="{y + 222}" {FONT} font-size="64" fill="#ffd60a">EN LA GRADA!</text></g>')


def fog(t, op=0.8, seed=0):
    """Bancos de niebla que se mueven despacio."""
    o = f'<rect width="1080" height="1920" fill="#dfe4ea" opacity="{op * 0.55:.2f}"/>'
    for i in range(7):
        x = (i * 230 + 40 * t * (1 + i % 3) + seed) % 1500 - 210
        y = 500 + i * 190
        o += f'<ellipse cx="{x:.0f}" cy="{y}" rx="380" ry="120" fill="#f1f3f6" opacity="{op * 0.6:.2f}"/>'
    return o


def goal_frame(x=540, y=1700, w=620, h=300):
    return (f'<g stroke="#ffffff" stroke-width="16" fill="none"><path d="M{x - w // 2} {y} V{y - h} H{x + w // 2} V{y}"/></g>'
            f'<g stroke="#ffffff" stroke-width="3" opacity=".5">'
            + "".join(f'<line x1="{x - w // 2 + i * 40}" y1="{y - h}" x2="{x - w // 2 + i * 40}" y2="{y}"/>' for i in range(w // 40 + 1))
            + '</g>')


# Cifra en grande desde el fotograma 0 (en el fondo: sin fundido).
HOOK_TXT = (f'<text x="540" y="600" {FONT} font-size="230" fill="#ffd60a" stroke="#111" stroke-width="14" '
            f'paint-order="stroke">15 MIN</text><text x="540" y="730" {FONT} font-size="86" fill="#ffffff" stroke="#111" '
            f'stroke-width="10" paint-order="stroke">SIN PARTIDO</text>')
HOOK_BG = bg_stadium(night=True, seed=37) + goal_frame() + HOOK_TXT


def keeper(t, a, x=540, y=1640, s=0.42, face="smile"):
    return player(x + 10 * math.sin(t * 2.2), y, s, face=face, mouth=m(a),
                  hands=((-190, -60 + 15 * math.sin(t * 3)), (190, -60 + 15 * math.sin(t * 3 + 1))), **GK)


def hook_image(t, a):
    return fog(t, 0.35) + keeper(t, a) + HOOK_TXT  # la cifra por encima de la niebla


def s0(t, a, W, D):  # gancho: "15 MIN" ya en el fotograma 0
    o = hook_image(t, a)
    ts = wa(W, ["partido"], D * 0.7)
    if t >= ts:
        o += board(540, 1020, "¿Y LOS DEMÁS?", 0.3 + 0.55 * ease((t - ts) / 0.3), col="#ff3b1f", w=860, fs=96)
    return o


def s1(t, a, W, D):  # Chelsea-Charlton, Navidad 1937; entra la niebla
    tn = wa(W, ["niebla"], D * 0.8)
    o = player(300, 1640, 0.4, face="smile", mouth=m(a), ball=True, **CHE)
    o += player(780, 1640, 0.4, face="smile", flip=True, **CHA)
    o += board(540, 900, "25-12-1937", 0.8, col="#ffffff", w=720, fs=110)
    if t >= tn:
        o += fog(t, ease((t - tn) / 0.6), seed=50)
        o += board(540, 1150, "¡NIEBLA!", 0.3 + 0.5 * ease((t - tn) / 0.3), col="#ff3b1f", w=620, fs=110)
    return o


def s2(t, a, W, D):  # el árbitro suspende y todos se van... menos el portero
    tp = wa(W, ["portero"], D * 0.6)
    k = ease((t - wa(W, ["suspende"], D * 0.25)) / 1.2)
    o = keeper(t, a if t >= tp else 0, x=820, y=1700, s=0.36)
    o += player(300, 1600, 0.36, face="smile", mouth=m(a) if t < tp else None,
                hands=((-150, 240), (170, -170)), **REF)
    for i, kit in enumerate((CHE, CHA, CHE)):  # se van hacia la izquierda
        o += player(180 + i * 170 - 700 * k, 1760, 0.28, face="smile", flip=True, **kit)
    o += fog(t, 0.75, seed=120)
    o += board(540, 900, "SUSPENDIDO", 0.8, col="#ffffff", w=860, fs=100)
    if t >= tp:
        o += board(700, 1200, "¿Y ÉL?", 0.3 + 0.5 * ease((t - tp) / 0.3), col="#ffd60a", w=480, fs=110)
    return o


def s3(t, a, W, D):  # solo en la portería; aparece el policía
    tc = wa(W, ["policía", "policia"], D * 0.45)
    o = goal_frame(540, 1500, 700, 340)
    o += keeper(t, 0, x=540, y=1480, s=0.36, face="smile" if t < tc else "shock")
    if t >= tc:
        k = ease((t - tc) / 0.8)
        o += person(1200 - 300 * k, 1700, 0.4, face="smile", mouth=m(a), flip=True,
                    hands=((-150, 240), (-200, -150)), **COP)
    o += fog(t, 0.7, seed=200)
    o += board(540, 880, "15 MIN SOLO", 0.8, col="#ffd60a", w=860, fs=100)
    if t >= tc:
        o += board(540, 1080, "«SE ACABÓ HACE RATO»", 0.3 + 0.4 * ease((t - tc) / 0.3), col="#ffffff", w=1000, fs=72)
    return o


def s4(t, a, W, D):  # marcador 1-1 suspendido; al decir "comenta", barra del estadio; bucle: termina en el gancho
    tc = wa(W, ["comenta"], D * 0.5)
    if t < tc:
        o = keeper(t, a, x=540, y=1700, s=0.36)
        o += (f'<text x="540" y="430" {FONT} font-size="84" fill="#ffffff" stroke="#111" stroke-width="10" '
              f'paint-order="stroke">¿TE HABRÍA</text><text x="540" y="530" {FONT} font-size="84" fill="#ffffff" '
              f'stroke="#111" stroke-width="10" paint-order="stroke">PASADO A TI?</text>')
        return o
    o = HOOK_BG + hook_image(t, a)  # tapa el marcador: el último fotograma es el del gancho
    if t < D - 0.35:
        o += stadium_bar(t, tc, y=1000)
    return o


SCENES = [
    dict(bg=HOOK_BG, fn=s0),
    dict(bg=bg_stadium(night=False, seed=1937), fn=s1, h="Navidad de 1937", sub="Chelsea - Charlton"),
    dict(bg=bg_pitch(), fn=s2, h="Partido suspendido"),
    dict(bg=bg_stadium(night=True, seed=15), fn=s3, h="Solo en la portería"),
    dict(bg=bg_scoreboard("CHELSEA", "CHARLTON", "1", "1", "#1f4fbf", "#d62828", "SUSPENDIDO POR NIEBLA"), fn=s4),
]

META = dict(
    title="15 minutos en la portería sin partido",
    thumb="SOLO EN LA NIEBLA",
    description="Navidad de 1937, Chelsea-Charlton en Stamford Bridge: la niebla obliga a suspender el partido, pero el "
                "portero del Charlton, Sam Bartram, no se entera y sigue en su portería hasta que un policía le dice "
                "que se suspendió hace un cuarto de hora. Locuras del fútbol #37.\n"
                "Y comenta: sales en la grada de El Estadio de la Afición.\n"
                "#shorts #futbol #navidad #samBartram #curiosidadesfutbol",
    tags=["Sam Bartram", "portero en la niebla", "Chelsea Charlton 1937", "fútbol en Navidad", "partido suspendido niebla",
          "Locuras del fútbol", "curiosidades fútbol", "shorts fútbol"],
    pinned="¿Te habrías quedado tú también en la portería? Esta noche, otra locura. Y comenta: sales en la grada del estadio",
    related="Ya hay 4 aficionados en mi estadio",
    made_for_kids=False,
)

facts = [
    ("Chelsea-Charlton en Stamford Bridge el 25-12-1937; partido suspendido por niebla (1-1, hacia el min. 60-61)",
     "Wikipedia ('Sam Bartram'); Gulf News ('Sam Bartram—the goalkeeper who kept playing...'); Snopes ('Is This Soccer "
     "Goalkeeper Lost in the Fog?') (vía buscador, 24/12). Minuto no dicho en voz",
     "verificado"),
    ("El portero del Charlton (Sam Bartram) no se enteró y siguió en su portería",
     "Wikipedia; Snopes (la prensa de 1937, AP del 27-12-1937, lo respalda); FourFourTwo ('The amazing history of "
     "Christmas Day football') (vía buscador)",
     "verificado"),
    ("Un policía le dijo que el partido se había suspendido hace un cuarto de hora (unos 15 minutos)",
     "Autobiografía de Bartram citada por Gulf News y Snopes; Kottke ('The goalkeeper who got lost in the fog') "
     "(vía buscador). Dato DUDOSO en el detalle: viene del relato del propio Bartram",
     "verificado"),
]
