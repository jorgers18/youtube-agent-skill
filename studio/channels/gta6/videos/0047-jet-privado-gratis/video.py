"""TRUCO #47 — GTA 6: el jet privado es GRATIS (vídeo ÚTIL, CRECIMIENTO.md §13).

Hecho (guías de medios serios, consultado 30/12/2026 por resúmenes de búsqueda; gamespot.com no accesible desde el
entorno):
  - El jet privado Buckingham Cellerica Shamal se consigue gratis al completar toda la cadena de misiones de Cellerica
    de Andy, que juega Lucía en el capítulo 3 (empieza en Belville).
  - Está en una pista privada al norte de Belville (extremo norte de la pista, detrás de la mansión). Los guardias se
    ponen agresivos si entras, pero no llaman a la policía: cogerlo no da estrellas. Si lo estrellas, reaparece.
  - GamesRadar, "How to get a jet in GTA 6 easily..." y "GTA 6 Cellerica questline walkthrough".
  - GameSpot, "You Can Unlock A Private Jet In GTA 6 And The Cops Won't Even Mind" (+ "How To Get A Plane In GTA 6").
  - También: SVG, AlcastHQ, GTABase (ES), Playnews (FR), games.gg.
DUDOSO / fuera de la voz: la cuota de iniciación de 5.000 $ de la cadena (unas guías dicen que se recupera con la
primera misión: 10.000 $); responder a los mensajes de Andy para que aparezca; no se puede registrar (no es "tuyo"
del todo); nombre exacto de la mansión (Cecilia); lista de las 5 misiones.

Ganchos (CRECIMIENTO.md §1, §11 y §13):
  1. "Ge te a seis: el jet privado es GRATIS."                    <- ELEGIDO (útil + gratis; formato del #43, título en voz)
  2. "En Ge te a seis puedes robar un jet y la policía ni se entera." (suena a delito; peor para la portada)
  3. "El avión más caro de Ge te a seis no cuesta nada."          (no hay precio oficial del avión: no lo podemos decir)
Bucle: la última frase acaba en "porque..." y vuelve al gancho; la escena final es la imagen del gancho.
Cierre: barra de El Garaje de Leonida SUBS/50 (código de 0045-moto-mas-rapida).

Arte propio: jet genérico de dibujos (sin marca), pista y mansión inventadas, piloto genérico; nada de logotipos,
capturas ni parecido con Lucía, Jason o Andy.
"""
import math
from art import person, car, bg_neon_city, bg_beach_sunset
from core import ease, wt

TAG = "TRUCO #47"
SUBS, GOAL = 33, 50

LINES = [
    # Fonética: "Ge te a seis" = GTA 6; "Rocstar". Cifras en letra para el TTS.
    "Ge te a seis: el jet privado es GRATIS.",
    "Es un Cellerica Shamal, y no se compra: te lo ganas con las misiones de Andy.",
    "Juega con Lucía en el capítulo tres y termina toda la cadena de Cellerica, en Belville.",
    "Ve a la pista al norte de Belville: cero estrellas de policía, y si lo estrellas, vuelve a aparecer.",
    "¿Jet o coche más rápido? Comenta y tu coche entra en el garaje, porque...",
]

PINK, CYAN, GOLD, LIME = "#ff4fd8", "#4df3ff", "#ffd60a", "#80ffdb"
FONT = 'font-family="DejaVu Sans" font-weight="bold"'
PILOT = dict(skin="tan", hair="short", haircol="#3b2416", shirt="#4df3ff", pants="#22223b")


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


def clouds(t, y0=500):
    o = ""
    for i in range(5):
        x = 1200 - ((t * 500 + i * 330) % 1500)
        y = y0 + (i % 3) * 260
        o += (f'<g transform="translate({x:.0f},{y})" opacity=".8"><ellipse rx="130" ry="50" fill="#fff"/>'
              f'<ellipse cx="70" cy="-30" rx="80" ry="50" fill="#fff"/><ellipse cx="-60" cy="-20" rx="70" ry="40" fill="#fff"/></g>')
    return o


