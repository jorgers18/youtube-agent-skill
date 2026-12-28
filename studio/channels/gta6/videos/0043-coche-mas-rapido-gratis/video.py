"""TRUCO #43 — GTA 6: el coche más rápido del juego es gratis (vídeo ÚTIL, CRECIMIENTO.md §13).

Hecho (guías de medios serios, consultado 28/12/2026 por resúmenes de búsqueda; pcgamer.com y vandal.elespanol.com no
accesibles desde el entorno):
  - El coche más rápido del juego por estadística es el Thrax de Andrew Node (versión única del Truffade Thrax,
    superdeportivo de inspiración Bugatti): velocidad 9,2 / aceleración 8,9 (el Thrax normal, 8,7).
  - No se vende ni sale en el tráfico: se consigue con la investigación secundaria "No Flusher" en Vice Beach
    (escanear 10 pintadas de un váter con el móvil), que lleva al garaje de la mansión de Andrew Node en Starfish Island.
  - PC Gamer, "GTA 6 Truffade Thrax: How to get Andrew Node's supercharged version" ("true fastest car around",
    escanear las pintadas No Flusher).
  - Vandal, guía "Los mejores coches y vehículos de cada tipo" (Thrax de Andrew Node: velocidad 9,2, aceleración 8,9).
  - También: Insider Gaming ("How to get the fastest car in GTA 6"), Gameblog (FR), The Tab, Dexerto (wiki).
Fuera de la voz: el atajo con glitch del garaje (es un exploit: NO); el coste de registrarlo en Moses (70.000 $ o
gratis si es el primer registro: las guías no coinciden; va en la descripción como aviso); el total de pintadas (15).
"Andrew Node, un millonario de la tecnología": así lo describen la wiki y las guías (personaje ficticio).

Ganchos (CRECIMIENTO.md §1, §11 y §13):
  1. "Ge te a seis: el coche más rápido del juego es gratis."          <- ELEGIDO (útil + imposible; título en voz)
  2. "No compres coches en Ge te a seis: el mejor te lo regalan."      (útil, pero "regalan" no es exacto)
  3. "El coche más rápido de Ge te a seis está escondido en una mansión." (dónde está, sin el "gratis")
Bucle: la última frase acaba en "porque..." y vuelve al gancho; la escena final es la imagen del gancho.
Cierre: barra de El Garaje de Leonida SUBS/50 (código de 0041-ochenta-horas).

Arte propio: superdeportivo genérico de dibujos (art.car), pintada de váter inventada, mansión y móvil sin marca;
nada de logotipos, capturas ni el diseño real del coche del juego.
"""
import math
from art import person, car, bg_neon_city, bg_beach_sunset
from core import ease, wt

TAG = "TRUCO #43"
SUBS, GOAL = 32, 50

LINES = [
    # Fonética: "Ge te a seis" = GTA 6; "Rocstar". Cifras en letra para el TTS.
    "Ge te a seis: el coche más rápido del juego es gratis.",
    "Es el Thrax de Andrew Node, un millonario de la tecnología, y no se vende en ninguna tienda.",
    "Busca en Vice Beach las pintadas de un váter, las de No Flusher, y escanea diez con el móvil.",
    "La pista te lleva a su mansión de Starfish Island: velocidad nueve coma dos sobre diez, la más alta del juego.",
    "¿Ya lo tienes? Comenta y tu coche entra en el garaje, porque...",
]

PINK, CYAN, GOLD, LIME = "#ff4fd8", "#4df3ff", "#ffd60a", "#80ffdb"
FONT = 'font-family="DejaVu Sans" font-weight="bold"'
DRIVER = dict(skin="tan", hair="short", haircol="#3b2416", shirt="#80ffdb", pants="#22223b")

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


def price_tag(x, y, s, rot=-8):
    """Etiqueta de precio con 0 $ y 'GRATIS'."""
    if s <= 0:
        return ""
    return (f'<g transform="translate({x},{y}) rotate({rot}) scale({s:.2f})">'
            f'<path d="M-200 -90 H170 L230 0 L170 90 H-200 Z" fill="{LIME}" stroke="#111" stroke-width="10"/>'
            f'<circle cx="160" cy="0" r="16" fill="#111"/>'
            f'<text x="-20" y="30" {FONT} font-size="100" text-anchor="middle" fill="#111">0 $</text></g>')


