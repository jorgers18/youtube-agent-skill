"""LOCURAS DEL FÚTBOL #45 — Curazao: 156.000 habitantes y jugó el Mundial 2026.

Curazao (isla del Caribe, ~156.000 hab.) se clasificó el 18-11-2025 con un 0-0 en Kingston ante Jamaica, invicta en su
grupo: el país menos poblado de la historia en ir a un Mundial (récord anterior: Islandia, Rusia 2018, ~350.000).
En el Mundial 2026 (grupo E): 1-7 ante Alemania, 0-0 ante Ecuador (20-6-2026, primer punto de su historia; el portero
Eloy Room, figura) y 0-2 ante Costa de Marfil: eliminada.
Evitado en voz: nº exacto de paradas (15, según prensa), Advocaat (no estuvo en el banquillo en Kingston).

CRECIMIENTO.md §11 y §13 (selección pequeña + Mundial 2026): "156.000" enorme desde el fotograma 0, 5 frases,
~55 palabras, 18-22 s, primera frase = título en voz.
Ganchos (hookscore.py, calibrado en inglés: todo WEAK, se decide a mano):
  1. "Ciento cincuenta y seis mil habitantes... y jugaron el Mundial."  <- ELEGIDO: cifra en la 1.ª palabra; bucle "...porque eran solo..."
  2. "El país más pequeño de la historia jugó el Mundial."               (sin cifra)
  3. "¿Cabe un Mundial en una isla del Caribe?"                          (pregunta floja)
Título + portada (title.py): "156.000 habitantes... y jugaron el Mundial" (42 car.) + "EL PAÍS MÁS PEQUEÑO DEL MUNDIAL".
Cierre del canal (ESTADIO.md): barra 71/100 (próxima meta: porterías) con "¡Comenta y sales en la grada!".
"""
import math
from art import player, ball_svg, bg_stadium, bg_pitch, bg_scoreboard, bg_beach_sunset, confetti
from core import ease, wt

SUBS, GOAL = 71, 100  # suscriptores y siguiente meta (porterías y banquillos)
TAG = "LOCURAS DEL FÚTBOL #45"

LINES = [
    "Ciento cincuenta y seis mil habitantes... y jugaron el Mundial.",
    "Es Curazao, una isla del Caribe: el país más pequeño que se ha clasificado nunca, más pequeño que Islandia.",
    "Se clasificaron sin perder ni un partido, con un empate a cero en Jamaica.",
    "Y en el Mundial, su portero lo paró todo: empate contra Ecuador, su primer punto de la historia.",
    "¿Qué selección pequeña te sorprendió más? Comenta y sales en la grada... porque eran solo...",
]

FONT = 'font-family="DejaVu Sans" font-weight="bold" text-anchor="middle"'
# Camisetas genéricas sin escudos (azul con franja amarilla, colores de la bandera, sin símbolos).
CUR = dict(skin="dark", hair="buzz", haircol="#111111", shirt="#1d4ed8", shorts="#1d4ed8", num="10", numcol="#ffd60a")
GKC = dict(skin="dark", hair="short", haircol="#111111", shirt="#22c55e", shorts="#111111", num="1", numcol="#111111")
RIV = dict(skin="tan", hair="short", haircol="#2b1d14", shirt="#ffd60a", shorts="#1d4ed8", num="9", numcol="#1d4ed8")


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
HOOK_TXT = (f'<text x="540" y="560" {FONT} font-size="200" fill="#ffd60a" stroke="#111" stroke-width="16" '
            f'paint-order="stroke">156.000</text><text x="540" y="690" {FONT} font-size="96" fill="#ffffff" stroke="#111" '
            f'stroke-width="10" paint-order="stroke">HABITANTES</text>')
HOOK_BG = bg_stadium(night=True, seed=45) + HOOK_TXT


