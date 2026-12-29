"""EASTER EGG #46 — GTA 6 esconde el coche de Scarface (franquicia que conoce todo el mundo, CRECIMIENTO.md §13).

Hecho (lo encontraron los jugadores; Rockstar no lo ha comentado). Consultado 29/12/2026 por resúmenes de búsqueda;
videogameschronicle.com e insider-gaming.com no accesibles desde el entorno:
  - Easter egg en dos partes. 1) Motel Sunlite de Ocean Beach (Vice City): yendo solo, a mediodía, se activa una
    escena calcada a la del baño de "El precio del poder" (Scarface, 1983). 2) En un muelle de Waxman Island (al sur del
    restaurante The Savannah) hay un descapotable rojo (Albany Cereza Mañana) como el de Tony Montana; en el maletero,
    una camisa hawaiana como la de la película.
  - VGC, "GTA 6: All Scarface easter eggs and references" (guía).
  - GIGA (DE), "GTA 6: Scarface-Easter-Egg: Waffe, Auto & Hemd von Tony Montana finden".
  - También: Insider Gaming (recompensa: subfusil "Little Friend W-10", camisa y vehículo), Dexerto (wiki y FR),
    Gfinity, GTABase (comparación con el de GTA Vice City).
Tono (CANAL.md, PEGI 18): NO se describe la escena del baño (sangre, motosierra); en voz solo "una escena calcada a la
película". Fuera: el arma "Little Friend" (violencia); la hora exacta (12-13 h o 12-14 h: las guías no coinciden).

Ganchos (CRECIMIENTO.md §1, §11 y §13):
  1. "Ge te a seis esconde el coche de Scarface."                 <- ELEGIDO (franquicia + imposible; título en voz)
  2. "En Ge te a seis puedes llevar la camisa de Tony Montana."  (útil, pero "Tony Montana" lo reconoce menos gente)
  3. "Hay un motel en Ge te a seis que es de película."          (vago)
Bucle: la última frase acaba en "porque..." y vuelve al gancho; la escena final es la imagen del gancho.
Cierre: barra de El Garaje de Leonida SUBS/50 (código de 0043-coche-mas-rapido-gratis).

Arte propio: descapotable rojo genérico de dibujos, motel y muelle inventados, camisa hawaiana sin estampado real;
personajes genéricos (nunca parecidos a Al Pacino ni a los protagonistas); nada de logotipos, carteles ni capturas.
"""
import math
from art import person, car, bg_neon_city, bg_beach_sunset
from core import ease, wt

TAG = "EASTER EGG #46"
SUBS, GOAL = 33, 50

LINES = [
    # Fonética: "Ge te a seis" = GTA 6; "Rocstar". Cifras en letra para el TTS.
    "Ge te a seis esconde el coche de Scarface.",
    "Lo encontraron los jugadores: primero, en un motel de Ocean Beach, salta una escena calcada a la película.",
    "Después, en un muelle de Waxman Island, te espera un descapotable rojo como el de Tony Montana.",
    "Abre el maletero: dentro está su camisa hawaiana. Rocstar no lo ha comentado.",
    "¿Qué película falta? Comenta y tu coche aparca en el garaje, porque...",
]

PINK, CYAN, GOLD, LIME = "#ff4fd8", "#4df3ff", "#ffd60a", "#80ffdb"
FONT = 'font-family="DejaVu Sans" font-weight="bold"'
FAN = dict(skin="light", hair="curly", haircol="#2b1d14", shirt="#4df3ff", pants="#22223b")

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




def speed_lines(t, y0=1200, n=7):
    o = ""
    for i in range(n):
        x = 1080 - ((t * 1600 + i * 260) % 1400)
        o += f'<rect x="{x:.0f}" y="{y0 + i * 38 - 120}" width="{180 + 40 * (i % 3)}" height="10" rx="5" fill="#fff" opacity=".55"/>'
    return o


