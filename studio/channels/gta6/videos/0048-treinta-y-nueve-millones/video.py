"""DATO #48 — GTA 6: 39 millones de jugadores en 4 días (cifra OFICIAL + marca que conoce todo el mundo, §13).

Hecho OFICIAL (Sony Interactive Entertainment, PlayStation Blog, 23/11/2026; datos internos de SIE del 19 al 22 de
noviembre de 2026). Consultado 30/12/2026 por resúmenes de búsqueda:
  - GTA 6 es "el mayor lanzamiento de la historia de PlayStation": más de 39 millones de jugadores únicos en PS5.
  - 683 millones de horas jugadas en PS5 (17,4 horas de media por jugador) y récord de jugadores simultáneos de
    cualquier juego en PlayStation (cifra no publicada). Fue el primer juego en el 70 % de las PS5 nuevas.
  - VGC, "GTA 6 was the 'biggest launch in PlayStation history' with over 39 million players".
  - Kotaku, "GTA 6 Is PlayStation's Biggest Launch Of All Time, With Over 39 Million Players" (2001000009).
  - Game Informer (24/11/2026, 683 millones de horas y récord de simultáneos); GameSpot (17+ horas de media);
    PC Gamer (récord de simultáneos); GamesRadar (39 millones). También Gematsu, Shacknews, Thurrott.
OJO: son JUGADORES en PS5, no copias vendidas (la voz dice "jugadores" y "solo en PS5"). No mezclar con los 32,5 M de
preventa (ya #40/#44) ni con estimaciones de analistas (Alinea, GameDiscoverCo: 45-58,5 M; no oficiales).

Ganchos (CRECIMIENTO.md §1, §11 y §13):
  1. "Ge te a seis: treinta y nueve millones de jugadores en cuatro días."  <- ELEGIDO (cifra grande + tiempo corto)
  2. "Ge te a seis es el mayor lanzamiento de la historia de Pléisteishon."  (marca, pero sin cifra en el gancho)
  3. "Seiscientos ochenta y tres millones de horas jugando a Ge te a seis." (cifra enorme, pero menos clara)
Bucle: la última frase acaba en "porque..." y vuelve al gancho; la escena final es la imagen del gancho.
Cierre: barra de El Garaje de Leonida SUBS/50 (código de 0045-moto-mas-rapida).

Arte propio: estadio de mandos genérico, consola y mandos de dibujos SIN la forma ni los símbolos de PlayStation,
contador y reloj; jugadores genéricos; nada de logotipos (ni de Sony, ni de PlayStation, ni de Rockstar) ni capturas.
"""
import math
from art import person, bg_neon_city
from core import ease, wt

TAG = "DATO #48"
SUBS, GOAL = 33, 50

LINES = [
    # Fonética: "Ge te a seis" = GTA 6; "Rocstar"; "Pléisteishon" = PlayStation. Cifras en letra para el TTS.
    "Ge te a seis: treinta y nueve millones de jugadores en cuatro días.",
    "Lo anunció Sony: es el mayor lanzamiento de la historia de Pléisteishon, y solo en Pléisteishon cinco.",
    "Entre todos jugaron seiscientos ochenta y tres millones de horas en ese fin de semana.",
    "Más de diecisiete horas por jugador, y récord de gente jugando a la vez.",
    "¿Cuántas horas llevas tú? Comenta y tu coche aparca en el garaje, porque...",
]

PINK, CYAN, GOLD, LIME = "#ff4fd8", "#4df3ff", "#ffd60a", "#80ffdb"
FONT = 'font-family="DejaVu Sans" font-weight="bold"'
FAN = dict(skin="light", hair="curly", haircol="#5a3825", shirt="#ff4fd8", pants="#22223b")
FAN2 = dict(skin="dark", hair="buzz", haircol="#111", shirt="#4df3ff", pants="#22223b")


def wa(W, keys, default):
    for k in keys:
        s = wt(W, k, None)
        if s is not None:
            return s
    return default


def m(a):
    return a if a > 0.05 else None


def badge(x, y, s, txt, fill=GOLD, ink="#111", rot=0.0, fs=60):
    if s <= 0:
        return ""
    w = max(380, fs * 0.72 * len(txt) + 90)
    return (f'<g transform="translate({x},{y}) rotate({rot:.1f}) scale({s:.2f})">'
            f'<rect x="{-w / 2}" y="-64" width="{w}" height="128" rx="64" fill="{fill}" stroke="#111" stroke-width="8"/>'
            f'<text y="{fs // 3}" {FONT} font-size="{fs}" text-anchor="middle" fill="{ink}">{txt}</text></g>')


