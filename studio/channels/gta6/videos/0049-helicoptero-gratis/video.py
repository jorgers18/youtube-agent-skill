"""TRUCO #49 — GTA 6: helicóptero gratis en el capítulo 1 (vídeo ÚTIL, CRECIMIENTO.md §13).

Hecho (guías de medios serios, consultado 31/12/2026 por resúmenes de búsqueda; pcgamer.com y gamespot.com no
accesibles desde el entorno):
  - El primer helicóptero es un Buckingham Maverick aparcado en un muelle de Southwind (junto a Mile Zero), al
    suroeste de la casa de Jason en Key Lento, por la Sunbelt Highway (Route 1). Está disponible en cuanto se abre el
    mundo libre en el capítulo 1 (junto con un hidroavión Dodo).
  - PC Gamer, "GTA 6: Where to find your first plane and helicopter right away": desde la entrada del aparcamiento
    (astillero Sherwin Boatworks), mirar al este: el Maverick está en un muelle tras una verja abierta.
  - GameSpot, "How To Get A Helicopter In GTA 6": Maverick aparcado en el muelle de MHH Marque Hoppers, en Southwind;
    no hay forma de quedarse un helicóptero para siempre (no se guarda en el refugio ni te lo traen).
  - También: Vice, AlcastHQ, games.gg, Dexerto (wiki).
DUDOSO / fuera de la voz: punto exacto del muelle (PC Gamer: tras la verja del astillero; GameSpot: muelle de Marque
Hoppers; misma zona); "no da estrellas" (solo guías menores); que reaparezca si no está (solo guías menores);
"2,5 millas" de la casa de Jason (PC Gamer citado de segunda mano); misión exacta tras la que se abre (Gone Fishing).

Ganchos (CRECIMIENTO.md §1, §11 y §13):
  1. "Ge te a seis: helicóptero gratis en el capítulo uno."      <- ELEGIDO (gratis + objeto que todos quieren + cuándo)
  2. "El helicóptero más fácil de Ge te a seis está al lado de tu casa." (sin "gratis"; peor portada)
  3. "Ge te a seis: vuela desde el minuto uno."                  (no es el minuto 1: es tras la 2.ª misión)
Bucle: la última frase acaba en "porque..." y vuelve al gancho; la escena final es la imagen del gancho.
Cierre: barra de El Garaje de Leonida SUBS/50.

Arte propio: helicóptero genérico de dibujos (sin marca), muelle y astillero inventados, piloto genérico; nada de
logotipos, capturas ni parecido con Jason o Lucía.
"""
import math
from art import person, toon, bg_beach_sunset
from core import ease, wt

TAG = "TRUCO #49"
SUBS, GOAL = 33, 50

LINES = [
    # Fonética: "Ge te a seis" = GTA 6; "Rocstar"; "Sauzuind" = Southwind; "Ki Lento" = Key Lento; "Máverik".
    "Ge te a seis: helicóptero gratis en el capítulo uno.",
    "Sal de la casa de Jason, en Ki Lento, y conduce hacia el suroeste hasta Sauzuind.",
    "Entra en el aparcamiento del astillero: en el muelle, detrás de una verja abierta, te espera un Máverik.",
    "Ojo: no se puede guardar en el garaje, pero cruzas el mapa volando desde el principio.",
    "¿Helicóptero o jet? Comenta y tu coche entra en el garaje, porque...",
]

