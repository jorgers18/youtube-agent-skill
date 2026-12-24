"""LOCURAS DEL FÚTBOL #38 — Norwich 18-0 Brighton (Navidad de 1940): completaron el equipo con aficionados.

Hecho histórico cerrado. Norwich City-Brighton & Hove Albion (liga regional de guerra, Carrow Road, 25-12-1940).
El Brighton llega con muy pocos jugadores (5 según la web del club; 4 según otras fuentes) y completa el once con
voluntarios de la grada (algunos, soldados). Pierde 18-0. Al ser fútbol de guerra no cuenta como récord oficial.
Evitado en voz: el número exacto de jugadores que llegaron (4/5 según fuente), "oficial", "liga" y el público (1.419).
Fonética en LINES: "Nórich", "Bráiton". En pantalla, nombres originales.

CRECIMIENTO.md §11: cifra absurda (18-0) + situación imposible (jugar con aficionados), "18-0" enorme desde el
fotograma 0, 5 frases, 57 palabras, objetivo 19-22 s, primera frase = título en voz. Tema navideño (25-12).
Ganchos (hookscore.py, calibrado en inglés: todo WEAK, se decide a mano):
  1. "Perdieron dieciocho a cero en Navidad... con aficionados."   34  <- ELEGIDO: cifra en la 2.ª palabra +
     imposible; el bucle cierra con "...como ellos, que..." -> "Perdieron dieciocho a cero...".
  2. "Bajaron de la grada a jugar... y perdieron 18-0."           32  (la cifra llega tarde)
  3. "¿Jugarías tú un partido profesional en Navidad?"           30  (pregunta floja)
Título + portada (title.py): "Perdieron 18-0 en Navidad con aficionados" (42 car., 97/100) + "LA GRADA SALTÓ AL CAMPO".
Cierre del canal (ESTADIO.md): al decir "comenta", barra del estadio (44/50) con "¡Comenta y sales en la grada!";
desaparece en los últimos 0,35 s para que el bucle empalme con la imagen del gancho.
"""
import math
from art import player, person, ball_svg, bg_stadium, bg_pitch, bg_scoreboard, bg_room
from core import ease, wt

TAG = "LOCURAS DEL FÚTBOL #38"
SUBS, GOAL = 44, 50  # suscriptores (curl 23/12/2026) y meta del césped

LINES = [
    "Perdieron dieciocho a cero en Navidad... con aficionados.",
    "Inglaterra, Navidad de mil novecientos cuarenta, en plena guerra: el Bráiton va a jugar contra el Nórich.",
    "Llegan tan pocos jugadores que completan el equipo con gente de la grada.",
    "Resultado: Nórich dieciocho, Bráiton cero.",
    "¿Tú habrías saltado al campo? Comenta y sales en la grada... como ellos, que...",
]

FONT = 'font-family="DejaVu Sans" font-weight="bold" text-anchor="middle"'
# Camisetas genéricas sin escudos: Norwich amarillo y verde, Brighton a rayas azules y blancas.
NOR = dict(skin="light", hair="short", haircol="#3a2a1a", shirt="#ffd60a", shorts="#1e7a3a", num="9", numcol="#1e7a3a")
BRI = dict(skin="light", hair="short", haircol="#6b4a2a", shirt="#1f5fbf", shirt2="#ffffff", stripes=True,
           shorts="#ffffff", num="4", numcol="#111111")
FANS = [dict(skin="light", hair="short", haircol="#3a2a1a", shirt="#7a5c3a", pants="#3b3b3b", cap="#4a4a4a"),
        dict(skin="tan", hair="buzz", haircol="#111111", shirt="#556b2f", pants="#556b2f", cap="#556b2f"),  # soldado
        dict(skin="light", hair="curly", haircol="#c46a2a", shirt="#8a1c1c", pants="#22223b"),
        dict(skin="brown", hair="short", haircol="#111111", shirt="#2b4a6b", pants="#3b3b3b", glasses=True)]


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
HOOK_TXT = (f'<text x="540" y="620" {FONT} font-size="300" fill="#ffd60a" stroke="#111" stroke-width="14" '
            f'paint-order="stroke">18-0</text><text x="540" y="740" {FONT} font-size="84" fill="#ffffff" stroke="#111" '
            f'stroke-width="10" paint-order="stroke">CON AFICIONADOS</text>')
HOOK_BG = bg_stadium(night=True, seed=38) + HOOK_TXT


def fans_team(t, y=1640, s=0.3, face="sad", a=0):
    """El 'equipo' del Brighton: dos jugadores y dos aficionados de calle."""
    o = player(150, y + 6 * math.sin(t * 4), s, face=face, mouth=m(a), **BRI)
    o += person(410, y + 6 * math.sin(t * 4 + 1), s, face=face, **FANS[0])
    o += person(670, y + 6 * math.sin(t * 4 + 2), s, face=face, **FANS[1])
    o += player(930, y + 6 * math.sin(t * 4 + 3), s, face=face, **dict(BRI, num="7", skin="tan"))
    return o


def hook_image(t, a):
    return snow(t) + fans_team(t, 1640, 0.32, "sad", a)


def s0(t, a, W, D):  # gancho: "18-0" ya en el fotograma 0
    o = hook_image(t, a)
    ta = wa(W, ["aficionados"], D * 0.7)
    if t >= ta:
        o += board(540, 1060, "¡DE LA GRADA!", 0.3 + 0.55 * ease((t - ta) / 0.3), col="#ff3b1f", w=860, fs=100)
    return o


