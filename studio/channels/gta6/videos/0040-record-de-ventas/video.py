"""#40 (curiosidad OFICIAL) — GTA 6 ganó 3.790 millones de dólares en un solo día.

No había un segundo easter egg nuevo con dos medios serios (ver ideas.md), así que el #40 es una curiosidad del juego
bien cubierta por la prensa (permitido por el encargo del 26/12/2026).
Dato OFICIAL (Take-Two, nota de prensa tras el lanzamiento del 19-11-2026): 3.790 millones de dólares en ventas en todo
el mundo hasta el final del día de lanzamiento; "el mayor estreno de la historia del entretenimiento" en cualquier
medio; 32,5 millones de unidades vendidas antes del lanzamiento. Récord anterior citado por la prensa: GTA V, 800
millones de dólares el primer día (2013).
Prensa seria (por resúmenes de búsqueda):
  - Kotaku (kotaku.com/gta-6-sold-32-5-milion-copies-in-pre-lease-as-take-two-crowns-it-the-biggest-entertainment-
    launch-in-history-2000758965).
  - Game Developer (gamedeveloper.com/business/grand-theft-auto-vi-is-officially-the-biggest-video-game-launch-ever).
  - También: Dot Esports, TweakTown, The Next Web, Anadolu, KitGuru.
AVISO: son cifras de la propia Take-Two (estimación, sin desglose preventa/día 1). Sensor Tower dio menos (2.360
millones de dólares y 24,5 millones de copias digitales): por eso se dice "según Take-Two" en voz y en pantalla.
ideas.md #6 decía "no usar todavía" (30/11) por cifras que no coincidían; ahora hay cifra oficial.
Fuera de la voz: estimaciones de Alinea/Newzoo/Sensor Tower, ingresos netos, copias del fin de semana.

Ganchos (CRECIMIENTO.md §1 y §11):
  1. "Ge te a seis ganó 3.790 millones en un solo día."   <- ELEGIDO (cifra absurda, título en voz)
  2. "Ge te a seis vendió 32 millones antes de salir."       (buena, pasa a frase 3)
  3. "Ningún estreno de la historia ha ganado tanto como Ge te a seis."  (sin cifra)
Bucle: la última frase acaba en "porque..." y enlaza con "Ge te a seis ganó..."; la escena final es la imagen del
gancho (misma lluvia de billetes, mismo "3.790 M$"); la barra del garaje desaparece en los últimos 0,35 s.
Cierre: al decir "comenta", barra de El Garaje de Leonida SUBS/50 + "¡Comenta y tu coche entra en el garaje!".

Arte propio: billetes, cajas de juego genéricas y gente de dibujos; nada de portadas, logotipos ni capturas.
"""
import math
from art import person, car, bg_neon_city, bg_beach_sunset
from core import ease, wt

TAG = "OFICIAL · #40"
SUBS, GOAL = 31, 50

LINES = [
    # Fonética: "Ge te a seis" = GTA 6; "Rocstar". Cifras escritas para que el TTS las lea bien.
    "Ge te a seis ganó tres mil setecientos noventa millones de dólares en un solo día.",
    "Lo dice Take-Two, la dueña de Rocstar: el mayor estreno de la historia del entretenimiento.",
    "Y antes de salir ya había vendido treinta y dos millones y medio de copias.",
    "El récord anterior era de Ge te a cinco: ochocientos millones el primer día.",
    "¿Tú lo compraste el primer día? Comenta y tu coche entra en el garaje, porque...",
]

PINK, CYAN, GOLD, LIME = "#ff4fd8", "#4df3ff", "#ffd60a", "#80ffdb"
GREEN = "#2a9d8f"
FONT = 'font-family="DejaVu Sans" font-weight="bold"'
FAN = dict(skin="tan", hair="curly", haircol="#111", shirt="#4df3ff", pants="#3d405b")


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


def bill(x, y, s=1.0, rot=0.0):
    """Billete inventado (dibujo propio, sin parecido con moneda real)."""
    return (f'<g transform="translate({x:.0f},{y:.0f}) rotate({rot:.1f}) scale({s:.2f})">'
            f'<rect x="-90" y="-45" width="180" height="90" rx="10" fill="#95d5b2" stroke="#111" stroke-width="5"/>'
            f'<circle r="26" fill="#d8f3dc" stroke="#1b4332" stroke-width="4"/>'
            f'<text y="12" {FONT} font-size="34" text-anchor="middle" fill="#1b4332">$</text></g>')


def money_rain(t, n=14, seed=1):
    o = ""
    for i in range(n):
        x = (i * 173 + seed * 61) % 1080
        y = 760 + ((t * (220 + 30 * (i % 4)) + i * 260) % 1300)
        o += bill(x, y, 0.8, rot=30 * math.sin(t * 2 + i))
    return o