def toilet_tag(x, y, s, glow=0.0):
    """Pintada inventada de un váter tachado (No Flusher), estilo grafiti."""
    return (f'<g transform="translate({x},{y}) scale({s:.2f})">'
            f'<circle r="{120 + 20 * glow:.0f}" fill="{GOLD}" opacity="{0.25 * glow:.2f}"/>'
            f'<rect x="-50" y="-90" width="100" height="60" rx="10" fill="none" stroke="{PINK}" stroke-width="12"/>'
            f'<path d="M-70 -25 H70 Q70 50 0 60 Q-70 50 -70 -25 Z" fill="none" stroke="{PINK}" stroke-width="12"/>'
            f'<rect x="-30" y="55" width="60" height="40" fill="none" stroke="{PINK}" stroke-width="12"/>'
            f'<path d="M-100 -100 L100 100" stroke="{CYAN}" stroke-width="14"/></g>')


def phone(x, y, s, scanning=True, t=0.0):
    bar = (math.sin(t * 6) + 1) / 2
    return (f'<g transform="translate({x},{y}) scale({s:.2f})">'
            f'<rect x="-110" y="-200" width="220" height="400" rx="34" fill="#111"/>'
            f'<rect x="-95" y="-175" width="190" height="350" rx="20" fill="#1a1d2b"/>'
            + (f'<rect x="-80" y="{-150 + 290 * bar:.0f}" width="160" height="8" fill="{LIME}"/>'
               f'<text y="150" {FONT} font-size="30" text-anchor="middle" fill="{LIME}">ESCANEANDO</text>' if scanning else '')
            + '</g>')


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


def hook_image(t, a, talk=True):
    o = speed_lines(t, 1250)
    o += car(540 + 10 * math.sin(t * 9), 1280, 1.45, color="#7b2cbf", kind="sport", wheel_rot=t * 900, lights=True)
    o += price_tag(540, 1660, 0.95 + 0.04 * math.sin(t * 5))
    o += person(160, 1860, 0.34, face="shock", mouth=m(a) if talk else None, **DRIVER)
    return o


def s0(t, a, W, D):  # gancho: superdeportivo + "0 $" en grande desde el fotograma 0
    return hook_image(t, a)


def s1(t, a, W, D):  # Thrax de Andrew Node; no se vende en tiendas
    tt = wa(W, ["tienda"], D * 0.75)
    o = car(540, 1150, 1.2, color="#7b2cbf", kind="sport", wheel_rot=0)
    k = ease((t - tt) / 0.3) if t >= tt else 0
    o += (f'<g transform="translate(540,1600) scale({0.4 + 0.6 * k:.2f})" opacity="{k:.2f}">'
          f'<rect x="-330" y="-110" width="660" height="220" rx="24" fill="#fff" stroke="#111" stroke-width="10"/>'
          f'<text y="-15" {FONT} font-size="64" text-anchor="middle" fill="#111">TIENDA</text>'
          f'<text y="70" {FONT} font-size="58" text-anchor="middle" fill="#d00000">NO SE VENDE</text>'
          f'<path d="M-300 -90 L300 90" stroke="#d00000" stroke-width="14"/></g>')
    o += badge(540, 820, ease(t / 0.35), "THRAX DE ANDREW NODE", fill=GOLD, fs=52, rot=-2)
    return o