def jet(x, y, s, rot=0.0, color="#f8f9fa", stripe=PINK, trail=False):
    """Jet privado genérico de perfil, morro a la derecha (sin marca)."""
    o = f'<g transform="translate({x},{y}) rotate({rot:.1f}) scale({s:.2f})">'
    if trail:
        o += '<path d="M-430 -10 L-900 -40 L-900 20 Z" fill="#fff" opacity=".45"/>'
    o += (f'<path d="M-380 -20 Q-380 -70 -300 -70 L280 -70 Q400 -60 430 0 Q400 40 280 40 L-300 40 Q-380 40 -380 -20 Z" '
          f'fill="{color}" stroke="#111" stroke-width="8"/>'
          f'<path d="M-330 -60 L-420 -220 L-330 -220 L-230 -60 Z" fill="{color}" stroke="#111" stroke-width="8"/>'
          f'<path d="M-60 10 L-200 170 L-110 170 L80 10 Z" fill="#dee2e6" stroke="#111" stroke-width="8"/>'
          f'<rect x="-300" y="-10" width="620" height="16" fill="{stripe}"/>'
          + ''.join(f'<circle cx="{-200 + i * 80}" cy="-35" r="16" fill="{CYAN}" stroke="#111" stroke-width="4"/>' for i in range(6))
          + f'<path d="M320 -55 Q380 -45 405 -15 L330 -15 Z" fill="#14213d"/>'
          f'<rect x="-300" y="-110" width="120" height="50" rx="25" fill="#adb5bd" stroke="#111" stroke-width="6"/></g>')
    return o


def runway(y=1500):
    o = f'<rect x="0" y="{y}" width="1080" height="420" fill="#495057"/>'
    o += ''.join(f'<rect x="{40 + i * 220}" y="{y + 190}" width="130" height="24" fill="#fff"/>' for i in range(5))
    return o


def mansion(x, y, s):
    return (f'<g transform="translate({x},{y}) scale({s:.2f})">'
            f'<rect x="-300" y="-170" width="600" height="220" fill="#f8f9fa" stroke="#111" stroke-width="8"/>'
            f'<path d="M-340 -170 L0 -280 L340 -170 Z" fill="#e76f51" stroke="#111" stroke-width="8"/>'
            + ''.join(f'<rect x="{-260 + i * 110}" y="-130" width="70" height="70" fill="{CYAN}" stroke="#111" stroke-width="5"/>'
                      for i in range(5))
            + '<rect x="-50" y="-40" width="100" height="90" fill="#6d4c41" stroke="#111" stroke-width="6"/></g>')


def chapter_card(x, y, s, t):
    if s <= 0:
        return ""
    return (f'<g transform="translate({x},{y}) scale({s:.2f})">'
            f'<rect x="-300" y="-200" width="600" height="400" rx="40" fill="#0d0f16" stroke="{LIME}" stroke-width="10"/>'
            f'<text y="-90" {FONT} font-size="64" text-anchor="middle" fill="#fff">CAPÍTULO</text>'
            f'<text y="120" {FONT} font-size="220" text-anchor="middle" fill="{LIME}">3</text></g>')


def checklist(x, y, t, n=5):
    o = f'<g transform="translate({x},{y})">'
    for i in range(n):
        k = ease((t - 0.35 * i) / 0.25)
        o += (f'<rect x="-330" y="{i * 110}" width="660" height="90" rx="20" fill="#fff" stroke="#111" stroke-width="6"/>'
              f'<text x="-250" y="{i * 110 + 62}" {FONT} font-size="48" fill="#111">MISIÓN {i + 1}</text>')
        if k > 0:
            o += (f'<path d="M180 {i * 110 + 45} l35 30 l70 -60" fill="none" stroke="#2b9348" stroke-width="18" '
                  f'stroke-linecap="round" opacity="{k:.2f}"/>')
    return o + '</g>'