PINK, CYAN, GOLD, LIME = "#ff4fd8", "#4df3ff", "#ffd60a", "#80ffdb"
FONT = 'font-family="DejaVu Sans" font-weight="bold"'
PILOT = dict(skin="brown", hair="buzz", haircol="#1b1b1b", shirt="#ff8c42", pants="#22223b")
DEFS = (
    '<defs>'
    '<linearGradient id="h49body" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ff5d8f"/>'
    '<stop offset=".55" stop-color="#d62859"/><stop offset="1" stop-color="#7a0f33"/></linearGradient>'
    '<linearGradient id="h49glass" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#e0fbff"/>'
    '<stop offset=".5" stop-color="#4dc9e6"/><stop offset="1" stop-color="#14537a"/></linearGradient>'
    '<linearGradient id="h49sea" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1fb5c9"/>'
    '<stop offset="1" stop-color="#0b4f6c"/></linearGradient>'
    '<linearGradient id="h49wood" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#c58b52"/>'
    '<stop offset="1" stop-color="#6b4423"/></linearGradient>'
    '<radialGradient id="h49sh"><stop offset="0" stop-color="#000" stop-opacity=".45"/>'
    '<stop offset="1" stop-color="#000" stop-opacity="0"/></radialGradient>'
    '</defs>')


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
            f'<rect x="{-w / 2 + 8}" y="-52" width="{w}" height="128" rx="64" fill="#000" opacity=".35"/>'
            f'<rect x="{-w / 2}" y="-64" width="{w}" height="128" rx="64" fill="{fill}" stroke="#111" stroke-width="8"/>'
            f'<rect x="{-w / 2 + 30}" y="-50" width="{w - 60}" height="30" rx="15" fill="#fff" opacity=".25"/>'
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


def heli(x, y, s, t, rot=0.0, shadow=True):
    """Helicóptero genérico de dibujos, morro a la derecha (sin marca). Rotor en movimiento."""
    blade = 560 * abs(math.cos(t * 22))
    o = ""
    if shadow:
        o += f'<ellipse cx="{x}" cy="{y + 250 * s}" rx="{380 * s:.0f}" ry="{40 * s:.0f}" fill="url(#h49sh)"/>'
    body = (
        # cola
        '<path d="M-180 -20 L-620 -60 L-620 -10 L-180 40 Z" fill="url(#h49body)"/>'
        '<path d="M-640 -150 L-560 -150 L-590 -10 L-650 -10 Z" fill="url(#h49body)"/>'
        '<circle cx="-600" cy="-70" r="46" fill="#adb5bd" opacity=".85"/>'
        # cabina
        '<path d="M-260 0 Q-260 -170 -40 -180 L120 -180 Q330 -170 350 20 Q340 120 140 130 L-160 130 Q-260 120 -260 0 Z" '
        'fill="url(#h49body)"/>'
        '<path d="M80 -160 Q300 -150 325 20 L80 20 Z" fill="url(#h49glass)"/>'
        '<path d="M110 -140 Q200 -130 240 -70" stroke="#fff" stroke-width="14" fill="none" opacity=".7" stroke-linecap="round"/>'
        '<rect x="-150" y="-120" width="180" height="110" rx="20" fill="url(#h49glass)"/>'
        f'<rect x="-250" y="50" width="590" height="22" fill="{GOLD}"/>'
        # remaches y puerta
        + ''.join(f'<circle cx="{-220 + i * 60}" cy="100" r="6" fill="#4a0a20"/>' for i in range(9))
        + '<path d="M-160 -130 L-160 120" stroke="#4a0a20" stroke-width="5"/>'
        # patines
        '<path d="M-150 130 L-180 230 M150 130 L180 230" stroke="#343a40" stroke-width="16"/>'
        '<rect x="-300" y="222" width="560" height="22" rx="11" fill="#495057"/>'
        # mástil del rotor
        '<rect x="-30" y="-230" width="60" height="55" rx="10" fill="#343a40"/>'
        '<path d="M-200 -170 Q-40 -200 120 -175" stroke="#fff" stroke-width="12" opacity=".35" fill="none" stroke-linecap="round"/>'
    )
    o += f'<g transform="translate({x},{y}) rotate({rot:.1f}) scale({s:.2f})">' + toon(body)
    o += (f'<rect x="{-blade:.0f}" y="-245" width="{2 * blade:.0f}" height="20" rx="10" fill="#212529" opacity=".85"/>'
          f'<ellipse cx="0" cy="-235" rx="560" ry="26" fill="#fff" opacity=".12"/>'
          f'<rect x="-612" y="{-70 - 70 * abs(math.sin(t * 25)):.0f}" width="24" height="{140 * abs(math.sin(t * 25)):.0f}" '
          f'fill="#212529"/></g>')
    return o