def s2(t, a, W, D):  # pintadas de váter en Vice Beach; escanea 10
    o = ""
    for i in range(5):
        ti = D * (0.1 + 0.12 * i)
        k = ease((t - ti) / 0.3) if t >= ti else 0
        x, y = 160 + (i % 3) * 380 - (i // 3) * -190, 880 + (i // 3) * 300
        o += f'<g opacity="{k:.2f}">' + toilet_tag(x, y, 0.8, glow=k) + '</g>'
    n = min(10, max(0, int((t / max(0.1, D * 0.85)) * 10)))
    o += phone(540, 1520, 0.9, True, t)
    o += badge(540, 1820, 1.0, f"{n} / 10", fill=LIME, fs=72)
    o += person(900, 1860, 0.32, face="smile", mouth=m(a), **DRIVER)
    return o


def s3(t, a, W, D):  # mansión de Starfish Island; velocidad 9,2 / 10
    tg = wa(W, ["nueve", "velocidad"], D * 0.45)
    o = mansion(540, 1000, 1.0)
    if t >= tg:
        k = ease((t - tg) / 0.4)
        o += gauge(540, 1480, 0.9 * k + 0.1, 9.2 * k, t)
        o += badge(540, 1790, ease((t - tg - 0.4) / 0.3), "¡LA MÁS ALTA!", fill=GOLD, fs=60, rot=3 * math.sin(t * 6))
    else:
        o += car(540 + 300 * (1 - ease(t / 1.2)), 1450, 1.0, color="#7b2cbf", wheel_rot=t * 600, lights=True)
    return o


def s4(t, a, W, D):  # pregunta + cierre del garaje; bucle: termina en la imagen del gancho
    tc = wa(W, ["Comenta", "comenta"], D * 0.3)
    o = hook_image(t, a, talk=True)
    if t < tc:
        o += badge(540, 820, ease(t / 0.3), "¿YA LO TIENES?", fill=GOLD, fs=60, rot=3 * math.sin(t * 2))
    elif t < D - 0.35:
        o += garage_bar(t, tc, y=1350)
    return o


SCENES = [
    dict(bg=bg_neon_city(43), fn=s0, big="GRATIS", h="El coche más rápido de GTA 6"),
    dict(bg='<rect width="1080" height="1920" fill="#14213d"/>', fn=s1, h="Thrax de Andrew Node", sub="no se vende"),
    dict(bg=bg_beach_sunset(), fn=s2, h="Pintadas No Flusher", sub="escanea 10 en Vice Beach"),
    dict(bg='<rect width="1080" height="1920" fill="#2d6a4f"/>', fn=s3, h="Mansión de Starfish Island", sub="velocidad 9,2 / 10"),
    dict(bg=bg_neon_city(43), fn=s4, big="GRATIS", h="El coche más rápido de GTA 6"),
]

META = dict(
    title="GTA 6: el coche más rápido es GRATIS",
    thumb="#43 GRATIS",
    description="El coche más rápido de GTA 6 por estadística es el Thrax de Andrew Node (velocidad 9,2 de 10): no se "
                "vende ni sale en el tráfico. Se consigue con la investigación No Flusher: escanea 10 pintadas de un "
                "váter en Vice Beach con el móvil y la pista te lleva a su mansión de Starfish Island. Ojo: registrarlo "
                "en Moses puede costar dinero si no es tu primer registro. Lo recogen las guías de PC Gamer y Vandal. "
                "Sin glitches ni trampas. Arte propio, sin capturas ni logotipos.\n\n"
                "Y comenta: tu coche entra en El Garaje de Leonida, el garaje que construimos entre todos.\n"
                "#shorts #gta6 #gtavi #cochemasrapido #thrax",
    tags=["GTA 6", "GTA VI", "coche más rápido GTA 6", "GTA 6 coche gratis", "Thrax GTA 6", "Andrew Node",
          "No Flusher", "GTA 6 trucos", "GTA 6 guía", "El Garaje de Leonida"],
    made_for_kids=False,
    pinned="¿Ya tienes el Thrax? Dinos en qué capítulo lo pillaste. Esta noche, el #44. Y comenta: tu coche entra en "
           "el garaje",
    related="Oficial #41: Tardó 80 horas en pasarse GTA 6 (0041-ochenta-horas)",
)

facts = [
    ("El Thrax de Andrew Node es el coche más rápido de GTA 6 por estadística (velocidad 9,2, aceleración 8,9; el "
     "Thrax normal 8,7)",
     "Vandal (guía 'Los mejores coches y vehículos de cada tipo'); PC Gamer ('GTA 6 Truffade Thrax: How to get Andrew "
     "Node's supercharged version', 'true fastest car around'); también Insider Gaming, Dexerto (wiki), The Tab",
     "consultado 2026-12-28 por resúmenes de búsqueda (pcgamer.com y vandal.elespanol.com no accesibles)"),
    ("No se vende ni aparece en el tráfico; se consigue con la investigación 'No Flusher' (escanear 10 pintadas en Vice "
     "Beach), que lleva al garaje de la mansión de Andrew Node en Starfish Island",
     "PC Gamer (misma guía); Insider Gaming ('how-to-get-the-truffage-andrew-nodes-thrax-no-flusher-locations'); "
     "Gameblog (FR); GTABase, Keengamer",
     "consultado 2026-12-28"),
    ("NO usados: atajo con glitch del garaje (exploit); coste de registro en Moses (70.000 $ o gratis si es el primero: "
     "las guías no coinciden); total de pintadas (15)", "guías", "descartado"),
]