def s1(t, a, W, D):  # Navidad 1940, guerra; Norwich contra Brighton
    tb = wa(W, ["Bráiton", "Brighton", "Braiton"], D * 0.6)
    o = snow(t, 30)
    o += board(540, 900, "25-12-1940", 0.8, col="#ffffff", w=720, fs=110)
    o += player(280, 1640, 0.4, face="smile", mouth=m(a) if t >= tb else None, **BRI)
    o += player(800, 1640, 0.4, face="smile", flip=True, ball=True, **NOR)
    if t >= tb:
        o += board(540, 1150, "EN PLENA GUERRA", 0.3 + 0.4 * ease((t - tb) / 0.3), col="#ffd60a", w=900, fs=84)
    return o


def s2(t, a, W, D):  # llegan pocos; la gente baja de la grada a completar el equipo
    tg = wa(W, ["grada"], D * 0.75)
    o = player(200, 1700, 0.34, face="shock", mouth=m(a), **BRI)
    o += player(380, 1700, 0.34, face="shock", **dict(BRI, num="7", skin="tan"))
    for i, f in enumerate(FANS):
        k = ease((t - tg + 1.2 - 0.25 * i) / 0.6)  # empiezan a bajar antes de decir "grada"
        x = 560 + i * 150
        y = 1250 + 450 * k
        o += person(x, y, 0.3, face="smile", hands=((-150, -200), (150, -200)), **f)
    o += board(540, 900, "FALTAN JUGADORES", 0.75, col="#ffffff", w=960, fs=86)
    if t >= tg:
        o += board(540, 1100, "¡VOLUNTARIOS!", 0.3 + 0.4 * ease((t - tg) / 0.3), col="#ffd60a", w=820, fs=96)
    return o


def s3(t, a, W, D):  # 18-0: el contador de goles sube
    t0 = wa(W, ["dieciocho", "18"], D * 0.45)
    n = int(min(18, max(0, (t - t0 + 0.6) / 0.07))) if t >= t0 - 0.6 else 0
    o = player(300, 1640, 0.4, face="smile", hands=((-170, -200), (170, -200)), **NOR)
    o += person(780, 1640, 0.4, face="sad", mouth=m(a), flip=True, **FANS[1])
    for j in range(min(n, 18)):  # balones en la red
        o += ball_svg(130 + (j % 9) * 102, 1180 + (j // 9) * 100, 40)
    o += board(540, 900, f"{n} - 0", 0.85, col="#ffd60a", w=640, fs=130)
    return o


def s4(t, a, W, D):  # marcador 18-0 (ganador primero); al decir "comenta", barra del estadio; bucle: gancho
    tc = wa(W, ["comenta"], D * 0.5)
    if t < tc:
        o = fans_team(t, 1640, 0.3, "smile", a)
        o += (f'<text x="540" y="430" {FONT} font-size="84" fill="#ffffff" stroke="#111" stroke-width="10" '
              f'paint-order="stroke">¿TÚ HABRÍAS</text><text x="540" y="530" {FONT} font-size="84" fill="#ffffff" '
              f'stroke="#111" stroke-width="10" paint-order="stroke">SALTADO?</text>')
        return o
    o = HOOK_BG + hook_image(t, a)  # tapa el marcador: el último fotograma es el del gancho
    if t < D - 0.35:
        o += stadium_bar(t, tc, y=1000)
    return o


SCENES = [
    dict(bg=HOOK_BG, fn=s0),
    dict(bg=bg_stadium(night=False, seed=1940), fn=s1, h="Navidad de 1940", sub="Norwich - Brighton"),
    dict(bg=bg_stadium(night=True, seed=118), fn=s2, h="¿Y el equipo?"),
    dict(bg=bg_pitch(), fn=s3, h="Lluvia de goles"),
    dict(bg=bg_scoreboard("NORWICH", "BRIGHTON", "18", "0", "#1e7a3a", "#1f5fbf", "25-12-1940 · FÚTBOL DE GUERRA"), fn=s4),
]

META = dict(
    title="Perdieron 18-0 en Navidad con aficionados",
    thumb="LA GRADA SALTÓ AL CAMPO",
    description="Navidad de 1940, en plena Segunda Guerra Mundial: el Brighton llega a Norwich con tan pocos jugadores "
                "que completa el equipo con voluntarios de la grada. Resultado: Norwich 18, Brighton 0. Locuras del "
                "fútbol #38.\n"
                "Y comenta: sales en la grada de El Estadio de la Afición.\n"
                "#shorts #futbol #navidad #norwich #brighton #curiosidadesfutbol",
    tags=["Norwich 18-0 Brighton", "fútbol en Navidad", "Navidad 1940", "aficionados jugaron", "goleada histórica",
          "Locuras del fútbol", "curiosidades fútbol", "shorts fútbol"],
    pinned="¿Tú habrías saltado al campo con el Brighton? Mañana, más. Comenta y sales en la grada del estadio",
    related="Ya hay 4 aficionados en mi estadio",
    made_for_kids=False,
)

facts = [
    ("Norwich City 18-0 Brighton & Hove Albion, Carrow Road, 25-12-1940 (fútbol de guerra, no oficial)",
     "Web oficial del Brighton ('When Christmas meant three games in three days!'); National Football Museum ('Twelve "
     "Games of Christmas: The Second World War'); playupliverpool.com ('Norwich City win 18-0') (vía buscador, 24/12)",
     "verificado"),
    ("El Brighton llegó con muy pocos jugadores y completó el equipo con voluntarios del público",
     "Web oficial del Brighton (5 jugadores + voluntarios de la grada); We Are Brighton ('All I want for Christmas is "
     "an 18-0 defeat at Norwich'); National Football Museum. Número exacto (4 o 5) DUDOSO: no se dice en voz",
     "verificado"),
]