def garage_bar(t, t0, y=1350):
    """Cierre del canal: barra de El Garaje de Leonida + '¡Comenta y tu coche aparca en el garaje!'."""
    k = ease((t - t0) / 0.35)
    fw = 884 * (SUBS / GOAL) * ease((t - t0) / 0.8)
    return (f'<g transform="translate(540,{y}) scale({0.4 + 0.6 * k:.2f}) translate(-540,{-y})">'
            f'<rect x="60" y="{y - 150}" width="960" height="410" rx="34" fill="#0d0f16" stroke="{PINK}" stroke-width="10"/>'
            f'<text x="540" y="{y - 80}" {FONT} font-size="44" text-anchor="middle" fill="#ffffff">EL GARAJE DE LEONIDA</text>'
            f'<rect x="90" y="{y - 40}" width="900" height="90" rx="45" fill="#1a1d2b" stroke="#ffffff" stroke-width="6"/>'
            f'<rect x="98" y="{y - 32}" width="{fw:.0f}" height="74" rx="37" fill="{PINK}"/>'
            f'<text x="540" y="{y + 24}" {FONT} font-size="50" text-anchor="middle" fill="#ffffff" stroke="#111" '
            f'stroke-width="3" paint-order="stroke">{SUBS} / {GOAL} · PORTÓN</text>'
            f'<text x="540" y="{y + 140}" {FONT} font-size="58" text-anchor="middle" fill="{GOLD}">¡COMENTA Y TU COCHE</text>'
            f'<text x="540" y="{y + 216}" {FONT} font-size="58" text-anchor="middle" fill="{GOLD}">APARCA EN EL GARAJE!</text></g>')


def pad(x, y, s, color="#2b2d42", rot=0.0):
    """Mando genérico (sin símbolos de ninguna marca)."""
    return (f'<g transform="translate({x},{y}) rotate({rot:.1f}) scale({s:.2f})">'
            f'<path d="M-150 -50 Q-150 -90 -100 -90 L100 -90 Q150 -90 150 -50 L180 60 Q190 110 140 110 Q110 110 90 60 '
            f'L-90 60 Q-110 110 -140 110 Q-190 110 -180 60 Z" fill="{color}" stroke="#111" stroke-width="8"/>'
            f'<path d="M-105 -30 h20 v-20 h20 v20 h20 v20 h-20 v20 h-20 v-20 h-20 Z" fill="#adb5bd"/>'
            f'<circle cx="80" cy="-40" r="14" fill="{PINK}"/><circle cx="110" cy="-10" r="14" fill="{CYAN}"/>'
            f'<circle cx="50" cy="-10" r="14" fill="{GOLD}"/><circle cx="80" cy="20" r="14" fill="{LIME}"/></g>')


def crowd(t, y0=1250, rows=4):
    """Mar de mandos levantados: la multitud de jugadores."""
    o = ""
    cols = ["#2b2d42", "#3a0ca3", "#14213d", "#5a189a"]
    for r in range(rows):
        for i in range(7):
            x = 80 + i * 155 + (70 if r % 2 else 0)
            y = y0 + r * 150 + 14 * math.sin(t * 6 + i + r)
            o += pad(x, y, 0.45, color=cols[(i + r) % 4], rot=8 * math.sin(t * 4 + i))
    return o


def counter(x, y, s, val, unit="MILLONES", col=GOLD):
    if s <= 0:
        return ""
    return (f'<g transform="translate({x},{y}) scale({s:.2f})">'
            f'<text y="0" {FONT} font-size="300" text-anchor="middle" fill="{col}" stroke="#111" stroke-width="10" '
            f'paint-order="stroke">{val}</text>'
            f'<text y="110" {FONT} font-size="84" text-anchor="middle" fill="#fff" stroke="#111" stroke-width="6" '
            f'paint-order="stroke">{unit}</text></g>')


