"""DATO #44 — GTA 6 contra los 230 millones de GTA 5 (cifra OFICIAL de Take-Two + franquicia que conoce todo el mundo).

Hecho: Take-Two (dueña de Rockstar) dice que GTA V lleva más de 230 millones de unidades vendidas desde 2013
(Strauss Zelnick en los resultados de mayo/agosto de 2026; Take-Two redondea de 5 en 5 millones).
Prensa seria (consultado 28/12/2026 por resúmenes de búsqueda; pcgamer.com no accesible desde el entorno):
  - PC Gamer, "Grand Theft Auto 5 averages more copies sold per year than most megahits ... a total of 230 million
    since 2013".
  - Push Square (05/2026), "Only GTA 6 Stands a Chance of Outdoing GTA 5's Unbelievable 230 Million Units Sold".
  - También: PSU ("GTA V sales top 230 million copies"), Destructoid, GameDev.net.
Cuentas nuestras: 230 / 49,4 millones de habitantes de España (INE) = 4,7 copias por persona -> "casi cinco";
230 / 32,5 = 7,1 -> "siete veces". Los 32,5 millones vendidos antes de salir son de Take-Two (ya en 0040, aquí solo
como comparación).
Fuera de la voz: el puesto en el ranking histórico (2.º o 3.º según cuenten Tetris: no cuadra); 470 millones de la
saga ("nearly" / "over" según el medio).

Ganchos (CRECIMIENTO.md §1, §11 y §13):
  1. "Ge te a seis contra los doscientos treinta millones de Ge te a cinco."   <- ELEGIDO (cifra + duelo; título en voz)
  2. "Ge te a cinco vendió casi cinco copias por cada español."                (cifra, pero no nombra GTA 6 al inicio)
  3. "¿Podrá Ge te a seis con el récord de su hermano mayor?"                  (pregunta sin cifra en pantalla)
Bucle: la última frase acaba en "porque..." y vuelve al gancho; la escena final es la imagen del gancho.
Cierre: barra de El Garaje de Leonida SUBS/50 (código de 0041-ochenta-horas).

Arte propio: cajas de juego genéricas con un "5" y un "6" (sin logotipos ni portadas reales), monedero de récord,
personas genéricas.
"""
import math
from art import person, bg_neon_city
from core import ease, wt

TAG = "DATO #44"
SUBS, GOAL = 32, 50

LINES = [
    # Fonética: "Ge te a seis" = GTA 6; "Rocstar". Cifras en letra para el TTS.
    "Ge te a seis contra los doscientos treinta millones de Ge te a cinco.",
    "Son las copias que lleva Ge te a cinco desde dos mil trece, según Take-Two, la dueña de Rocstar.",
    "Es como si cada español tuviera casi cinco copias.",
    "Ge te a seis vendió treinta y dos millones y medio antes de salir: necesita siete veces más.",
    "¿Crees que lo batirá? Comenta y tu coche entra en el garaje, porque...",
]

PINK, CYAN, GOLD, LIME = "#ff4fd8", "#4df3ff", "#ffd60a", "#80ffdb"
FONT = 'font-family="DejaVu Sans" font-weight="bold"'
FAN = dict(skin="light", hair="curly", haircol="#5a3825", shirt="#ff4fd8", pants="#22223b")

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
    """Cierre del canal: barra de El Garaje de Leonida + '¡Comenta y tu coche entra en el garaje!'."""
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
            f'<text x="540" y="{y + 216}" {FONT} font-size="58" text-anchor="middle" fill="{GOLD}">ENTRA EN EL GARAJE!</text></g>')




def box(x, y, s, num, col):
    """Caja de juego genérica con un número grande (sin logotipo ni portada real)."""
    return (f'<g transform="translate({x},{y}) scale({s:.2f})">'
            f'<rect x="-70" y="-95" width="140" height="190" rx="10" fill="{col}" stroke="#111" stroke-width="6"/>'
            f'<rect x="-70" y="-95" width="140" height="34" rx="10" fill="#111"/>'
            f'<text y="60" {FONT} font-size="110" text-anchor="middle" fill="#fff" stroke="#111" stroke-width="4" '
            f'paint-order="stroke">{num}</text></g>')