def island(x, y, s=1.0):
    """Isla genérica dibujada (forma alargada, sin mapa real)."""
    return (f'<g transform="translate({x},{y}) scale({s:.2f})"><path d="M-260 20 q60 -90 170 -70 q90 -60 170 -10 '
            f'q80 10 120 60 q-70 60 -200 40 q-120 40 -260 -20 Z" fill="#e9c46a" stroke="#8a5d30" stroke-width="8"/>'
            f'<path d="M-120 -20 q40 -40 90 -20 q60 -30 110 10 q-40 30 -110 20 q-50 20 -90 -10 Z" fill="#2a9d8f"/>'
            f'<line x1="150" y1="-10" x2="150" y2="-130" stroke="#6b4226" stroke-width="10"/>'
            f'<path d="M150 -130 q-60 -10 -90 30 M150 -130 q60 -10 90 30 M150 -130 q-30 -50 -80 -50 M150 -130 q30 -50 80 -50" '
            f'stroke="#2d6a4f" stroke-width="14" fill="none" stroke-linecap="round"/></g>')


def hook_image(t, a):
    o = player(540, 1690 + 4 * math.sin(t * 5), 0.42, face="joy", mouth=m(a), hands=((-170, -180), (170, -180)),
               pose="celebrate", **CUR)
    return o


def s0(t, a, W, D):  # gancho: "156.000 HABITANTES" desde el fotograma 0
    o = hook_image(t, a)
    tm = wa(W, ["mundial"], D * 0.7)
    if t >= tm:
        o += board(540, 900, "¡Y JUGARON EL MUNDIAL!", 0.3 + 0.5 * ease((t - tm) / 0.3), col="#3ddc97", w=1250, fs=90)
    return o


def s1(t, a, W, D):  # Curazao, isla del Caribe; más pequeño que Islandia
    o = board(540, 720, "CURAZAO", 0.85, col="#ffd60a", w=900, fs=130)
    o += island(540, 1010 + 6 * math.sin(t * 2), 1.3)
    ti = wa(W, ["islandia"], D * 0.75)
    if t >= ti:
        k = ease((t - ti) / 0.5)
        y0 = 1240
        o += (f'<g opacity="{k:.2f}"><text x="300" y="{y0}" {FONT} font-size="44" fill="#ffffff" stroke="#111" '
              f'stroke-width="6" paint-order="stroke">ISLANDIA 2018</text>'
              f'<rect x="120" y="{y0 + 20}" width="360" height="60" rx="12" fill="#e63946"/>'
              f'<text x="300" y="{y0 + 64}" {FONT} font-size="40" fill="#fff">~350.000</text>'
              f'<text x="780" y="{y0}" {FONT} font-size="44" fill="#ffffff" stroke="#111" stroke-width="6" '
              f'paint-order="stroke">CURAZAO 2026</text>'
              f'<rect x="600" y="{y0 + 20}" width="{360 * 156 / 350 * k:.0f}" height="60" rx="12" fill="#ffd60a"/>'
              f'<text x="780" y="{y0 + 64}" {FONT} font-size="40" fill="#111">156.000</text></g>')
    o += player(860, 1720, 0.3, face="smile", mouth=m(a), flip=True, **CUR)
    return o


def s2(t, a, W, D):  # invictos; 0-0 en Jamaica
    o = board(540, 720, "INVICTOS", 0.85, col="#3ddc97", w=900, fs=130)
    tj = wa(W, ["jamaica", "empate"], D * 0.6)
    if t >= tj:
        o += board(540, 960, "JAMAICA 0-0 CURAZAO", 0.3 + 0.45 * ease((t - tj) / 0.3), col="#ffffff", w=1300, fs=96)
        o += confetti(seed=45)
    o += player(320, 1700, 0.38, face="joy", mouth=m(a), pose="celebrate", **CUR)
    o += player(760, 1700, 0.38, face="joy", flip=True, hands=((-170, -200), (170, -200)), **GKC)
    return o


def s3(t, a, W, D):  # Mundial: el portero lo para todo, 0-0 con Ecuador, primer punto
    phase = (t * 1.3) % 1.0
    bx = 950 - 520 * phase
    by = 1250 + 260 * math.sin(phase * math.pi)
    o = ball_svg(bx, by, 32, rot=t * 500)
    dive = 1 if phase > 0.7 else 0
    o += player(400, 1560, 0.42, face="shock" if dive else "smile", mouth=m(a), tilt=-25 * dive,
                hands=((-180, -120), (180, -260)) if dive else ((-160, -60), (160, -60)), **GKC)
    te = wa(W, ["ecuador", "empate"], D * 0.45)
    if t >= te:
        o += board(540, 700, "ECUADOR 0-0 CURAZAO", 0.3 + 0.45 * ease((t - te) / 0.3), col="#ffffff", w=1300, fs=96)
    tp = wa(W, ["punto", "primer"], D * 0.75)
    if t >= tp:
        o += board(540, 940, "¡1.er PUNTO DE SU HISTORIA!", 0.3 + 0.45 * ease((t - tp) / 0.3), col="#ffd60a",
                   w=1400, fs=80)
    return o