def calendar(x, y, s, t):
    """4 días: 19, 20, 21, 22 de noviembre que se van tachando."""
    if s <= 0:
        return ""
    o = f'<g transform="translate({x},{y}) scale({s:.2f})">'
    for i, d in enumerate([19, 20, 21, 22]):
        cx = -330 + i * 220
        k = ease((t - 0.3 * i) / 0.25)
        o += (f'<rect x="{cx - 95}" y="-110" width="190" height="220" rx="20" fill="#fff" stroke="#111" stroke-width="8"/>'
              f'<rect x="{cx - 95}" y="-110" width="190" height="60" rx="20" fill="#d00000"/>'
              f'<text x="{cx}" y="-62" {FONT} font-size="36" text-anchor="middle" fill="#fff">NOV</text>'
              f'<text x="{cx}" y="70" {FONT} font-size="100" text-anchor="middle" fill="#111">{d}</text>')
        if k > 0:
            o += (f'<path d="M{cx - 70} -30 L{cx + 70} 90 M{cx + 70} -30 L{cx - 70} 90" stroke="{PINK}" '
                  f'stroke-width="16" stroke-linecap="round" opacity="{k:.2f}"/>')
    return o + '</g>'


def console(x, y, s, glow=0.5):
    """Consola genérica de sobremesa (caja con luz), sin la forma de ninguna real."""
    return (f'<g transform="translate({x},{y}) scale({s:.2f})">'
            f'<rect x="-260" y="-90" width="520" height="180" rx="30" fill="#f8f9fa" stroke="#111" stroke-width="8"/>'
            f'<rect x="-230" y="-10" width="460" height="16" rx="8" fill="{CYAN}" opacity="{0.4 + 0.6 * glow:.2f}"/>'
            f'<text y="70" {FONT} font-size="44" text-anchor="middle" fill="#111">CONSOLA 5</text></g>')


def clock(x, y, s, t):
    ang = (t * 720) % 360
    return (f'<g transform="translate({x},{y}) scale({s:.2f})">'
            f'<circle r="150" fill="#fff" stroke="#111" stroke-width="12"/>'
            + ''.join(f'<rect x="-6" y="-140" width="12" height="28" fill="#111" transform="rotate({i * 30})"/>' for i in range(12))
            + f'<rect x="-8" y="-110" width="16" height="110" rx="8" fill="{PINK}" transform="rotate({ang:.0f})"/>'
            f'<rect x="-8" y="-75" width="16" height="75" rx="8" fill="#111" transform="rotate({ang / 12:.0f})"/>'
            f'<circle r="16" fill="#111"/></g>')


def hook_image(t, a, talk=True):
    o = crowd(t, 1260)
    k = min(1.0, t / 1.2)
    o += counter(540, 930, 1.0 + 0.03 * math.sin(t * 5), f"{int(39 * ease(k))}")
    o += person(180, 1860, 0.34, face="shock", mouth=m(a) if talk else None, **FAN)
    return o


def s0(t, a, W, D):  # gancho: contador 39 millones desde el fotograma 0 + 4 días
    o = hook_image(t, a)
    o += badge(540, 1175, ease(t / 0.3), "EN 4 DÍAS", fill=PINK, ink="#fff", fs=72, rot=-3)
    return o


def s1(t, a, W, D):  # Sony: mayor lanzamiento de la historia de PlayStation; solo PS5
    ts = wa(W, ["solo"], D * 0.65)
    o = console(540, 1000, 1.2, glow=0.5 + 0.5 * math.sin(t * 6))
    o += badge(540, 700, ease(t / 0.35), "OFICIAL · SONY", fill=LIME, fs=60, rot=-2)
    o += badge(540, 1300, ease((t - 0.4) / 0.35), "¡RÉCORD HISTÓRICO!", fill=GOLD, fs=60, rot=2 * math.sin(t * 4))
    if t >= ts:
        o += badge(540, 1520, ease((t - ts) / 0.3), "SOLO EN PS5", fill="#ffffff", ink="#d00000", fs=64, rot=-3)
    o += person(880, 1860, 0.33, face="smile", mouth=m(a), **FAN2)
    return o


def s2(t, a, W, D):  # 683 millones de horas en el fin de semana
    o = clock(540, 1130, 1.0, t)
    o += counter(540, 1600, 0.6, f"{int(683 * ease(t / 1.2))}", unit="MILLONES DE HORAS", col=CYAN)
    o += calendar(540, 760, 0.75, t)
    return o


