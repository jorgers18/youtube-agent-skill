"""TRUCO #45 — GTA 6: dónde está la moto más rápida (vídeo ÚTIL, CRECIMIENTO.md §13).

Hecho (guías de medios serios, consultado 29/12/2026 por resúmenes de búsqueda; insider-gaming.com y
videogameschronicle.com no accesibles desde el entorno):
  - La moto más rápida del juego por estadística es la Principe Burnished Alvino (versión "standout" de la Alvino V1):
    velocidad 7,6 / aceleración 8,3; por delante de la Lectro de Emilio (7,4) y la SFB 1000 de KD (7,1).
  - Está aparcada en el garaje abierto de una mansión en el sureste de Starfish Island (Vice City), en la misma zona
    que el Thrax de Andrew Node (#43). No se vende; no lleva localizador; registrarla cuesta 9.150 $.
  - GamesRadar, "The fastest bikes in GTA 6 and where to find them" (Alvino, velocidad 7,6, la más rápida).
  - GameSpot, "Best Standout Vehicles To Find In GTA 6" (gratis, Starfish Island, registro ~9.000 $).
  - Vice, "Fastest motorcycle in GTA 6" (vice.com/en/article/fastest-motorcycle-in-gta-6).
  - Insider Gaming, "Principe Burnished Alvino GTA 6" y "Top 10 fastest motorcycles GTA 6".
  - También: Dexerto (wiki), AlcastHQ, Red Bull, Critical Hits (BR), Playnews (FR).
DUDOSO: la guía de VGC se titula "GTA 6 Fastest Bike: Nagasaki SFB 1000" (no se pudo abrir); el resto la pone como la
más rápida "normal" (de las que salen en el tráfico). Por eso la voz dice "de todas las motos" según estadística.
Fuera de la voz: el precio de registro (va en la descripción); "se roba desde el capítulo 1, se registra desde el 2"
(solo Playnews).

Ganchos (CRECIMIENTO.md §1, §11 y §13):
  1. "Ge te a seis: dónde está la moto más rápida."                 <- ELEGIDO (útil + dónde; título en voz)
  2. "La moto más rápida de Ge te a seis no se vende."               (bien, pero registrarla cuesta dinero)
  3. "Al lado del coche más rápido de Ge te a seis hay otra joya."   (depende de haber visto el #43)
Bucle: la última frase acaba en "porque..." y vuelve al gancho; la escena final es la imagen del gancho.
Cierre: barra de El Garaje de Leonida SUBS/50 (código de 0043-coche-mas-rapido-gratis).

Arte propio: moto deportiva genérica de dibujos, mansión e isla inventadas, piloto genérico con casco; nada de
logotipos, capturas ni el diseño real de la moto del juego.
"""
import math
from art import person, car, bg_neon_city, bg_beach_sunset
from core import ease, wt

TAG = "TRUCO #45"
SUBS, GOAL = 33, 50

LINES = [
    # Fonética: "Ge te a seis" = GTA 6; "Rocstar". Cifras en letra para el TTS.
    "Ge te a seis: dónde está la moto más rápida.",
    "Es la Burnished Alvino, y no está en ninguna tienda: está aparcada en el garaje de una mansión.",
    "Ve a Starfish Island, a la esquina sureste, muy cerca del coche más rápido del juego.",
    "Velocidad siete coma seis sobre diez, la más alta de todas las motos, y no lleva localizador.",
    "¿Moto o coche? Comenta y tu coche entra en el garaje, porque...",
]

PINK, CYAN, GOLD, LIME = "#ff4fd8", "#4df3ff", "#ffd60a", "#80ffdb"
FONT = 'font-family="DejaVu Sans" font-weight="bold"'
RIDER = dict(skin="tan", hair="short", haircol="#3b2416", shirt="#80ffdb", pants="#22223b")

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