def stack(x, y, h, s=1.0):
    o = f'<g transform="translate({x},{y}) scale({s:.2f})">'
    for i in range(int(h)):
        o += (f'<rect x="-100" y="{-i * 26 - 26}" width="200" height="24" rx="4" fill="#95d5b2" stroke="#111" '
              f'stroke-width="4"/><rect x="-14" y="{-i * 26 - 26}" width="28" height="24" fill="{GOLD}"/>')
    return o + '</g>'


def game_box(x, y, s=1.0, rot=0.0, col=PINK):
    """Caja de juego genérica (sin portada real)."""
    return (f'<g transform="translate({x:.0f},{y:.0f}) rotate({rot:.1f}) scale({s:.2f})">'
            f'<rect x="-60" y="-80" width="120" height="160" rx="8" fill="{col}" stroke="#111" stroke-width="5"/>'
            f'<rect x="-60" y="-80" width="120" height="28" fill="#111"/>'
            f'<text y="25" {FONT} font-size="54" text-anchor="middle" fill="#fff">6</text></g>')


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


def hook_image(t, a, talk=True):
    o = money_rain(t)
    o += stack(540, 1560, 12 + 2 * math.sin(t * 3), 1.6)
    o += badge(540, 1660, 1.0, "EN 1 SOLO DÍA", fill=GOLD, fs=58, rot=-3 + 2 * math.sin(t * 2))
    o += person(170, 1800, 0.4, face="shock", hands=((-160, -80), (160, -80)), **FAN)
    o += person(910, 1800, 0.4, flip=True, face="joy", mouth=m(a) if talk else None,
                skin="brown", hair="buzz", haircol="#111", shirt=PINK, pants="#1d3557",
                hands=((-150, 240), (170 + 15 * math.sin(t * 10), -110)))
    return o


def s0(t, a, W, D):  # gancho: "3.790 M$" en grande desde el fotograma 0
    return hook_image(t, a)


def s1(t, a, W, D):  # Take-Two lo dice: mayor estreno de la historia del entretenimiento
    th = wa(W, ["historia"], D * 0.6)
    o = badge(540, 820, ease(t / 0.3), "SEGÚN TAKE-TWO", fill="#fff", fs=58, rot=-2)
    # podio: el juego por encima de "cine" y "música"
    o += ('<rect x="390" y="1250" width="300" height="400" fill="#ffd60a" stroke="#111" stroke-width="8"/>'
          '<rect x="90" y="1400" width="300" height="250" fill="#adb5bd" stroke="#111" stroke-width="8"/>'
          '<rect x="690" y="1460" width="300" height="190" fill="#e76f51" stroke="#111" stroke-width="8"/>'
          f'<text x="540" y="1380" {FONT} font-size="120" text-anchor="middle" fill="#111">1</text>'
          f'<text x="240" y="1520" {FONT} font-size="52" text-anchor="middle" fill="#111">CINE</text>'
          f'<text x="840" y="1580" {FONT} font-size="48" text-anchor="middle" fill="#111">MÚSICA</text>')
    o += game_box(540, 1150 + 10 * math.sin(t * 4), 1.1, rot=4 * math.sin(t * 2))
    if t >= th:
        o += badge(540, 1760, ease((t - th) / 0.35), "RÉCORD DE LA HISTORIA", fill=PINK, ink="#fff", fs=50, rot=3)
    return o