def stack(x, ybase, n, num, col, s=0.7, t=0.0, wob=True):
    o = ""
    for i in range(n):
        dx = 6 * math.sin(i * 1.7 + (t * 3 if wob else 0))
        o += box(x + dx, ybase - i * 192 * s, s, num, col)
    return o


def duel(t, k5=1.0, k6=1.0):
    n5 = max(1, int(6 * k5))
    n6 = max(1, int(1 * k6))
    o = stack(300, 1760, n5, "5", "#2a9d8f", t=t)
    o += stack(800, 1760, n6, "6", PINK, t=t)
    o += (f'<text x="300" y="{1760 - n5 * 134 - 20:.0f}" {FONT} font-size="80" text-anchor="middle" fill="{GOLD}" '
          f'stroke="#111" stroke-width="5" paint-order="stroke">230 M</text>')
    o += (f'<text x="800" y="{1760 - n6 * 134 - 20:.0f}" {FONT} font-size="80" text-anchor="middle" fill="#fff" '
          f'stroke="#111" stroke-width="5" paint-order="stroke">¿?</text>')
    o += (f'<text x="540" y="1500" {FONT} font-size="110" text-anchor="middle" fill="#fff" stroke="#111" '
          f'stroke-width="6" paint-order="stroke">VS</text>')
    return o


def hook_image(t, a, talk=True):
    return duel(t)


def s0(t, a, W, D):  # gancho: "230 M" en grande + duelo de cajas desde el fotograma 0
    return hook_image(t, a)