def moto(x, y, s, color="#e63946", wheel_rot=0.0, lights=False):
    """Moto deportiva genérica de perfil (sin marca)."""
    def wheel(cx):
        return (f'<g transform="translate({cx},0) rotate({wheel_rot % 360:.0f})">'
                f'<circle r="70" fill="#111"/><circle r="40" fill="#adb5bd"/>'
                f'<path d="M-40 0 H40 M0 -40 V40" stroke="#495057" stroke-width="8"/></g>')
    return (f'<g transform="translate({x},{y}) scale({s:.2f})">'
            + wheel(-170) + wheel(170)
            + f'<path d="M-170 0 L-60 -90 L90 -90 L170 0" fill="none" stroke="#343a40" stroke-width="16"/>'
            f'<path d="M-120 -80 Q-40 -170 60 -150 L150 -120 L190 -60 L60 -40 L-90 -40 Z" fill="{color}" stroke="#111" stroke-width="8"/>'
            f'<path d="M-150 -110 L-60 -120 L-40 -95 L-140 -85 Z" fill="#111"/>'
            f'<path d="M120 -150 L190 -175" stroke="#111" stroke-width="12" stroke-linecap="round"/>'
            + (f'<path d="M200 -90 L420 -140 L420 -20 Z" fill="{GOLD}" opacity=".35"/>' if lights else '')
            + f'<circle cx="195" cy="-90" r="16" fill="{GOLD}" stroke="#111" stroke-width="5"/></g>')


def island_map(x, y, s, t):
    """Isla inventada con un punto parpadeante en la esquina sureste."""
    p = 0.5 + 0.5 * math.sin(t * 8)
    return (f'<g transform="translate({x},{y}) scale({s:.2f})">'
            f'<rect x="-420" y="-320" width="840" height="640" rx="40" fill="#48cae4" stroke="#111" stroke-width="10"/>'
            f'<path d="M-300 -180 Q-100 -260 150 -200 Q320 -150 300 60 Q280 220 60 230 Q-200 240 -290 80 Q-360 -60 -300 -180 Z" '
            f'fill="#e9c46a" stroke="#111" stroke-width="8"/>'
            f'<path d="M-200 -40 H200 M0 -200 V200" stroke="#fff" stroke-width="14" opacity=".8"/>'
            f'<circle cx="210" cy="150" r="{40 + 20 * p:.0f}" fill="{PINK}" opacity=".35"/>'
            f'<circle cx="210" cy="150" r="30" fill="{PINK}" stroke="#111" stroke-width="6"/>'
            f'<text x="0" y="-250" {FONT} font-size="44" text-anchor="middle" fill="#111">STARFISH ISLAND</text>'
            f'<text x="190" y="290" {FONT} font-size="40" text-anchor="middle" fill="#111">SURESTE</text></g>')


def no_tracker(x, y, s):
    if s <= 0:
        return ""
    return (f'<g transform="translate({x},{y}) scale({s:.2f})">'
            f'<circle r="110" fill="#fff" stroke="#d00000" stroke-width="16"/>'
            f'<path d="M0 -60 a45 45 0 0 1 45 45 c0 40 -45 85 -45 85 c0 0 -45 -45 -45 -85 a45 45 0 0 1 45 -45 Z" fill="#111"/>'
            f'<path d="M-80 -80 L80 80" stroke="#d00000" stroke-width="16"/></g>')


def hook_image(t, a, talk=True):
    o = speed_lines(t, 1250)
    o += moto(540 + 10 * math.sin(t * 9), 1350, 1.35, color="#e63946", wheel_rot=t * 900, lights=True)
    o += badge(540, 1660, 0.95 + 0.04 * math.sin(t * 5), "¿DÓNDE ESTÁ?", fill=GOLD, fs=72, rot=-4)
    o += person(160, 1860, 0.34, face="shock", mouth=m(a) if talk else None, **RIDER)
    return o


def s0(t, a, W, D):  # gancho: moto en grande desde el fotograma 0
    return hook_image(t, a)


def s1(t, a, W, D):  # Burnished Alvino; no se vende; garaje de una mansión
    tg = wa(W, ["garaje", "mansión"], D * 0.6)
    o = mansion(540, 1050, 1.0)
    k = ease((t - tg) / 0.4) if t >= tg else 0
    o += moto(540 - 500 * (1 - k), 1450, 0.9, color="#e63946", wheel_rot=t * 300 * (1 - k))
    o += badge(540, 1720, ease(t / 0.35), "NO SE VENDE", fill="#ffffff", ink="#d00000", fs=60, rot=-3)
    o += badge(540, 640, ease(t / 0.35), "BURNISHED ALVINO", fill=GOLD, fs=56, rot=-2)
    return o


def s2(t, a, W, D):  # mapa de Starfish Island, esquina sureste; cerca del coche más rápido
    tc = wa(W, ["coche"], D * 0.6)
    o = island_map(540, 1000, 1.0, t)
    if t >= tc:
        k = ease((t - tc) / 0.35)
        o += car(330, 1560, 0.75 * k + 0.05, color="#7b2cbf", kind="sport")
        o += badge(330, 1760, k, "EL #43", fill=LIME, fs=56)
    o += person(900, 1860, 0.32, face="smile", mouth=m(a), **RIDER)
    return o