def s4(t, a, W, D):  # pregunta + "comenta" -> barra del estadio; bucle: imagen del gancho
    tc = wa(W, ["comenta"], D * 0.45)
    if t < tc:
        o = player(540, 1700, 0.4, face="smile", mouth=m(a), hands=((-150, 240), (170, -200)), **CUR)
        o += (f'<text x="540" y="430" {FONT} font-size="80" fill="#ffffff" stroke="#111" stroke-width="10" '
              f'paint-order="stroke">¿QUÉ SELECCIÓN</text><text x="540" y="530" {FONT} font-size="80" fill="#ffffff" '
              f'stroke="#111" stroke-width="10" paint-order="stroke">PEQUEÑA TE SORPRENDIÓ?</text>')
        return o
    o = HOOK_BG + hook_image(t, a)  # el último fotograma es el del gancho
    if t < D - 0.35:
        o += stadium_bar(t, tc, y=1000)
    return o


SCENES = [
    dict(bg=HOOK_BG, fn=s0),
    dict(bg=bg_beach_sunset(), fn=s1, h="Una isla del Caribe", sub="el país más pequeño en un Mundial"),
    dict(bg=bg_stadium(night=False, seed=2025), fn=s2, h="Clasificación", sub="Kingston, noviembre de 2025"),
    dict(bg=bg_pitch(), fn=s3, h="Mundial 2026"),
    dict(bg=bg_scoreboard("CURAZAO", "ISLANDIA", "156", "350", "#1d4ed8", "#e63946", "HABITANTES (MILES)"), fn=s4),
]

META = dict(
    title="156.000 habitantes... y jugaron el Mundial",
    thumb="EL PAÍS MÁS PEQUEÑO DEL MUNDIAL",
    description="Curazao, una isla del Caribe de unos 156.000 habitantes, se clasificó para el Mundial 2026 sin perder "
                "un partido (0-0 en Jamaica, 18 de noviembre de 2025): el país menos poblado de la historia en jugar un "
                "Mundial, por delante de Islandia (Rusia 2018). Ya en el Mundial, su portero Eloy Room lo paró todo en el "
                "0-0 contra Ecuador: el primer punto de su historia. Locuras del fútbol #45.\n"
                "Y comenta: sales en la grada de El Estadio de la Afición.\n"
                "#shorts #futbol #mundial2026 #curazao #curiosidadesfutbol",
    tags=["Curazao", "Curazao Mundial 2026", "país más pequeño Mundial", "selección más pequeña", "Islandia 2018",
          "Eloy Room", "Mundial 2026", "Locuras del fútbol", "curiosidades fútbol", "shorts fútbol"],
    pinned="¿Qué selección pequeña te sorprendió más? Esta noche, episodio 3 del estadio: ¡ya tiene nombre! "
           "Comenta y sales en la grada",
    related="Mi estadio ya tiene césped (55/100)",
    made_for_kids=False,
)

facts = [
    ("Curazao (~156.000 habitantes) se clasificó para el Mundial 2026 con un 0-0 en Kingston ante Jamaica "
     "(18-11-2025), invicta en su grupo; es el país menos poblado en clasificarse, superando a Islandia (2018, ~350.000)",
     "ESPN ('Curacao become smallest ever nation to qualify for World Cup'); RTÉ; Fox Sports; Africanews (vía buscador, 28/12)",
     "verificado"),
    ("En el Mundial 2026 (grupo E) Curazao empató 0-0 con Ecuador (20-6-2026), su primer punto en un Mundial; el "
     "portero Eloy Room fue la figura",
     "Fox Sports México ('Curazao resiste, hace historia y suma su primer punto'); El Heraldo; NTN24; Flashscore "
     "(vía buscador, 28/12)",
     "verificado"),
]