def sea(y=1450, t=0.0):
    o = f'<rect x="0" y="{y}" width="1080" height="{1920 - y}" fill="url(#h49sea)"/>'
    for i in range(8):
        wx = (i * 170 + t * 60) % 1200 - 60
        o += f'<path d="M{wx:.0f} {y + 60 + (i % 3) * 120} q30 -16 60 0 t60 0" stroke="#fff" stroke-width="6" fill="none" opacity=".5"/>'
    return o


def dock(y=1520, x0=-40, x1=1120):
    o = f'<rect x="{x0}" y="{y}" width="{x1 - x0}" height="60" fill="url(#h49wood)"/>'
    o += ''.join(f'<rect x="{x}" y="{y}" width="8" height="60" fill="#4a2e14"/>' for x in range(x0 + 60, x1, 90))
    o += ''.join(f'<rect x="{x}" y="{y + 60}" width="34" height="200" fill="#5a3a1c"/>' for x in range(x0 + 40, x1, 220))
    o += f'<rect x="{x0}" y="{y}" width="{x1 - x0}" height="10" fill="#fff" opacity=".25"/>'
    return o


def palms(t, xs=(70, 1010), y=1460):
    o = ""
    for i, x in enumerate(xs):
        sw = 6 * math.sin(t * 2 + i)
        o += (f'<g transform="translate({x},{y}) rotate({sw:.1f})">'
              f'<path d="M-14 0 Q-30 -300 10 -560 L30 -560 Q0 -300 18 0 Z" fill="#7f5539"/>'
              + ''.join(f'<path d="M20 -560 Q{120 * math.cos(a):.0f} {-640 + 60 * math.sin(a):.0f} {220 * math.cos(a):.0f} '
                        f'{-520 + 80 * abs(math.sin(a)):.0f}" stroke="#2d6a4f" stroke-width="34" fill="none" stroke-linecap="round"/>'
                        for a in (0.2, 1.2, 2.0, 2.9, 3.6))
              + '</g>')
    return o


def gate(x, y, s, open_k=1.0):
    """Verja abierta del muelle."""
    ang = -70 * open_k
    bars = ''.join(f'<rect x="{i * 40}" y="-220" width="12" height="220" fill="#adb5bd"/>' for i in range(6))
    return (f'<g transform="translate({x},{y}) scale({s:.2f})">'
            f'<rect x="-30" y="-260" width="30" height="260" fill="#6c757d"/>'
            f'<g transform="skewY({ang * 0.3:.1f}) scale({max(0.25, 1 - 0.7 * open_k):.2f},1)">'
            f'{bars}<rect x="0" y="-220" width="220" height="14" fill="#adb5bd"/><rect x="0" y="-20" width="220" height="14" fill="#adb5bd"/></g></g>')


def road_map(x, y, s, t):
    """Mini mapa inventado: casa -> flecha al suroeste -> helicóptero."""
    k = ease(t / 1.2)
    return (f'<g transform="translate({x},{y}) scale({s:.2f})">'
            f'<rect x="-420" y="-330" width="840" height="660" rx="40" fill="#e9f5db" stroke="#111" stroke-width="10"/>'
            f'<path d="M-420 120 Q-100 60 0 200 T420 260 L420 330 L-420 330 Z" fill="#48cae4" opacity=".8"/>'
            f'<path d="M260 -200 Q100 -60 -40 40 Q-140 110 -250 170" stroke="#6c757d" stroke-width="40" fill="none" '
            f'stroke-linecap="round"/>'
            f'<path d="M260 -200 Q100 -60 -40 40 Q-140 110 -250 170" stroke="{GOLD}" stroke-width="14" fill="none" '
            f'stroke-dasharray="900" stroke-dashoffset="{900 * (1 - k):.0f}" stroke-linecap="round"/>'
            + toon(f'<g transform="translate(260,-230)"><rect x="-60" y="-40" width="120" height="90" fill="#fff"/>'
                   f'<path d="M-80 -40 L0 -110 L80 -40 Z" fill="#e76f51"/><rect x="-18" y="10" width="36" height="40" fill="#6d4c41"/></g>')
            + f'<text x="260" y="-60" {FONT} font-size="40" text-anchor="middle" fill="#111">CASA</text>'
            f'<text x="-40" y="-260" {FONT} font-size="52" text-anchor="middle" fill="#d00000">SUROESTE ↙</text>'
            f'<g transform="translate(-250,170) scale(.18)">' + heli(0, 0, 1.0, t, shadow=False) + '</g></g>')