def no_stars(x, y, s):
    if s <= 0:
        return ""
    stars = ''.join(f'<path transform="translate({-200 + i * 100},0)" d="M0 -40 L12 -12 L42 -12 L18 6 L27 36 L0 18 '
                    f'L-27 36 L-18 6 L-42 -12 L-12 -12 Z" fill="none" stroke="#fff" stroke-width="6"/>' for i in range(5))
    return (f'<g transform="translate({x},{y}) scale({s:.2f})">'
            f'<rect x="-280" y="-80" width="560" height="160" rx="30" fill="#0d0f16" stroke="#fff" stroke-width="6"/>'
            + stars + f'<text y="160" {FONT} font-size="64" text-anchor="middle" fill="{LIME}" stroke="#111" '
            f'stroke-width="4" paint-order="stroke">0 ESTRELLAS</text></g>')


def hook_image(t, a, talk=True):
    o = clouds(t, 450)
    o += jet(540 + 12 * math.sin(t * 3), 1050 + 18 * math.sin(t * 4), 1.15, rot=-6, trail=True)
    o += badge(540, 1480, 0.95 + 0.04 * math.sin(t * 5), "GRATIS", fill=GOLD, fs=110, rot=-4)
    o += person(170, 1860, 0.34, face="shock", mouth=m(a) if talk else None, **PILOT)
    return o


def s0(t, a, W, D):  # gancho: jet en grande desde el fotograma 0
    return hook_image(t, a)


def s1(t, a, W, D):  # Cellerica Shamal; no se compra; misiones de Andy
    tm = wa(W, ["misiones", "Andy"], D * 0.6)
    o = clouds(t, 500)
    o += jet(540, 950, 0.95, rot=0)
    o += badge(540, 560, ease(t / 0.35), "CELLERICA SHAMAL", fill=GOLD, fs=56, rot=-2)
    if t < tm:
        o += badge(540, 1380, ease(t / 0.35), "NO SE COMPRA", fill="#ffffff", ink="#d00000", fs=64, rot=3)
    else:
        o += badge(540, 1380, ease((t - tm) / 0.3), "MISIONES DE ANDY", fill=LIME, fs=60, rot=3)
    o += person(860, 1860, 0.33, face="smile", mouth=m(a), **PILOT)
    return o


def s2(t, a, W, D):  # Lucía, capítulo 3, toda la cadena de Cellerica en Belville
    tc = wa(W, ["termina", "cadena"], D * 0.45)
    if t < tc:
        o = chapter_card(540, 900, ease(t / 0.4), t)
    else:
        o = badge(540, 520, ease((t - tc) / 0.3), "TODA LA CADENA", fill=GOLD, fs=60)
        o += checklist(540, 680, t - tc)
    o += badge(540, 1500, ease(t / 0.35), "BELVILLE", fill=PINK, ink="#fff", fs=64, rot=-3)
    o += person(170, 1860, 0.32, face="smile", mouth=m(a), skin="tan", hair="long", haircol="#2b1a10",
                shirt="#ffd60a", pants="#22223b")
    return o


def s3(t, a, W, D):  # pista al norte; 0 estrellas; si lo estrellas, reaparece
    ts = wa(W, ["estrellas,", "estrellas"], D * 0.35)
    tr = wa(W, ["aparecer", "vuelve"], D * 0.75)
    o = mansion(540, 700, 0.9)
    o += runway(1300)
    o += badge(540, 300, ease(t / 0.3), "PISTA AL NORTE", fill=GOLD, fs=60)
    if t < tr:
        k = ease(t / 0.5)
        o += jet(540, 1340, 0.8 * k + 0.05)
    else:
        k = ease((t - tr) / 0.4)
        o += jet(540, 1340, 0.85, color="#f8f9fa")
        o += badge(540, 1720, k, "¡REAPARECE!", fill=LIME, fs=64, rot=-3)
    if t >= ts:
        o += no_stars(540, 1000, ease((t - ts) / 0.3))
    return o


