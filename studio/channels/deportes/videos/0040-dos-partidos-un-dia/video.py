"""LOCURAS DEL FÚTBOL #40 — Len Shackleton (25-12-1940): dos partidos el mismo día con dos equipos distintos.

Hecho histórico cerrado. Navidad de 1940 (fútbol de guerra): Shackleton juega por la mañana con el Bradford Park Avenue
(en Leeds) y por la tarde, como jugador invitado, con el Bradford City (contra el Huddersfield). En la guerra se
permitían los "guest players". Tommy Lawton hizo lo mismo ese día (no se dice en voz).
Evitado en voz: marcadores y goles de Shackleton (las fuentes discrepan: 2-1 y 4-3 según readtheleague; Wikipedia
dice que marcó en los dos), rivales concretos y su apodo.
Fonética en LINES: "Sháckelton", "Brádford Park Ávenue", "Brádford Siti". En pantalla, nombres originales.

CRECIMIENTO.md §11: situación imposible (2 partidos, 2 equipos, 1 día), "2 PARTIDOS" enorme desde el fotograma 0,
5 frases, ~60 palabras, objetivo 20-24 s, primera frase = título en voz. Tema navideño (25-12).
Ganchos (hookscore.py, calibrado en inglés: todo WEAK, se decide a mano):
  1. "Dos partidos en un día... con dos equipos distintos."  <- ELEGIDO: cifra en la 1.ª palabra + imposible;
     bucle: "...y él jugó..." -> "Dos partidos en un día...".
  2. "Por la mañana jugó con un equipo... y por la tarde con su rival."  (sin cifra al principio)
  3. "¿Se puede jugar con dos equipos el mismo día?"                    (pregunta floja)
Título + portada (title.py): "2 partidos en un día con 2 equipos distintos" (44 car.) + "MAÑANA UNO, TARDE OTRO".
Cierre del canal (ESTADIO.md): al decir "comenta", barra del estadio (45/50) con "¡Comenta y sales en la grada!";
desaparece en los últimos 0,35 s para que el bucle empalme con la imagen del gancho.
"""
import math
from art import player, bg_stadium, bg_room, bg_scoreboard
from core import ease, wt

TAG = "LOCURAS DEL FÚTBOL #40"
SUBS, GOAL = 45, 50  # suscriptores y meta del césped

LINES = [
    "Dos partidos en un día... con dos equipos distintos.",
    "Navidad de mil novecientos cuarenta, Inglaterra en guerra: Len Sháckelton juega por la mañana con el Brádford Park Ávenue.",
    "Y por la tarde se cambia de camiseta y juega con el Brádford Siti, el otro equipo de su ciudad.",
    "En la guerra, un jugador podía jugar de invitado con otro club.",
    "¿Tú aguantarías dos partidos en Navidad? Comenta y sales en la grada... él jugó...",
]

FONT = 'font-family="DejaVu Sans" font-weight="bold" text-anchor="middle"'
# Camisetas genéricas sin escudos: "equipo de la mañana" verde y blanco, "equipo de la tarde" a rayas granate y ámbar.
SHACK = dict(skin="light", hair="short", haircol="#2b1d14", num="10")
PA = dict(SHACK, shirt="#1e7a3a", shorts="#ffffff", numcol="#ffffff")
CITY = dict(SHACK, shirt="#8a1538", shirt2="#f2a900", stripes=True, shorts="#111111", numcol="#ffffff")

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


def snow(t, seed=0):
    o = ""
    for i in range(40):
        x = (i * 97 + seed) % 1080 + 20 * math.sin(t * 1.5 + i)
        y = (i * 211 + 120 * t * (1 + i % 3)) % 1920
        o += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{6 + i % 4}" fill="#ffffff" opacity=".8"/>'
    return o


# Cifra en grande desde el fotograma 0 (en el fondo: sin fundido).
HOOK_TXT = (f'<text x="540" y="600" {FONT} font-size="160" fill="#ffd60a" stroke="#111" stroke-width="14" '
            f'paint-order="stroke">2 PARTIDOS</text><text x="540" y="730" {FONT} font-size="96" fill="#ffffff" stroke="#111" '
            f'stroke-width="10" paint-order="stroke">EN 1 SOLO DÍA</text>')
HOOK_BG = bg_stadium(night=True, seed=40) + HOOK_TXT


def sun(x=880, y=330, col="#ffd166"):
    return f'<circle cx="{x}" cy="{y}" r="90" fill="{col}" opacity=".9"/>'


def hook_image(t, a):
    o = snow(t)
    o += player(300, 1650 + 6 * math.sin(t * 4), 0.42, face="smile", mouth=m(a), ball=True, **PA)
    o += player(780, 1650 + 6 * math.sin(t * 4 + 1), 0.42, face="smile", flip=True, **CITY)
    o += f'<text x="540" y="1560" {FONT} font-size="120" fill="#ffffff" stroke="#111" stroke-width="8" paint-order="stroke">=</text>'
    return o


def s0(t, a, W, D):  # gancho: "2 PARTIDOS" ya en el fotograma 0
    o = hook_image(t, a)
    te = wa(W, ["equipos"], D * 0.7)
    if t >= te:
        o += board(540, 1020, "¡2 EQUIPOS!", 0.3 + 0.55 * ease((t - te) / 0.3), col="#ff3b1f", w=820, fs=110)
    return o