def no_save(x, y, s):
    if s <= 0:
        return ""
    return (f'<g transform="translate({x},{y}) scale({s:.2f})">'
            + toon('<rect x="-230" y="-150" width="460" height="300" rx="30" fill="#343a40"/>'
                   '<rect x="-200" y="-100" width="400" height="230" fill="#212529"/>'
                   + ''.join(f'<rect x="-200" y="{-100 + i * 40}" width="400" height="8" fill="#495057"/>' for i in range(6)))
            + f'<text y="-170" {FONT} font-size="54" text-anchor="middle" fill="#fff" stroke="#111" stroke-width="5" '
            f'paint-order="stroke">GARAJE</text>'
            f'<path d="M-170 -120 L170 140 M170 -120 L-170 140" stroke="#d00000" stroke-width="30" stroke-linecap="round"/></g>')


def hook_image(t, a, talk=True):
    o = DEFS + sea(1450, t) + palms(t)
    o += heli(560 + 10 * math.sin(t * 3), 1070 + 22 * math.sin(t * 4), 0.82, t, rot=-4 + 2 * math.sin(t * 2))
    o += dock(1560)
    o += badge(540, 1420, 0.95 + 0.04 * math.sin(t * 5), "¡GRATIS!", fill=GOLD, fs=96, rot=-4)
    o += person(150, 1760, 0.42, face="shock", mouth=m(a) if talk else None, **PILOT)
    return o


def s0(t, a, W, D):  # gancho: helicóptero en grande desde el fotograma 0
    o = hook_image(t, a)
    o += badge(540, 790, ease(t / 0.3), "CAPÍTULO 1", fill=LIME, fs=64, rot=3)
    return o


def s1(t, a, W, D):  # casa de Jason en Key Lento -> suroeste -> Southwind
    ts = wa(W, ["Sauzuind", "suroeste"], D * 0.7)
    o = DEFS + road_map(540, 1060, 1.05, t)
    if t >= ts:
        o += badge(540, 1700, ease((t - ts) / 0.3), "SOUTHWIND", fill=PINK, ink="#fff", fs=72, rot=-3)
    o += badge(540, 1500, ease(t / 0.35), "DESDE KEY LENTO", fill=GOLD, fs=56, rot=2)
    o += person(900, 1760, 0.4, face="smile", mouth=m(a), **PILOT)
    return o


def s2(t, a, W, D):  # aparcamiento del astillero; verja abierta; Maverick en el muelle
    tm = wa(W, ["Máverik", "espera"], D * 0.7)
    o = DEFS + sea(1350, t)
    o += dock(1440)
    o += heli(640, 1110, 0.62 + 0.12 * ease((t - tm) / 0.4), t, rot=0)
    o += gate(200, 1450, 1.2, open_k=ease(t / 0.8))
    o += palms(t, xs=(1020,), y=1380)
    o += badge(540, 770, ease(t / 0.35), "MUELLE · VERJA ABIERTA", fill=LIME, fs=50, rot=-2)
    if t >= tm:
        o += badge(540, 1660, ease((t - tm) / 0.3), "MAVERICK", fill=GOLD, fs=72, rot=3)
    return o


def s3(t, a, W, D):  # no se guarda en el garaje; cruzas el mapa volando
    tf = wa(W, ["cruzas", "volando"], D * 0.5)
    o = DEFS
    if t < tf:
        o += no_save(540, 1050, ease(t / 0.35))
        o += badge(540, 1420, ease((t - 0.3) / 0.3), "NO SE GUARDA", fill="#fff", ink="#d00000", fs=64, rot=-3)
    else:
        k = (t - tf) / max(0.1, D - tf)
        o += sea(1500, t)
        o += heli(420 + 400 * k, 1150 - 80 * k, 0.72, t, rot=-8)
        o += badge(540, 770, ease((t - tf) / 0.3), "¡VUELA DESDE EL PRINCIPIO!", fill=GOLD, fs=48, rot=2)
    return o