def s2(t, a, W, D):  # 32,5 millones de copias antes de salir
    tm = wa(W, ["treinta"], D * 0.45)
    o = ""
    n = int(min(24, max(0, (t - 0.2) * 22)))
    for i in range(n):
        o += game_box(140 + (i % 8) * 115, 1760 - (i // 8) * 150, 0.8, rot=6 * math.sin(i),
                      col=(PINK, CYAN, GOLD, LIME)[i % 4])
    o += badge(540, 760, ease((t - D * 0.05) / 0.3), "ANTES DE SALIR", fill="#fff", fs=56, rot=-2)
    if t >= tm:
        k = ease((t - tm) / 0.35)
        o += (f'<g transform="translate(540,1000) scale({k:.2f})">'
              f'<text {FONT} font-size="170" text-anchor="middle" fill="{GOLD}" stroke="#111" stroke-width="10" '
              f'paint-order="stroke">32,5 M</text>'
              f'<text y="90" {FONT} font-size="64" text-anchor="middle" fill="#fff" stroke="#111" stroke-width="6" '
              f'paint-order="stroke">DE COPIAS</text></g>')
    return o


def s3(t, a, W, D):  # GTA V: 800 millones
    to = wa(W, ["ochocientos"], D * 0.55)
    o = stack(300, 1600, 3, 1.3)
    o += stack(780, 1600, 14, 1.3)
    o += (f'<text x="300" y="1700" {FONT} font-size="60" text-anchor="middle" fill="#fff">GTA V · 2013</text>'
          f'<text x="780" y="1700" {FONT} font-size="60" text-anchor="middle" fill="{GOLD}">GTA 6</text>')
    if t >= to:
        o += badge(300, 1380, ease((t - to) / 0.3), "800 M$", fill="#fff", fs=64)
        o += badge(780, 1000, ease((t - to - 0.25) / 0.3), "3.790 M$", fill=GOLD, fs=64, rot=-3)
        o += badge(540, 820, ease((t - to - 0.5) / 0.3), "¡CASI 5 VECES MÁS!", fill=PINK, ink="#fff", fs=52, rot=2)
    o += car(880, 1820, 0.45, color=PINK, kind="sport", wheel_rot=t * 300)
    return o


def s4(t, a, W, D):  # pregunta + cierre del garaje; bucle: termina en la imagen del gancho
    tc = wa(W, ["Comenta", "comenta"], D * 0.35)
    o = hook_image(t, a, talk=True)
    if t < tc:
        o += badge(540, 1250, ease(t / 0.3), "¿LO COMPRASTE EL DÍA 1?", fill=CYAN, fs=50, rot=3 * math.sin(t * 2))
    elif t < D - 0.35:
        o += garage_bar(t, tc, y=1250)
    return o


SCENES = [
    dict(bg=bg_neon_city(40), fn=s0, big="3.790 M$", h="GTA 6 ganó 3.790 millones en un día"),
    dict(bg='<rect width="1080" height="1920" fill="#3a0ca3"/>', fn=s1, h="El mayor estreno", sub="dato oficial de Take-Two"),
    dict(bg=bg_beach_sunset(), fn=s2, h="32,5 millones de copias", sub="vendidas antes del lanzamiento"),
    dict(bg='<rect width="1080" height="1920" fill="#2d6a4f"/>', fn=s3, h="GTA V: 800 M$", sub="récord anterior (2013)"),
    dict(bg=bg_neon_city(40), fn=s4, big="3.790 M$", h="GTA 6 ganó 3.790 millones en un día"),
]

META = dict(
    title="GTA 6 ganó 3.790 millones en un solo día",
    thumb="#40 3.790 M$ EN 1 DÍA",
    description="GTA 6 ganó 3.790 millones de dólares en un solo día, según Take-Two, la dueña de Rockstar: el mayor "
                "estreno de la historia del entretenimiento. Antes de salir ya había vendido 32,5 millones de copias. "
                "El récord anterior era de GTA V (800 millones el primer día, 2013). Cifras oficiales de Take-Two "
                "recogidas por Kotaku y Game Developer. Sin spoilers. Arte propio, sin capturas.\n\n"
                "Y comenta: tu coche entra en El Garaje de Leonida, el garaje que construimos entre todos.\n"
                "#shorts #gta6 #gtavi #rockstar #récord",
    tags=["GTA 6", "GTA VI", "GTA 6 ventas", "GTA 6 récord", "GTA 6 3790 millones", "Take-Two", "GTA 6 lanzamiento",
          "GTA 6 copias vendidas", "GTA 5 récord", "El Garaje de Leonida"],
    made_for_kids=False,
    pinned="¿Lo compraste el primer día? Sí o no aquí abajo. Mañana, episodio 1 del Garaje: tu coche puede salir",
    related="Easter egg #39: GTA 6 esconde un robot mayordomo de 2006 (0039-robot-de-2006)",
)

facts = [
    ("GTA 6 salió el 19-11-2026 en PS5 y Xbox Series X|S",
     "ideas.md #2 (Take-Two, resultados 09-11-2026)", "consultado 2026-12-26"),
    ("Take-Two: 3.790 millones de dólares en ventas mundiales hasta el final del día de lanzamiento; el mayor estreno de "
     "la historia del entretenimiento en cualquier medio",
     "Take-Two (nota de prensa) vía Kotaku (2000758965), Game Developer (grand-theft-auto-vi-is-officially-the-biggest-"
     "video-game-launch-ever); también Dot Esports, TweakTown, The Next Web, Anadolu",
     "consultado 2026-12-26 por resúmenes de búsqueda"),
    ("Take-Two: 32,5 millones de unidades vendidas antes del lanzamiento",
     "Kotaku (2000758965, titular); TweakTown (114806); KitGuru; IBTimes AU", "consultado 2026-12-26"),
    ("Récord anterior: GTA V, 800 millones de dólares el primer día (2013, 11 millones de copias)",
     "Kotaku y otros resúmenes de la noticia (The Next Web, KitGuru)", "consultado 2026-12-26"),
    ("NO usados: Sensor Tower (2.360 M$, 24,5 M digitales), Alinea (10 M más el fin de semana), previsiones de Newzoo",
     "estimaciones de terceros que no coinciden con Take-Two", "descartado"),
]