def mansion(x, y, s):
    return (f'<g transform="translate({x},{y}) scale({s:.2f})">'
            f'<rect x="-360" y="-200" width="720" height="260" fill="#f8f9fa" stroke="#111" stroke-width="8"/>'
            f'<path d="M-400 -200 L0 -330 L400 -200 Z" fill="#e9c46a" stroke="#111" stroke-width="8"/>'
            + ''.join(f'<rect x="{-320 + i * 130}" y="-160" width="80" height="80" fill="{CYAN}" stroke="#111" stroke-width="5"/>'
                      for i in range(6))
            + f'<rect x="-180" y="-40" width="360" height="100" fill="#3d405b" stroke="#111" stroke-width="6"/>'
            f'<text y="25" {FONT} font-size="44" text-anchor="middle" fill="{GOLD}">GARAJE</text></g>')


def gauge(x, y, s, val, t):
    """Velocímetro de estadística: 9,2 / 10."""
    ang = -120 + 240 * (val / 10)
    txt = f"{val:.1f}".replace(".", ",")
    return (f'<g transform="translate({x},{y}) scale({s:.2f})">'
            f'<path d="M-200 60 A210 210 0 1 1 200 60" fill="#0d0f16" stroke="#fff" stroke-width="12"/>'
            f'<path d="M-170 40 A180 180 0 1 1 170 40" fill="none" stroke="{PINK}" stroke-width="26" stroke-dasharray="30 12"/>'
            f'<rect x="-8" y="-170" width="16" height="170" rx="8" fill="{GOLD}" transform="rotate({ang:.0f})"/>'
            f'<circle r="22" fill="{GOLD}"/>'
            f'<text y="140" {FONT} font-size="110" text-anchor="middle" fill="#fff" stroke="#111" stroke-width="4" '
            f'paint-order="stroke">{txt}</text></g>')



def motel(x, y, s, t):
    """Motel inventado de una planta con letrero de neón genérico."""
    blink = 1.0 if math.sin(t * 7) > -0.3 else 0.35
    return (f'<g transform="translate({x},{y}) scale({s:.2f})">'
            f'<rect x="-420" y="-160" width="840" height="300" fill="#f4a261" stroke="#111" stroke-width="8"/>'
            f'<rect x="-440" y="-190" width="880" height="40" fill="#e76f51" stroke="#111" stroke-width="6"/>'
            + ''.join(f'<rect x="{-380 + i * 160}" y="-110" width="90" height="190" fill="#264653" stroke="#111" stroke-width="5"/>'
                      f'<text x="{-335 + i * 160}" y="-125" {FONT} font-size="26" text-anchor="middle" fill="#111">{101 + i}</text>'
                      for i in range(5))
            + f'<rect x="-200" y="-380" width="400" height="140" rx="20" fill="#0d0f16" stroke="{PINK}" stroke-width="8" opacity="{blink}"/>'
            f'<text y="-290" {FONT} font-size="72" text-anchor="middle" fill="{PINK}" opacity="{blink}">MOTEL</text></g>')


def clapper(x, y, s, rot=0.0):
    """Claqueta de cine."""
    if s <= 0:
        return ""
    return (f'<g transform="translate({x},{y}) rotate({rot:.1f}) scale({s:.2f})">'
            f'<rect x="-150" y="-60" width="300" height="200" rx="10" fill="#111"/>'
            f'<g transform="rotate(-14 -150 -60)"><rect x="-150" y="-110" width="300" height="50" fill="#fff" stroke="#111" stroke-width="6"/>'
            + ''.join(f'<path d="M{-130 + i * 60} -110 l30 50 h-25 l-30 -50 Z" fill="#111"/>' for i in range(5))
            + f'</g><text y="70" {FONT} font-size="54" text-anchor="middle" fill="#fff">1983</text></g>')


def dock(y):
    return (f'<rect x="0" y="{y}" width="1080" height="80" fill="#8d6e63" stroke="#111" stroke-width="6"/>'
            + ''.join(f'<rect x="{40 + i * 140}" y="{y + 80}" width="26" height="200" fill="#6d4c41"/>' for i in range(8))
            + f'<rect x="0" y="{y + 120}" width="1080" height="400" fill="#0077b6" opacity=".85"/>')