def s3(t, a, W, D):  # velocidad 7,6 / 10; sin localizador
    tl = wa(W, ["localizador"], D * 0.75)
    k = ease(t / 0.6)
    o = gauge(540, 1000, 0.9 * k + 0.1, 7.6 * k, t)
    o += badge(540, 1330, ease((t - 0.6) / 0.3), "LA MÁS ALTA EN MOTOS", fill=GOLD, fs=52, rot=2 * math.sin(t * 6))
    if t >= tl:
        o += no_tracker(540, 1650, ease((t - tl) / 0.3))
    else:
        o += moto(540, 1700, 0.8, color="#e63946", wheel_rot=t * 900, lights=True)
    return o


def s4(t, a, W, D):  # pregunta + cierre del garaje; bucle: termina en la imagen del gancho
    tc = wa(W, ["Comenta", "comenta"], D * 0.3)
    o = hook_image(t, a, talk=True)
    if t < tc:
        o += badge(540, 820, ease(t / 0.3), "¿MOTO O COCHE?", fill=GOLD, fs=60, rot=3 * math.sin(t * 2))
    elif t < D - 0.35:
        o += garage_bar(t, tc, y=1350)
    return o


SCENES = [
    dict(bg=bg_neon_city(45), fn=s0, big="7,6", h="La moto más rápida de GTA 6"),
    dict(bg='<rect width="1080" height="1920" fill="#2d6a4f"/>', fn=s1, h="Burnished Alvino", sub="no se vende"),
    dict(bg=bg_beach_sunset(), fn=s2, h="Starfish Island", sub="esquina sureste"),
    dict(bg='<rect width="1080" height="1920" fill="#14213d"/>', fn=s3, h="Velocidad 7,6 / 10", sub="sin localizador"),
    dict(bg=bg_neon_city(45), fn=s4, big="7,6", h="La moto más rápida de GTA 6"),
]

META = dict(
    title="GTA 6: dónde está la moto más rápida",
    thumb="#45 MOTO 7,6",
    description="La moto más rápida de GTA 6 por estadística es la Burnished Alvino (velocidad 7,6 de 10): no se vende "
                "ni lleva localizador. Está aparcada en el garaje de una mansión en la esquina sureste de Starfish "
                "Island, en Vice City, cerca del Thrax de Andrew Node, el coche más rápido. Ojo: registrarla en Moses "
                "cuesta unos 9.150 $. Lo recogen las guías de GamesRadar y GameSpot. Sin glitches ni trampas. Arte "
                "propio, sin capturas ni logotipos.\n\n"
                "Y comenta: tu coche entra en El Garaje de Leonida, el garaje que construimos entre todos.\n"
                "#shorts #gta6 #gtavi #motomasrapida #starfishisland",
    tags=["GTA 6", "GTA VI", "moto más rápida GTA 6", "Burnished Alvino", "GTA 6 motos", "Starfish Island",
          "GTA 6 trucos", "GTA 6 guía", "El Garaje de Leonida"],
    made_for_kids=False,
    pinned="¿Moto o coche: cuál te quedas? Esta noche, el #46. Y comenta: tu coche entra en el garaje",
    related="Truco #43: GTA 6: el coche más rápido es GRATIS (0043-coche-mas-rapido-gratis)",
)

facts = [
    ("La Principe Burnished Alvino es la moto más rápida de GTA 6 por estadística (velocidad 7,6, aceleración 8,3; "
     "Lectro de Emilio 7,4; SFB 1000 de KD 7,1)",
     "GamesRadar ('The fastest bikes in GTA 6'); GameSpot ('Best Standout Vehicles'); también Vice, Insider Gaming ('Top 10 fastest "
     "motorcycles'); también Dexerto (wiki), AlcastHQ, Red Bull, Critical Hits",
     "consultado 2026-12-29 por resúmenes de búsqueda (insider-gaming.com y videogameschronicle.com no accesibles)"),
    ("Está en el garaje abierto de una mansión en el sureste de Starfish Island, cerca del Thrax de Andrew Node; no se "
     "vende y no lleva localizador",
     "Insider Gaming; AlcastHQ; Dexerto (wiki); Critical Hits (BR); Playnews (FR)", "consultado 2026-12-29"),
    ("DUDOSO / no usado en voz: VGC titula su guía 'Fastest Bike: Nagasaki SFB 1000' (probablemente la más rápida de "
     "tráfico); registro 9.150 $ (solo en descripción)", "VGC (titular); Wikily, AlcastHQ", "a revisar"),
]