def s1(t, a, W, D):  # desde 2013, según Take-Two
    o = ""
    years = list(range(2013, 2027))
    for i, yr in enumerate(years):
        ti = D * 0.05 + i * (D * 0.7 / len(years))
        if t >= ti:
            k = ease((t - ti) / 0.25)
            o += box(160 + (i % 5) * 190, 900 + (i // 5) * 260, 0.7 * k, "5", "#2a9d8f")
            o += (f'<text x="{160 + (i % 5) * 190}" y="{1010 + (i // 5) * 260}" {FONT} font-size="32" '
                  f'text-anchor="middle" fill="#fff" opacity="{k:.2f}">{yr}</text>')
    o += badge(540, 1780, ease((t - D * 0.6) / 0.35), "DATO DE TAKE-TWO", fill="#fff", fs=52, rot=-2)
    return o


def s2(t, a, W, D):  # casi cinco copias por cada español
    o = person(540, 1800, 0.6, face="shock", mouth=m(a), **FAN)
    for i in range(5):
        ti = D * (0.1 + 0.13 * i)
        k = ease((t - ti) / 0.3) if t >= ti else 0
        ang = -60 + i * 30
        x = 540 + 330 * math.sin(math.radians(ang))
        y = 1250 - 330 * math.cos(math.radians(ang)) + 200
        if i == 4:
            o += f'<g opacity="{0.55 * k:.2f}">' + box(x, y, 0.9 * k, "5", "#2a9d8f") + '</g>'
        else:
            o += box(x, y, 0.9 * k, "5", "#2a9d8f")
    o += badge(540, 840, ease(t / 0.35), "CASI 5 POR ESPAÑOL", fill=GOLD, fs=56, rot=2)
    return o


def s3(t, a, W, D):  # 32,5 M antes de salir: necesita x7
    tx = wa(W, ["siete"], D * 0.65)
    k = ease(t / 1.0)
    o = (f'<rect x="120" y="900" width="840" height="110" rx="55" fill="#0d0f16" stroke="#fff" stroke-width="8"/>'
         f'<rect x="130" y="910" width="{820 * k:.0f}" height="90" rx="45" fill="#2a9d8f"/>'
         f'<text x="540" y="980" {FONT} font-size="50" text-anchor="middle" fill="#fff" stroke="#111" stroke-width="3" '
         f'paint-order="stroke">GTA 5 · 230 M</text>'
         f'<rect x="120" y="1080" width="840" height="110" rx="55" fill="#0d0f16" stroke="#fff" stroke-width="8"/>'
         f'<rect x="130" y="1090" width="{820 * 32.5 / 230 * k:.0f}" height="90" rx="45" fill="{PINK}"/>'
         f'<text x="540" y="1160" {FONT} font-size="50" text-anchor="middle" fill="#fff" stroke="#111" stroke-width="3" '
         f'paint-order="stroke">GTA 6 · 32,5 M</text>')
    if t >= tx:
        q = ease((t - tx) / 0.3)
        o += (f'<g transform="translate(540,1420) scale({q:.2f}) rotate({4 * math.sin(t * 6):.1f})">'
              f'<circle r="150" fill="{GOLD}" stroke="#111" stroke-width="10"/>'
              f'<text y="50" {FONT} font-size="150" text-anchor="middle" fill="#111">x7</text></g>')
    o += person(880, 1860, 0.36, face="shock", mouth=m(a), **FAN)
    return o


def s4(t, a, W, D):  # pregunta + cierre del garaje; bucle: termina en la imagen del gancho
    tc = wa(W, ["Comenta", "comenta"], D * 0.3)
    o = hook_image(t, a, talk=True)
    if t < tc:
        o += badge(540, 1120, ease(t / 0.3), "¿LO BATIRÁ?", fill=GOLD, fs=64, rot=3 * math.sin(t * 2))
    elif t < D - 0.35:
        o += garage_bar(t, tc, y=1350)
    return o


SCENES = [
    dict(bg=bg_neon_city(44), fn=s0, big="230 M", h="GTA 6 contra GTA 5"),
    dict(bg='<rect width="1080" height="1920" fill="#14213d"/>', fn=s1, h="Copias de GTA 5", sub="desde 2013 · Take-Two"),
    dict(bg='<rect width="1080" height="1920" fill="#3a0ca3"/>', fn=s2, h="230 M / 49 M de españoles",
         sub="4,7 copias por persona"),
    dict(bg='<rect width="1080" height="1920" fill="#2d6a4f"/>', fn=s3, h="GTA 6 necesita x7", sub="antes de salir: 32,5 M"),
    dict(bg=bg_neon_city(44), fn=s4, big="230 M", h="GTA 6 contra GTA 5"),
]

META = dict(
    title="GTA 6 contra los 230 millones de GTA 5",
    thumb="#44 230 M",
    description="Take-Two, la dueña de Rockstar, dice que GTA 5 lleva más de 230 millones de copias vendidas desde "
                "2013: casi cinco por cada habitante de España. GTA 6 vendió 32,5 millones antes de salir, así que "
                "necesita unas siete veces más para batirlo. Lo recogen PC Gamer y Push Square. Arte propio, sin "
                "capturas ni logotipos.\n\n"
                "Y comenta: tu coche entra en El Garaje de Leonida, el garaje que construimos entre todos.\n"
                "#shorts #gta6 #gta5 #gtavi #ventas",
    tags=["GTA 6", "GTA VI", "GTA 5", "GTA 5 ventas", "230 millones", "GTA 6 ventas", "Take-Two", "Rockstar",
          "GTA 6 curiosidades", "El Garaje de Leonida"],
    made_for_kids=False,
    pinned="¿Lo batirá GTA 6? Di SÍ o NO y en cuántos años. Mañana, más. Comenta y tu coche aparca en el garaje",
    related="Truco #43: GTA 6: el coche más rápido es GRATIS (0043-coche-mas-rapido-gratis)",
)

facts = [
    ("GTA V lleva más de 230 millones de unidades vendidas desde 2013 (Take-Two, Strauss Zelnick, resultados 2026)",
     "PC Gamer ('grand-theft-auto-5-averages-more-copies-sold-per-year-than-most-megahits-manage-in-their-entire-"
     "lifetime-with-a-total-of-230-million-since-2013'); Push Square (2026/05, 'only-gta-6-stands-a-chance-of-outdoing-"
     "gta-5s-unbelievable-230-million-units-sold'); también PSU, Destructoid, GameDev.net",
     "consultado 2026-12-28 por resúmenes de búsqueda (pcgamer.com no accesible)"),
    ("GTA 6: 32,5 millones de unidades vendidas antes de salir (Take-Two, 20/11/2026)",
     "TweakTown (114806), GGRecon; ya verificado en 0040-record-de-ventas", "consultado 2026-12-28"),
    ("230 / 49,4 M habitantes de España = 4,7 ('casi cinco'); 230 / 32,5 = 7,1 ('siete veces')",
     "cálculo propio (población: INE, ~49,4 M en 2025-2026)", "2026-12-28"),
    ("NO usados: puesto en el ranking histórico (2.º o 3.º según Tetris); 470 M de la saga ('nearly'/'over')",
     "cifras que no cuadran entre medios", "descartado"),
]
