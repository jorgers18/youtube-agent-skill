"""LOCURAS DEL FÚTBOL #49 — 74 años y marcó en su debut profesional (Ezzeldin Bahader, Egipto, 2020).

Ezzeldin Bahader (nacido el 3-11-1945) ficha por el 6th of October Club (tercera división de Egipto). El 9-3-2020
debuta en un partido oficial contra Genius y marca de penalti. Guinness lo reconoce como el futbolista profesional en
activo más mayor del mundo (74 años y 125 días), por delante del portero israelí Isaak Hayik (73).
Evitado en voz: fecha exacta del título de Guinness (marzo u octubre de 2020 según fuente), "75 años" (algunos medios
redondean), resultado del partido, el requisito de dos partidos de 90 min.

CRECIMIENTO.md §11 y §13: "74 AÑOS" enorme desde el fotograma 0, 5 frases cortas, ~55 palabras, 19-23 s, primera
frase = título en voz. Tema nuevo (ni San Marino, ni Curazao, ni el 36-0).
Ganchos (hookscore.py, calibrado en inglés: se decide a mano):
  1. "Setenta y cuatro años... y marcó en su debut profesional."   <- ELEGIDO: cifra en la 1.ª palabra; bucle "...tenía..."
  2. "Un abuelo de 74 años fichó por un equipo profesional."      (más largo, sin el gol)
  3. "¿Con qué edad debutó el futbolista más viejo del mundo?"    (pregunta, cifra escondida)
Título + portada (title.py): "74 años y marcó en su debut profesional" (39 car.) + "¡EL ABUELO GOLEADOR!".
Cierre del canal (ESTADIO.md): barra 74/100, "FALTAN 26" (porterías) con "¡Comenta y sales en la grada!".
"""
import math
from art import player, person, ball_svg, bg_stadium, bg_pitch, bg_scoreboard, bg_trophyroom, trophy, confetti
from core import ease, wt

SUBS, GOAL = 74, 100  # suscriptores y siguiente meta (porterías y banquillos)
TAG = "LOCURAS DEL FÚTBOL #49"

LINES = [
    "Setenta y cuatro años... y marcó en su debut profesional.",
    "Ezzeldin Bahader, un abuelo egipcio, fichó en 2020 por un club de la tercera división de Egipto.",
    "En su primer partido oficial le pitaron un penalti... y lo metió.",
    "Guinness le dio el récord: el futbolista profesional más mayor del mundo.",
    "¿Hasta qué edad jugarías tú? Comenta y sales en la grada... porque tenía...",
]

FONT = 'font-family="DejaVu Sans" font-weight="bold" text-anchor="middle"'
# Camisetas genéricas sin escudos.
ABU = dict(skin="tan", hair="buzz", haircol="#e5e5e5", shirt="#d62828", shorts="#ffffff", num="9", numcol="#ffffff")
RIV = dict(skin="tan", hair="short", haircol="#111111", shirt="#1d4ed8", shorts="#1d4ed8", num="4", numcol="#ffffff")
GKR = dict(skin="tan", hair="short", haircol="#2b1d14", shirt="#facc15", shorts="#111111", num="1", numcol="#111111")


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


def stadium_bar(t, t0, y=800):
    """Cierre del canal: barra del estadio 74/100 + 'faltan 26' + '¡Comenta y sales en la grada!'."""
    k = ease((t - t0) / 0.35)
    fw = 884 * (SUBS / GOAL) * ease((t - t0) / 0.8)
    return (f'<g transform="translate(540,{y}) scale({0.4 + 0.6 * k:.2f}) translate(-540,{-y})">'
            f'<rect x="60" y="{y - 150}" width="960" height="470" rx="34" fill="#0d0f16" stroke="#3ddc97" stroke-width="10"/>'
            f'<text x="540" y="{y - 80}" {FONT} font-size="44" fill="#ffffff">ESTADIO SANTIAGO</text>'
            f'<rect x="90" y="{y - 40}" width="900" height="90" rx="45" fill="#1a1d2b" stroke="#ffffff" stroke-width="6"/>'
            f'<rect x="98" y="{y - 32}" width="{fw:.0f}" height="74" rx="37" fill="#3ddc97"/>'
            f'<text x="540" y="{y + 24}" {FONT} font-size="50" fill="#ffffff" stroke="#111" stroke-width="3" paint-order="stroke">'
            f'{SUBS} / {GOAL}</text>'
            f'<text x="540" y="{y + 110}" {FONT} font-size="40" fill="#ffffff">FALTAN {GOAL - SUBS} PARA LAS PORTERÍAS</text>'
            f'<text x="540" y="{y + 200}" {FONT} font-size="64" fill="#ffd60a">¡COMENTA Y SALES</text>'
            f'<text x="540" y="{y + 282}" {FONT} font-size="64" fill="#ffd60a">EN LA GRADA!</text></g>')