def shirt(x, y, s, rot=0.0):
    """Camisa hawaiana genérica (flores inventadas)."""
    if s <= 0:
        return ""
    flowers = ''.join(f'<circle cx="{fx}" cy="{fy}" r="22" fill="{GOLD}" stroke="#111" stroke-width="4"/>'
                      f'<circle cx="{fx}" cy="{fy}" r="8" fill="{PINK}"/>'
                      for fx, fy in [(-80, -40), (40, -70), (90, 40), (-40, 70), (-110, 110), (100, 140)])
    return (f'<g transform="translate({x},{y}) rotate({rot:.1f}) scale({s:.2f})">'
            f'<path d="M-160 -150 L-60 -190 Q0 -150 60 -190 L160 -150 L230 -40 L150 0 L140 200 H-140 L-150 0 L-230 -40 Z" '
            f'fill="#2a9d8f" stroke="#111" stroke-width="10"/>'
            f'<path d="M-60 -190 L0 -100 L60 -190" fill="none" stroke="#111" stroke-width="8"/>'
            + flowers + '</g>')


def trunk_open(x, y, s, k):
    """Maletero que se abre (rectángulo que gira)."""
    return (f'<g transform="translate({x},{y}) scale({s:.2f})">'
            f'<rect x="-220" y="-60" width="440" height="180" rx="20" fill="#d00000" stroke="#111" stroke-width="8"/>'
            f'<rect x="-190" y="-40" width="380" height="130" fill="#111"/>'
            f'<g transform="rotate({-70 * k:.0f} -220 -60)"><rect x="-220" y="-90" width="440" height="40" rx="14" fill="#e63946" stroke="#111" stroke-width="8"/></g></g>')


def hook_image(t, a, talk=True):
    o = car(540 + 8 * math.sin(t * 4), 1320, 1.45, color="#d00000", kind="sport", wheel_rot=0, lights=True)
    o += clapper(830, 950, 0.9 + 0.05 * math.sin(t * 5), rot=-10 + 6 * math.sin(t * 3))
    o += badge(540, 1660, 0.95 + 0.04 * math.sin(t * 5), "SCARFACE", fill=GOLD, fs=80, rot=-4)
    o += person(160, 1860, 0.34, face="shock", mouth=m(a) if talk else None, **FAN)
    return o


def s0(t, a, W, D):  # gancho: descapotable rojo + claqueta desde el fotograma 0
    return hook_image(t, a)


def s1(t, a, W, D):  # lo encontraron los jugadores; motel de Ocean Beach; escena de película
    tm = wa(W, ["película"], D * 0.75)
    o = motel(540, 1300, 1.0, t)
    o += badge(540, 700, ease(t / 0.35), "LO ENCONTRARON LOS JUGADORES", fill=LIME, fs=44, rot=-2)
    if t >= tm:
        o += clapper(540, 1620, ease((t - tm) / 0.3), rot=6 * math.sin(t * 5))
    o += person(900, 1860, 0.32, face="smile", mouth=m(a), **FAN)
    return o


def s2(t, a, W, D):  # muelle de Waxman Island: descapotable rojo
    k = ease(t / 1.0)
    o = dock(1450)
    o += car(540 - 520 * (1 - k), 1440, 1.2, color="#d00000", kind="sport", wheel_rot=t * 600 * (1 - k))
    o += badge(540, 820, ease(t / 0.35), "WAXMAN ISLAND", fill=GOLD, fs=60, rot=-2)
    return o


def s3(t, a, W, D):  # maletero -> camisa hawaiana; Rockstar no lo comenta
    tc = wa(W, ["camisa"], D * 0.35)
    tr = wa(W, ["Rocstar"], D * 0.65)
    k = ease((t - 0.2) / 0.6)
    o = trunk_open(540, 1550, 1.3, k)
    if t >= tc:
        o += shirt(540, 1050 - 60 * ease((t - tc) / 0.4), ease((t - tc) / 0.35), rot=4 * math.sin(t * 3))
    if t >= tr:
        o += badge(540, 1850, ease((t - tr) / 0.3), "ROCKSTAR NO LO COMENTA", fill="#ffffff", fs=44)
    return o