def s1(t, a, W, D):  # Navidad 1940, por la mañana: Park Avenue
    tm = wa(W, ["mañana"], D * 0.6)
    o = snow(t, 30) + sun(900, 520)
    o += board(540, 880, "25-12-1940", 0.8, col="#ffffff", w=720, fs=110)
    o += player(540, 1660, 0.44, face="smile", mouth=m(a), ball=True, **PA)
    if t >= tm:
        o += board(540, 1130, "MAÑANA: PARK AVENUE", 0.3 + 0.42 * ease((t - tm) / 0.3), col="#3ddc97", w=1180, fs=84)
    return o


def s2(t, a, W, D):  # por la tarde: cambio de camiseta, Bradford City
    tc = wa(W, ["camiseta"], D * 0.35)
    k = ease((t - tc) / 0.5)
    o = sun(880, 330 + 200 * ease(t / D), "#ff8c42")
    kit = CITY if t >= tc + 0.25 else PA
    o += player(540, 1660, 0.44, face="shock" if t < tc + 0.25 else "smile", mouth=m(a), tilt=8 * math.sin(k * math.pi), **kit)
    ts = wa(W, ["Siti", "City", "Citi"], D * 0.6)
    if t >= ts:
        o += board(540, 1100, "TARDE: BRADFORD CITY", 0.3 + 0.42 * ease((t - ts) / 0.3), col="#f2a900", w=1180, fs=84)
    return o


def s3(t, a, W, D):  # en la guerra: jugador invitado
    ti = wa(W, ["invitado"], D * 0.6)
    o = snow(t, 60)
    o += board(540, 880, "FÚTBOL DE GUERRA", 0.8, col="#ffffff", w=1100, fs=86)
    o += player(300, 1660, 0.4, face="smile", mouth=m(a), **PA)
    o += player(780, 1660, 0.4, face="smile", flip=True, hands=((-160, -180), (160, -180)), **CITY)
    if t >= ti:
        o += board(540, 1130, "¡JUGADOR INVITADO!", 0.3 + 0.42 * ease((t - ti) / 0.3), col="#ffd60a", w=1100, fs=90)
    return o


def s4(t, a, W, D):  # marcador AM/PM (no hay resultado que ordenar); "comenta" -> barra del estadio; bucle: gancho
    tc = wa(W, ["comenta"], D * 0.5)
    if t < tc:
        o = player(540, 1700, 0.38, face="smile", mouth=m(a), **CITY)
        o += (f'<text x="540" y="430" {FONT} font-size="84" fill="#ffffff" stroke="#111" stroke-width="10" '
              f'paint-order="stroke">¿TÚ AGUANTARÍAS</text><text x="540" y="530" {FONT} font-size="84" fill="#ffffff" '
              f'stroke="#111" stroke-width="10" paint-order="stroke">DOS PARTIDOS?</text>')
        return o
    o = HOOK_BG + hook_image(t, a)  # tapa el marcador: el último fotograma es el del gancho
    if t < D - 0.35:
        o += stadium_bar(t, tc, y=1000)
    return o


SCENES = [
    dict(bg=HOOK_BG, fn=s0),
    dict(bg=bg_stadium(night=False, seed=1940), fn=s1, h="Por la mañana", sub="Bradford Park Avenue"),
    dict(bg=bg_room(wall="#c9b79c", floor="#6b4f3a"), fn=s2, h="Por la tarde"),
    dict(bg=bg_stadium(night=True, seed=404), fn=s3, h="¿Y eso vale?"),
    dict(bg=bg_scoreboard("MAÑANA", "TARDE", "AM", "PM", "#1e7a3a", "#8a1538", "25-12-1940 · 2 PARTIDOS, 2 EQUIPOS"), fn=s4),
]

META = dict(
    title="2 partidos en un día con 2 equipos distintos",
    thumb="MAÑANA UNO, TARDE OTRO",
    description="Navidad de 1940, Inglaterra en plena guerra: Len Shackleton juega por la mañana con el Bradford Park "
                "Avenue y por la tarde, como jugador invitado, con el Bradford City, el otro equipo de su ciudad. "
                "Dos partidos, dos equipos, un solo día. Locuras del fútbol #40.\n"
                "Y comenta: sales en la grada de El Estadio de la Afición.\n"
                "#shorts #futbol #navidad #shackleton #bradford #curiosidadesfutbol",
    tags=["Len Shackleton", "dos partidos en un día", "fútbol en Navidad", "Navidad 1940", "Bradford City",
          "Locuras del fútbol", "curiosidades fútbol", "shorts fútbol"],
    pinned="¿Tú aguantarías dos partidos en Navidad? Mañana, más. Comenta y sales en la grada del estadio",
    related="Ya hay 4 aficionados en mi estadio",
    made_for_kids=False,
)

facts = [
    ("Len Shackleton jugó dos partidos el 25-12-1940: por la mañana con el Bradford Park Avenue y por la tarde con el "
     "Bradford City",
     "readtheleague.com ('The First Maverick'); footballsite.co.uk ('DYK16 Christmas Day': dos jugadores famosos "
     "jugaron dos partidos con clubes distintos ese día); Radio Newark ('Football at Christmas'); the1888letter.com "
     "('Festive Football in Great Britain') (vía buscador, 25/12)",
     "verificado"),
    ("En el fútbol de guerra se permitían jugadores invitados ('guest players') de otros clubes",
     "readtheleague.com; Wikipedia 'Len Shackleton'; FourFourTwo ('What happened to football on Christmas Day?')",
     "verificado"),
]