def s4(t, a, W, D):  # pregunta + cierre del garaje; bucle: termina en la imagen del gancho
    tc = wa(W, ["Comenta", "comenta"], D * 0.3)
    o = hook_image(t, a, talk=True)
    if t < tc:
        o += badge(540, 1690, ease(t / 0.3), "¿HELICÓPTERO O JET?", fill=PINK, ink="#fff", fs=56, rot=3 * math.sin(t * 2))
    elif t < D - 0.35:
        o += garage_bar(t, tc, y=1350)
    return o


SKY = ('<defs><linearGradient id="h49sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0077b6"/>'
       '<stop offset="1" stop-color="#90e0ef"/></linearGradient></defs><rect width="1080" height="1920" fill="url(#h49sky)"/>')
NIGHT = '<rect width="1080" height="1920" fill="#14213d"/>'
SCENES = [
    dict(bg=bg_beach_sunset(), fn=s0, big="GRATIS", h="Helicóptero en GTA 6"),
    dict(bg=NIGHT, fn=s1, h="Casa de Jason → suroeste", sub="hasta Southwind"),
    dict(bg=SKY, fn=s2, h="El muelle del astillero", sub="detrás de la verja abierta"),
    dict(bg=SKY, fn=s3, h="No se guarda", sub="pero vuelas desde el capítulo 1"),
    dict(bg=bg_beach_sunset(), fn=s4, big="GRATIS", h="Helicóptero en GTA 6"),
]

META = dict(
    title="GTA 6: helicóptero gratis en el capítulo 1",
    thumb="#49 VUELA YA",
    description="En GTA 6 puedes volar desde el capítulo 1 sin pagar nada: en cuanto se abre el mundo libre, sal de la "
                "casa de Jason en Key Lento y conduce hacia el suroeste por la Route 1 hasta Southwind. En el muelle, "
                "junto al aparcamiento del astillero y detrás de una verja abierta, hay un helicóptero Maverick "
                "aparcado. Ojo: los helicópteros no se pueden guardar en el garaje. Lo recogen las guías de PC Gamer "
                "y GameSpot. Sin glitches ni trampas. Arte propio, sin capturas ni logotipos.\n\n"
                "Y comenta: tu coche entra en El Garaje de Leonida, el garaje que construimos entre todos.\n"
                "#shorts #gta6 #gtavi #helicoptero #gta6trucos",
    tags=["GTA 6", "GTA VI", "helicóptero GTA 6", "GTA 6 helicóptero gratis", "Maverick GTA 6", "Southwind",
          "GTA 6 trucos", "GTA 6 guía", "El Garaje de Leonida"],
    made_for_kids=False,
    pinned="¿Ya has volado en Leonida? Dinos adónde fuiste primero. Esta noche, el #50. Y comenta: tu coche entra en el garaje",
    related="Truco #47: GTA 6: así consigues un jet privado (0047-jet-privado-gratis)",
)

facts = [
    ("El primer helicóptero, un Buckingham Maverick, está aparcado en un muelle de Southwind, al suroeste de la casa de "
     "Jason en Key Lento (Route 1); disponible en cuanto se abre el mundo libre del capítulo 1",
     "PC Gamer ('GTA 6: Where to find your first plane and helicopter right away'); GameSpot ('How To Get A "
     "Helicopter In GTA 6'); también Vice, AlcastHQ, games.gg",
     "consultado 2026-12-31 por resúmenes de búsqueda (pcgamer.com y gamespot.com no accesibles)"),
    ("Desde la entrada del aparcamiento del astillero, al este, en un muelle tras una verja abierta (PC Gamer); "
     "GameSpot lo sitúa en el muelle de MHH Marque Hoppers, en la misma zona",
     "PC Gamer; GameSpot", "consultado 2026-12-31"),
    ("Los helicópteros no se pueden quedar para siempre: no se guardan en el refugio ni te los traen",
     "GameSpot ('How To Get A Helicopter In GTA 6')", "consultado 2026-12-31; solo un medio de la lista"),
    ("Fuera de la voz: no da estrellas, reaparece si no está, 2,5 millas desde la casa", "guías menores", "no usado"),
]