# Cifra en grande desde el fotograma 0 (en el fondo: sin fundido).
HOOK_TXT = (f'<text x="540" y="560" {FONT} font-size="300" fill="#ffd60a" stroke="#111" stroke-width="16" '
            f'paint-order="stroke">74</text><text x="540" y="690" {FONT} font-size="120" fill="#ffffff" stroke="#111" '
            f'stroke-width="10" paint-order="stroke">AÑOS</text>')
HOOK_BG = bg_stadium(night=True, seed=49) + HOOK_TXT


def cane(x, y):
    return (f'<path d="M{x} {y} V{y - 260} q0 -50 -50 -50" stroke="#8b5a2b" stroke-width="16" fill="none" '
            f'stroke-linecap="round"/>')


def hook_image(t, a):
    return player(540, 1690 + 4 * math.sin(t * 5), 0.42, face="joy", mouth=m(a), hands=((-170, -180), (170, -180)),
                  pose="celebrate", **ABU)


def s0(t, a, W, D):  # gancho: "74 AÑOS" desde el fotograma 0
    o = hook_image(t, a)
    tm = wa(W, ["debut", "marcó"], D * 0.55)
    if t >= tm:
        o += board(540, 900, "¡Y MARCÓ!", 0.3 + 0.5 * ease((t - tm) / 0.3), col="#3ddc97", w=800, fs=110)
    return o


def s1(t, a, W, D):  # abuelo egipcio, ficha en 2020, tercera división
    o = cane(250, 1760)
    o += player(400, 1700, 0.4, face="smile", mouth=m(a), hands=((-160, 240), (170, -160)), **ABU)
    tf = wa(W, ["fichó", "2020"], D * 0.45)
    if t >= tf:
        k = ease((t - tf) / 0.3)
        o += (f'<g transform="translate(800,980) rotate(5) scale({0.3 + 0.7 * k:.2f})"><rect x="-220" y="-170" width="440" '
              f'height="340" rx="14" fill="#ffffff" stroke="#111" stroke-width="8"/><text x="0" y="-90" {FONT} '
              f'font-size="56" fill="#111">CONTRATO</text><text x="0" y="0" {FONT} font-size="44" fill="#555">EGIPTO · 2020</text>'
              f'<path d="M-140 90 q40 -50 80 0 t80 0 t80 0" stroke="#1d4ed8" stroke-width="7" fill="none"/></g>')
    td = wa(W, ["tercera", "división"], D * 0.75)
    if t >= td:
        o += board(540, 620, "3.ª DIVISIÓN", 0.3 + 0.45 * ease((t - td) / 0.3), col="#ffd60a", w=1000, fs=110)
    return o


def s2(t, a, W, D):  # primer partido oficial: penalti... ¡y gol!
    tp = wa(W, ["metió"], D * 0.7)
    k = ease((t - tp) / 0.5) if t >= tp else 0
    o = player(860, 1520, 0.34, face="shock" if k > 0 else "smile", flip=True, tilt=-25 * k, **GKR)
    o += player(260, 1720, 0.4, face="joy" if k > 0 else "smile", mouth=m(a),
                pose="celebrate" if k > 0 else "stand", **ABU)
    o += ball_svg(420 + 520 * k, 1640 - 300 * k, 30, rot=t * 300 * (1 + k))
    o += (f'<text x="540" y="560" {FONT} font-size="80" fill="#ffffff" stroke="#111" stroke-width="10" '
          f'paint-order="stroke">PRIMER PARTIDO</text>')
    if k > 0:
        o += board(540, 900, "¡GOOOL!", 0.3 + 0.5 * k, col="#3ddc97", w=800, fs=130)
        o += confetti(seed=2020)
    return o