def s4(t, a, W, D):  # pregunta + cierre del garaje; bucle: termina en la imagen del gancho
    tc = wa(W, ["Comenta", "comenta"], D * 0.3)
    o = hook_image(t, a, talk=True)
    if t < tc:
        o += badge(540, 300, ease(t / 0.3), "¿JET O COCHE?", fill=GOLD, fs=64, rot=3 * math.sin(t * 2))
    elif t < D - 0.35:
        o += garage_bar(t, tc, y=1350)
    return o


SKY = '<rect width="1080" height="1920" fill="#48cae4"/>'
SCENES = [
    dict(bg=bg_beach_sunset(), fn=s0, big="GRATIS", h="El jet privado de GTA 6"),
    dict(bg=SKY, fn=s1, h="Cellerica Shamal", sub="no se compra"),
    dict(bg='<rect width="1080" height="1920" fill="#14213d"/>', fn=s2, h="Lucía · capítulo 3", sub="misiones de Cellerica"),
    dict(bg=SKY, fn=s3, h="Pista al norte de Belville", sub="0 estrellas"),
    dict(bg=bg_beach_sunset(), fn=s4, big="GRATIS", h="El jet privado de GTA 6"),
]

META = dict(
    title="GTA 6: el jet privado es GRATIS",
    thumb="#47 JET GRATIS",
    description="En GTA 6 puedes tener un jet privado gratis: el Cellerica Shamal. Juega con Lucía el capítulo 3 y "
                "completa toda la cadena de misiones de Cellerica de Andy, en Belville. Después, el jet te espera en "
                "la pista privada al norte de Belville: los guardias no llaman a la policía, así que no da estrellas, y "
                "si lo estrellas vuelve a aparecer. Ojo: los aviones no se pueden registrar, y la cadena pide pagar "
                "una cuota al empezar. Lo recogen las guías de GamesRadar y GameSpot. Sin glitches ni trampas. Arte "
                "propio, sin capturas ni logotipos.\n\n"
                "Y comenta: tu coche entra en El Garaje de Leonida, el garaje que construimos entre todos.\n"
                "#shorts #gta6 #gtavi #jetprivado #gta6trucos",
    tags=["GTA 6", "GTA VI", "jet privado GTA 6", "Cellerica Shamal", "GTA 6 avión gratis", "GTA 6 Cellerica",
          "GTA 6 trucos", "GTA 6 guía", "El Garaje de Leonida"],
    made_for_kids=False,
    pinned="¿Ya tienes el jet? Dinos en qué misión vas. Esta noche, el #48. Y comenta: tu coche entra en el garaje",
    related="Truco #43: GTA 6: el coche más rápido es GRATIS (0043-coche-mas-rapido-gratis)",
)

facts = [
    ("El jet privado Buckingham Cellerica Shamal se consigue gratis al completar toda la cadena de Cellerica de Andy "
     "(Lucía, capítulo 3, empieza en Belville)",
     "GamesRadar ('How to get a jet in GTA 6 easily...', 'GTA 6 Cellerica questline walkthrough'); GameSpot ('You Can "
     "Unlock A Private Jet In GTA 6 And The Cops Won't Even Mind'); también SVG, AlcastHQ, GTABase, Playnews",
     "consultado 2026-12-30 por resúmenes de búsqueda (gamespot.com no accesible)"),
    ("Está en la pista privada al norte de Belville (detrás de la mansión); los guardias no llaman a la policía (0 "
     "estrellas) y el jet reaparece si se estrella",
     "GamesRadar; GameSpot; también AlcastHQ, games.gg", "consultado 2026-12-30"),
    ("DUDOSO / fuera de la voz: cuota de 5.000 $ (¿se recupera?), responder a los mensajes de Andy para que aparezca, "
     "GTABase dice que sí da nivel de búsqueda si lo coges SIN acabar la cadena", "GTABase, SVG, games.gg", "a revisar"),
]