def s3(t, a, W, D):  # 17,4 horas de media; récord de jugadores a la vez
    tr = wa(W, ["récord"], D * 0.5)
    if t < tr:
        o = counter(540, 1000, ease(t / 0.4), "17,4", unit="HORAS POR JUGADOR", col=GOLD)
        o += person(540, 1800, 0.5, face="smile", mouth=m(a), **FAN)
    else:
        o = crowd(t, 1150, rows=5)
        o += badge(540, 800, ease((t - tr) / 0.3), "RÉCORD A LA VEZ", fill=PINK, ink="#fff", fs=64, rot=-3)
    return o


def s4(t, a, W, D):  # pregunta + cierre del garaje; bucle: termina en la imagen del gancho
    tc = wa(W, ["Comenta", "comenta"], D * 0.35)
    o = crowd(t, 1260)
    o += counter(540, 930, 1.0 + 0.03 * math.sin(t * 5), "39")
    o += person(180, 1860, 0.34, face="shock", mouth=m(a), **FAN)
    if t < tc:
        o += badge(540, 1175, ease(t / 0.3), "¿CUÁNTAS HORAS LLEVAS?", fill=GOLD, fs=54, rot=3 * math.sin(t * 2))
    elif t < D - 0.35:
        o += garage_bar(t, tc, y=1350)
    return o


DARK = '<rect width="1080" height="1920" fill="#14213d"/>'
SCENES = [
    dict(bg=bg_neon_city(48), fn=s0, big="39 M", h="Jugadores de GTA 6"),
    dict(bg=DARK, fn=s1, h="El mayor lanzamiento", sub="de la historia de PlayStation"),
    dict(bg='<rect width="1080" height="1920" fill="#3a0ca3"/>', fn=s2, h="683 millones de horas", sub="19-22 de noviembre"),
    dict(bg=DARK, fn=s3, h="17,4 horas de media", sub="récord de jugadores a la vez"),
    dict(bg=bg_neon_city(48), fn=s4, big="39 M", h="Jugadores de GTA 6"),
]

META = dict(
    title="GTA 6: 39 millones de jugadores en 4 días",
    thumb="#48 39 MILLONES",
    description="Dato OFICIAL: según Sony, GTA 6 es el mayor lanzamiento de la historia de PlayStation, con más de 39 "
                "millones de jugadores únicos en PS5 del 19 al 22 de noviembre de 2026. Entre todos jugaron 683 "
                "millones de horas (17,4 horas de media) y batió el récord de jugadores a la vez de cualquier juego en "
                "PlayStation. Ojo: son jugadores en PS5, no copias vendidas, y no cuenta Xbox. Lo recogen VGC, Kotaku, "
                "Game Informer y GameSpot. Arte propio, sin capturas ni logotipos.\n\n"
                "Y comenta: tu coche aparca en El Garaje de Leonida, el garaje que construimos entre todos.\n"
                "#shorts #gta6 #gtavi #ps5 #record",
    tags=["GTA 6", "GTA VI", "GTA 6 récord", "GTA 6 jugadores", "GTA 6 PS5", "39 millones GTA 6",
          "mayor lanzamiento PlayStation", "GTA 6 noticias", "El Garaje de Leonida"],
    made_for_kids=False,
    pinned="¿Cuántas horas llevas tú? Pon tu cifra aquí abajo. Mañana, más. Comenta y tu coche aparca en el garaje",
    related="Dato #44: GTA 6 contra los 230 millones de GTA 5 (0044-doscientos-treinta-millones)",
)

facts = [
    ("OFICIAL (Sony, PlayStation Blog, 23-11-2026): GTA 6 es el mayor lanzamiento de la historia de PlayStation, con "
     "más de 39 millones de jugadores únicos en PS5 (datos de SIE del 19 al 22-11-2026)",
     "VGC ('GTA 6 was the biggest launch in PlayStation history with over 39 million players'); Kotaku (2001000009); "
     "GamesRadar; también Gematsu, Shacknews, Thurrott",
     "consultado 2026-12-30 por resúmenes de búsqueda"),
    ("683 millones de horas jugadas en PS5, 17,4 h de media por jugador, y récord de jugadores simultáneos de cualquier "
     "juego en PlayStation (cifra no publicada)",
     "Game Informer (24-11-2026); GameSpot ('GTA 6 Players On PS5 Averaged 17+ Hours'); PC Gamer (récord de simultáneos)",
     "consultado 2026-12-30"),
    ("Fuera de la voz: primer juego en el 70 % de las PS5 nuevas; estimaciones no oficiales de Alinea/GameDiscoverCo "
     "(45-58,5 M copias)", "resúmenes de búsqueda (Gematsu, Kotaku)", "no usado"),
]