def s3(t, a, W, D):  # récord Guinness
    o = trophy(540, 1050, 1.1, label="RÉCORD")
    o += player(540, 1720, 0.4, face="joy", mouth=m(a), hands=((-160, -150), (160, -150)), **ABU)
    tg = wa(W, ["mayor", "mundo"], D * 0.6)
    if t >= tg:
        o += board(540, 560, "EL MÁS MAYOR", 0.3 + 0.5 * ease((t - tg) / 0.3), col="#ffd60a", w=1050, fs=104)
    return o


def s4(t, a, W, D):  # pregunta + "comenta" -> barra del estadio; bucle: imagen del gancho
    tc = wa(W, ["comenta"], D * 0.45)
    if t < tc:
        o = player(540, 1700, 0.4, face="smile", mouth=m(a), hands=((-150, 240), (170, -200)), **RIV)
        o += (f'<text x="540" y="430" {FONT} font-size="80" fill="#ffffff" stroke="#111" stroke-width="10" '
              f'paint-order="stroke">¿HASTA QUÉ EDAD</text><text x="540" y="530" {FONT} font-size="80" fill="#ffffff" '
              f'stroke="#111" stroke-width="10" paint-order="stroke">JUGARÍAS TÚ?</text>')
        return o
    o = HOOK_BG + hook_image(t, a)  # el último fotograma es el del gancho
    if t < D - 0.35:
        o += stadium_bar(t, tc, y=980)
    return o


SCENES = [
    dict(bg=HOOK_BG, fn=s0),
    dict(bg=bg_stadium(night=False, seed=2020), fn=s1, h="Ezzeldin Bahader", sub="Egipto, 2020"),
    dict(bg=bg_pitch(), fn=s2),
    dict(bg=bg_trophyroom(), fn=s3, h="Récord Guinness"),
    dict(bg=bg_stadium(night=True, seed=74), fn=s4),
]

META = dict(
    title="74 años y marcó en su debut profesional",
    thumb="¡EL ABUELO GOLEADOR!",
    description="Ezzeldin Bahader, un abuelo egipcio nacido en 1945, fichó en 2020 por el 6th of October Club, de la "
                "tercera división de Egipto. En su debut oficial, con 74 años, marcó de penalti. Guinness lo reconoció "
                "como el futbolista profesional más mayor del mundo (74 años y 125 días), por delante del portero "
                "israelí Isaak Hayik. Locuras del fútbol #49.\n"
                "Y comenta: sales en la grada del Estadio Santiago.\n"
                "#shorts #futbol #record #guinness #curiosidadesfutbol",
    tags=["Ezzeldin Bahader", "futbolista más viejo", "74 años", "récord Guinness fútbol", "abuelo futbolista",
          "fútbol Egipto", "Locuras del fútbol", "curiosidades fútbol", "shorts fútbol"],
    pinned="¿Hasta qué edad jugarías tú? Esta noche, episodio 4 del estadio: ¡ya tiene camiseta! Comenta y sales en "
           "la grada",
    related="Mi estadio ya tiene nombre (71/100)",
    made_for_kids=False,
)

facts = [
    ("Ezzeldin Bahader (Egipto, n. 3-11-1945) fichó por el 6th of October Club (tercera división egipcia) y en su "
     "debut oficial, el 9-3-2020 contra Genius, marcó de penalti con 74 años",
     "ESPN ('Oldest footballer in the world scores goal in debut match'); FIFA Inside ('How the world's oldest "
     "footballer realised a dream'); Goal (vía buscador, 30/12)",
     "verificado"),
    ("Guinness World Records lo reconoce como el futbolista profesional en activo más mayor (74 años y 125 días), "
     "por delante del portero israelí Isaak Hayik (73)",
     "Guinness WR 370408 ('Oldest football (soccer) player (male)'); The National; The New Arab (vía buscador, 30/12)",
     "verificado"),
]