def s4(t, a, W, D):  # pregunta + cierre del garaje; bucle: termina en la imagen del gancho
    tc = wa(W, ["Comenta", "comenta"], D * 0.3)
    o = hook_image(t, a, talk=True)
    if t < tc:
        o += badge(540, 820, ease(t / 0.3), "¿QUÉ PELÍCULA FALTA?", fill=GOLD, fs=56, rot=3 * math.sin(t * 2))
    elif t < D - 0.35:
        o += garage_bar(t, tc, y=1350)
    return o


BIG = '<span style="font-size:160px">SCARFACE</span>'  # 1500/8 = 187 px no cabe; 160 px >= 140 (§11)

SCENES = [
    dict(bg=bg_neon_city(46), fn=s0, big=BIG, h="El coche de Scarface en GTA 6"),
    dict(bg=bg_neon_city(7), fn=s1, h="Motel de Ocean Beach", sub="escena de película"),
    dict(bg=bg_beach_sunset(), fn=s2, h="Muelle de Waxman Island", sub="descapotable rojo"),
    dict(bg='<rect width="1080" height="1920" fill="#14213d"/>', fn=s3, h="En el maletero", sub="su camisa hawaiana"),
    dict(bg=bg_neon_city(46), fn=s4, big=BIG, h="El coche de Scarface en GTA 6"),
]

META = dict(
    title="GTA 6 esconde el coche de Scarface",
    thumb="#46 SCARFACE",
    description="Lo encontraron los jugadores: GTA 6 esconde un guiño en dos partes a \"El precio del poder\" "
                "(Scarface, 1983), la película de Miami. Primero, en un motel de Ocean Beach salta una escena calcada a "
                "la película (yendo solo y a mediodía; las guías no coinciden en la hora exacta). Después, en un muelle "
                "de Waxman Island hay un descapotable rojo como el de Tony Montana, con su camisa hawaiana en el "
                "maletero. Lo recogen las guías de VGC y GIGA. Rockstar no lo ha comentado. Arte propio, sin capturas "
                "ni logotipos.\n\n"
                "Y comenta: tu coche aparca en El Garaje de Leonida, el garaje que construimos entre todos.\n"
                "#shorts #gta6 #gtavi #scarface #easteregg",
    tags=["GTA 6", "GTA VI", "Scarface GTA 6", "easter egg GTA 6", "Tony Montana", "El precio del poder",
          "Waxman Island", "GTA 6 secretos", "El Garaje de Leonida"],
    made_for_kids=False,
    pinned="¿Qué película te gustaría encontrar en Vice City? Mañana, más. Comenta y tu coche aparca en el garaje",
    related="Truco #45: GTA 6: dónde está la moto más rápida (0045-moto-mas-rapida)",
)

facts = [
    ("Easter egg de Scarface en dos partes: escena en un motel de Ocean Beach (Sunlite Motel) y descapotable rojo "
     "(Albany Cereza Mañana) en un muelle de Waxman Island con la camisa hawaiana de Tony Montana en el maletero; "
     "lo encontraron los jugadores, Rockstar no lo comenta",
     "VGC ('GTA 6: All Scarface easter eggs and references'); GIGA ('Scarface-Easter-Egg: Waffe, Auto & Hemd von Tony "
     "Montana finden'); también Insider Gaming, Dexerto, Gfinity, GTABase",
     "consultado 2026-12-29 por resúmenes de búsqueda (videogameschronicle.com e insider-gaming.com no accesibles)"),
    ("NO usados: detalles del baño (gore), arma 'Little Friend W-10' (violencia), hora exacta (12-13 h o 12-14 h)",
     "guías", "descartado"),
]
