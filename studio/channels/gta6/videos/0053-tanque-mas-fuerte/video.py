"""TRUCO #53 — GTA 6: el vehículo más fuerte (tanque Rhino) y dónde está. ÚTIL (§13), guías de medios.

Hecho (consultado 02/01/2027 por resúmenes de búsqueda; gamespot.com y gamesradar.com no accesibles desde el entorno):
  - El Hauners Rhino (tanque) solo está en la base militar de Mile Zero Air Station, en los Cayos de Leonida, al
    suroeste del mapa (al oeste de Key Lento / Southwind). GameSpot, "How To Get A Tank In GTA 6" ("the only location
    where you can get in and drive a Hauners Rhino tank... as far as we've been able to tell"); GamesRadar, "How to get
    a Rhino tank in GTA 6 and become virtually indestructible". También VGC (guía del trofeo) y PC Gamer (cómo entrar
    en la base).
  - Entrar en la base / que te vean da nivel de búsqueda (estrellas): GameSpot, GamesRadar, VGC (difieren en cuántas).
  - Subirte al Rhino desbloquea el trofeo/logro oculto "Challenging Tank": GamesRadar y VGC.
  - No se puede guardar en un garaje ni registrar como vehículo personal: VGC (y GamesRadar según resumen).
DUDOSO / fuera de la voz: cuántas estrellas (2 o 5: difiere); ruta en barco por la playa del noroeste con los dos
protagonistas (una guía, atribución no clara); eliminar guardias (violencia: fuera, CANAL.md "no recrear violencia");
el búnker secreto con otro tanque (solo guías menores); el truco de Rhino tras "All Survival Challenges" (código
desconocido).

Ganchos (CRECIMIENTO.md §1, §11, §13):
  1. "Ge te a seis: el vehículo más fuerte y dónde está."      <- ELEGIDO (lo MÁS + útil + promesa clara)
  2. "En Ge te a seis hay un tanque, y solo en un sitio."      (menos búsqueda)
  3. "Nadie te dice esto del tanque de Ge te a seis."           (vago)
Bucle: la última frase acaba en "porque..." y vuelve al gancho; la escena final es la imagen del gancho.
Cierre: barra de El Garaje de Leonida SUBS/50.

Arte propio: tanque genérico sin insignias, valla y torre genéricas, personaje genérico; sin logotipos ni capturas;
nada de disparos.
"""
import math
from art import person, toon, bg_neon_city, bg_beach_sunset
from core import ease, wt

TAG = "TRUCO #53"
SUBS, GOAL = 33, 50

LINES = [
    # Fonética: "Ge te a seis" = GTA 6; "Rocstar"; "Ráino" = Rhino; "Mail Sírou" = Mile Zero.
    "Ge te a seis: el vehículo más fuerte y dónde está.",
    "Es el tanque Ráino, y el único sitio donde lo hay es la base militar de Mail Sírou, al suroeste del mapa.",
    "Entra sin que te vean, porque si te pillan, te llueven las estrellas.",
    "Al subirte ganas un trofeo oculto, pero ojo: no se puede guardar en el garaje.",
    "¿Qué vehículo te llevas tú? Comenta y tu coche entra en el garaje, porque...",
]

PINK, CYAN, GOLD, LIME = "#ff4fd8", "#4df3ff", "#ffd60a", "#80ffdb"
FONT = 'font-family="DejaVu Sans" font-weight="bold"'
FAN = dict(skin="tan", hair="curly", haircol="#3d2314", shirt="#ff7b00", pants="#1d3557")
DEFS = (
    '<defs>'
    '<linearGradient id="t53body" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#a7c957"/>'
    '<stop offset=".6" stop-color="#6a994e"/><stop offset="1" stop-color="#386641"/></linearGradient>'
    '<linearGradient id="t53tur" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#b5d36b"/>'
    '<stop offset="1" stop-color="#4f772d"/></linearGradient>'
    '<linearGradient id="t53track" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#495057"/>'
    '<stop offset="1" stop-color="#1b1b1b"/></linearGradient>'
    '<linearGradient id="t53gold" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff3b0"/>'
    '<stop offset=".5" stop-color="#ffd60a"/><stop offset="1" stop-color="#c9a227"/></linearGradient>'
    '<linearGradient id="t53sand" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e9c46a"/>'
    '<stop offset="1" stop-color="#bc8a3a"/></linearGradient>'
    '<radialGradient id="t53sh"><stop offset="0" stop-color="#000" stop-opacity=".55"/>'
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


def tank(x, y, s, t, aim=0.0):
    """Tanque genérico (sin insignias): orugas con ruedas que giran, casco con degradado, torreta, cañón, remaches."""
    rot = (t * 240) % 360
    wheels = ''.join(
        f'<g transform="translate({wx},60) rotate({rot:.0f})"><circle r="38" fill="#343a40" stroke="#111" stroke-width="5"/>'
        f'<circle r="14" fill="#adb5bd"/><rect x="-4" y="-34" width="8" height="20" fill="#6c757d"/></g>'
        for wx in (-250, -150, -50, 50, 150, 250))
    links = ''.join(f'<rect x="{lx}" y="100" width="22" height="12" rx="3" fill="#6c757d"/>'
                    for lx in range(-300, 300, 38))
    rivets = ''.join(f'<circle cx="{rx_}" cy="-18" r="7" fill="#2d4a22"/><circle cx="{rx_ - 2}" cy="-20" r="3" fill="#dde5b6"/>'
                     for rx_ in range(-250, 290, 70))
    body = (
        f'<rect x="-330" y="10" width="660" height="110" rx="55" fill="url(#t53track)"/>' + links + wheels +
        f'<path d="M-360 10 L-300 -60 L300 -60 L370 10 Z" fill="url(#t53body)"/>'
        f'<rect x="-300" y="-60" width="600" height="16" fill="#dde5b6" opacity=".5"/>' + rivets +
        f'<g transform="translate(30,-60) rotate({aim:.1f})">'
        f'<rect x="120" y="-78" width="330" height="40" rx="14" fill="url(#t53tur)"/>'
        f'<rect x="430" y="-84" width="48" height="52" rx="10" fill="#4f772d"/>'
        f'<rect x="130" y="-74" width="300" height="10" rx="5" fill="#fff" opacity=".35"/></g>'
        f'<path d="M-140 -60 Q-130 -170 30 -175 Q200 -170 210 -60 Z" fill="url(#t53tur)"/>'
        f'<path d="M-100 -120 Q-60 -160 40 -160" stroke="#fff" stroke-width="12" fill="none" opacity=".4" stroke-linecap="round"/>'
        f'<rect x="-50" y="-210" width="110" height="42" rx="18" fill="#4f772d"/>'
        f'<circle cx="-110" cy="-90" r="12" fill="#2d4a22"/><circle cx="170" cy="-90" r="12" fill="#2d4a22"/>')
    return (f'<ellipse cx="{x}" cy="{y + 130 * s:.0f}" rx="{420 * s:.0f}" ry="{50 * s:.0f}" fill="url(#t53sh)"/>'
            f'<g transform="translate({x},{y}) scale({s:.2f})">' + toon(body, ow=6) + '</g>')


def dust(x, y, t, n=7):
    o = ""
    for i in range(n):
        p = (t * 0.9 + i / n) % 1
        o += (f'<circle cx="{x - 60 - p * 260:.0f}" cy="{y - p * 90 + 12 * math.sin(i):.0f}" r="{20 + p * 50:.0f}" '
              f'fill="#e9d8a6" opacity="{0.6 * (1 - p):.2f}"/>')
    return o


def fence(y, t, front=False):
    """Valla de base militar genérica (primer plano si front)."""
    op = 1 if front else .55
    o = f'<g opacity="{op}">'
    for px in range(-40, 1120, 160):
        o += f'<rect x="{px}" y="{y - 260}" width="18" height="280" fill="#6c757d"/>'
    for k in range(0, 1160, 40):
        o += f'<line x1="{k - 40}" y1="{y - 240}" x2="{k + 100}" y2="{y}" stroke="#adb5bd" stroke-width="3" opacity=".6"/>'
    o += ''.join(f'<path d="M{k} {y - 262} l12 -14 l12 14" stroke="#ced4da" stroke-width="3" fill="none"/>'
                 for k in range(-40, 1120, 30))
    return o + '</g>'


def tower(x, y, t):
    beam = 18 * math.sin(t * 1.5)
    return (f'<path d="M{x} {y - 380} L{x - 600} {y - 120 + beam:.0f} L{x - 600} {y + 40 + beam:.0f} Z" fill="#fff3b0" opacity=".18"/>'
            + toon(f'<rect x="{x - 50}" y="{y - 300}" width="20" height="300" fill="#495057"/>'
                   f'<rect x="{x + 30}" y="{y - 300}" width="20" height="300" fill="#495057"/>'
                   f'<rect x="{x - 80}" y="{y - 420}" width="160" height="120" rx="12" fill="#6c757d"/>'
                   f'<rect x="{x - 60}" y="{y - 400}" width="120" height="50" fill="#1b263b"/>'
                   f'<circle cx="{x}" cy="{y - 375}" r="14" fill="{GOLD}"/>'))


def trophy_cup(x, y, s, t):
    if s <= 0:
        return ""
    sp = 10 * math.sin(t * 3)
    rays = ''.join(f'<line x1="0" y1="-120" x2="{260 * math.cos(a + t):.0f}" y2="{-120 + 260 * math.sin(a + t):.0f}" '
                   f'stroke="{GOLD}" stroke-width="14" opacity=".35" stroke-linecap="round"/>'
                   for a in [i * math.pi / 6 for i in range(12)])
    cup = (f'<path d="M-110 -240 L110 -240 Q100 -60 0 -40 Q-100 -60 -110 -240 Z" fill="url(#t53gold)"/>'
           f'<path d="M-110 -210 Q-190 -200 -160 -130 Q-140 -100 -90 -110" stroke="#c9a227" stroke-width="22" fill="none"/>'
           f'<path d="M110 -210 Q190 -200 160 -130 Q140 -100 90 -110" stroke="#c9a227" stroke-width="22" fill="none"/>'
           f'<rect x="-22" y="-45" width="44" height="60" fill="#c9a227"/>'
           f'<rect x="-90" y="10" width="180" height="50" rx="10" fill="#6a040f"/>'
           f'<path d="M-70 -220 Q-60 -120 -20 -80" stroke="#fff" stroke-width="16" fill="none" opacity=".5" stroke-linecap="round"/>'
           f'<text y="-130" {FONT} font-size="60" text-anchor="middle" fill="#6a040f">?</text>')
    return f'<g transform="translate({x},{y + sp:.0f}) scale({s:.2f})">{rays}' + toon(cup) + '</g>'


def stars(x, y, t, n, s=1.0):
    o = ""
    for i in range(n):
        fy = y + ((t * 380 + i * 170) % 700)
        o += (f'<g transform="translate({x + (i - n / 2) * 150:.0f},{fy:.0f}) rotate({t * 90 + i * 40:.0f}) scale({s})">'
              + toon('<path d="M0 -60 L18 -18 L62 -18 L26 8 L40 52 L0 26 L-40 52 L-26 8 L-62 -18 L-18 -18 Z" fill="#ffd60a"/>')
              + '</g>')
    return o


def hook_image(t, a, talk=True):
    o = DEFS + fence(1380, t)
    o += dust(140, 1560, t)
    o += tank(560, 1480, 1.0 + 0.01 * math.sin(t * 6), t, aim=-4 + 3 * math.sin(t * 1.3))
    o += badge(540, 1010, 0.95 + 0.04 * math.sin(t * 5), "¿DÓNDE ESTÁ?", fill=GOLD, fs=80, rot=-4)
    o += person(900, 1780, 0.36, face="shock", mouth=m(a) if talk else None, **FAN)
    return o


def s0(t, a, W, D):
    return hook_image(t, a)


def s1(t, a, W, D):  # Rhino + único sitio: base de Mile Zero, suroeste del mapa
    tm = wa(W, ["base", "militar", "suroeste"], D * 0.45)
    o = DEFS
    if t < tm:
        o += fence(1380, t) + tank(540, 1480, 1.05, t)
        o += badge(540, 1060, ease(t / 0.3), "TANQUE RHINO", fill=LIME, fs=78, rot=-3)
    else:
        k = ease((t - tm) / 0.4)
        # mapa genérico: costa, cayos y pin en el suroeste
        mp = (f'<rect x="120" y="560" width="840" height="900" rx="40" fill="#48cae4"/>'
              f'<path d="M420 600 Q700 620 860 700 Q900 1000 820 1250 Q700 1330 600 1200 Q520 1000 450 900 Q380 760 420 600 Z" fill="#95d5b2"/>'
              f'<path d="M480 640 Q640 660 760 720" stroke="#fff" stroke-width="8" fill="none" opacity=".5"/>'
              + ''.join(f'<ellipse cx="{cx}" cy="{cy}" rx="{r}" ry="{r * .5:.0f}" fill="#95d5b2"/>'
                        for cx, cy, r in ((520, 1300, 40), (430, 1340, 34), (330, 1370, 36), (230, 1390, 44)))
              + '<path d="M200 1400 q30 -20 60 0" stroke="#2d6a4f" stroke-width="6" fill="none"/>')
        pin = (f'<g transform="translate(230,{1330 - 20 * abs(math.sin(t * 5)):.0f})">'
               + toon('<path d="M0 0 C-50 -60 -50 -120 0 -120 C50 -120 50 -60 0 0 Z" fill="#e63946"/>'
                      '<circle cx="0" cy="-80" r="18" fill="#fff"/>') + '</g>')
        o += f'<g opacity="{k:.2f}">' + toon(mp) + pin + '</g>'
        o += badge(560, 1620, k, "BASE MILE ZERO", fill=GOLD, fs=66, rot=2)
        o += badge(640, 470, k, "SOLO AQUÍ", fill=PINK, ink="#fff", fs=60, rot=-3)
    return o


def s2(t, a, W, D):  # entra sin que te vean; si te pillan, estrellas
    tp = wa(W, ["pillan", "estrellas"], D * 0.5)
    o = DEFS + tower(880, 1400, t) + fence(1400, t)
    o += person(380, 1620, 0.62, face="smile" if t < tp else "shock", mouth=m(a), pose="stand",
                hands=((-120, 60), (120, 60)), tilt=-8 + 3 * math.sin(t * 4), **FAN)
    if t < tp:
        o += badge(540, 900, ease(t / 0.3), "SIN QUE TE VEAN", fill=LIME, fs=64, rot=-3)
    else:
        o += stars(540, 500, t - tp, 5, s=1.3)
        o += badge(540, 900, ease((t - tp) / 0.3), "¡ESTRELLAS!", fill=GOLD, fs=80, rot=3)
    o += fence(1960, t, front=True)
    return o


def s3(t, a, W, D):  # trofeo oculto, pero no se guarda en el garaje
    tg = wa(W, ["garaje", "ojo"], D * 0.5)
    o = DEFS
    if t < tg:
        o += tank(540, 1560, 0.8, t)
        o += trophy_cup(540, 1180, ease(t / 0.4), t)
        o += badge(540, 720, ease(t / 0.3), "¡LOGRO!", fill=GOLD, fs=72, rot=-3)
    else:
        k = ease((t - tg) / 0.35)
        door = (f'<rect x="170" y="700" width="740" height="700" rx="20" fill="#495057"/>'
                + ''.join(f'<rect x="200" y="{730 + i * 85}" width="680" height="62" rx="8" fill="#6c757d"/>'
                          f'<rect x="200" y="{730 + i * 85}" width="680" height="10" fill="#fff" opacity=".25"/>' for i in range(8)))
        o += toon(door) + tank(540, 1560, 0.8, t)
        o += (f'<g transform="translate(540,1050) scale({k:.2f}) rotate({8 * math.sin(t * 6):.1f})">'
              f'<line x1="-260" y1="-260" x2="260" y2="260" stroke="#e63946" stroke-width="60" stroke-linecap="round"/>'
              f'<line x1="260" y1="-260" x2="-260" y2="260" stroke="#e63946" stroke-width="60" stroke-linecap="round"/></g>')
        o += badge(540, 640, k, "NO CABE EN EL GARAJE", fill=PINK, ink="#fff", fs=58, rot=2)
    return o


def s4(t, a, W, D):
    tc = wa(W, ["Comenta", "comenta"], D * 0.3)
    o = hook_image(t, a, talk=True)
    if t < tc:
        o += badge(540, 1160, ease(t / 0.3), "¿CUÁL TE LLEVAS?", fill=PINK, ink="#fff", fs=64, rot=3 * math.sin(t * 2))
    elif t < D - 0.35:
        o += garage_bar(t, tc, y=1350)
    return o


NIGHT = ('<defs><linearGradient id="t53bg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0b2545"/>'
         '<stop offset="1" stop-color="#13315c"/></linearGradient></defs><rect width="1080" height="1920" fill="url(#t53bg)"/>'
         '<rect y="1400" width="1080" height="520" fill="#3a5a40"/>')
SCENES = [
    dict(bg=bg_beach_sunset(), fn=s0, big="TANQUE", h="El más fuerte", sub="GTA 6 · dónde está"),
    dict(bg=bg_beach_sunset(), fn=s1, h="Tanque Rhino", sub="Solo en la base de Mile Zero"),
    dict(bg=NIGHT, fn=s2, h="Que no te vean", sub="o llegan las estrellas"),
    dict(bg=NIGHT, fn=s3, h="Trofeo oculto", sub="pero no se guarda en el garaje"),
    dict(bg=bg_beach_sunset(), fn=s4, big="TANQUE", h="El más fuerte", sub="GTA 6 · dónde está"),
]

META = dict(
    title="GTA 6: el vehículo más fuerte y dónde está",
    thumb="#53 INDESTRUCTIBLE",
    description="¿Cuál es el vehículo más fuerte de GTA 6 y dónde se consigue? El tanque Rhino, y según las guías "
                "de GameSpot y GamesRadar el único sitio donde hay es la base militar de Mile Zero Air Station, en los "
                "Cayos, al suroeste del mapa. Si te ven entrar, llegan las estrellas; subirte desbloquea el trofeo "
                "oculto \"Challenging Tank\", pero no se puede guardar en el garaje (VGC). Sin glitches. Guía a partir "
                "de medios especializados; arte propio, sin capturas ni logotipos.\n\n"
                "Y comenta: tu coche entra en El Garaje de Leonida, el garaje que construimos entre todos.\n"
                "#shorts #gta6 #gtavi #vicecity #leonida",
    tags=["GTA 6", "GTA VI", "GTA 6 tanque", "GTA 6 Rhino", "GTA 6 trucos", "GTA 6 guía", "Mile Zero",
          "GTA 6 trofeos", "Leonida", "El Garaje de Leonida"],
    made_for_kids=False,
    pinned="¿Qué vehículo te llevarías tú? Esta noche, el #54. Comenta: tu coche entra en el garaje",
    related="Truco #43: GTA 6: el coche más rápido es gratis (0043-coche-mas-rapido-gratis)",
)

facts = [
    ("El tanque Hauners Rhino solo está en la base militar de Mile Zero Air Station (Cayos, suroeste del mapa)",
     "GameSpot ('How To Get A Tank In GTA 6': 'the only location... as far as we've been able to tell'); GamesRadar "
     "('How to get a Rhino tank in GTA 6 and become virtually indestructible'); también VGC y PC Gamer (base militar)",
     "consultado 2027-01-02 por resúmenes de búsqueda (webs no accesibles desde el entorno)"),
    ("Si te ven entrar en la base, nivel de búsqueda (estrellas)", "GameSpot, GamesRadar, VGC (difieren en cuántas)",
     "consultado 2027-01-02"),
    ("Subirte al Rhino desbloquea el trofeo/logro oculto 'Challenging Tank'", "GamesRadar; VGC (guía del trofeo)",
     "consultado 2027-01-02"),
    ("No se puede guardar en un garaje ni registrar como vehículo personal", "VGC (GamesRadar según resumen: dudoso)",
     "consultado 2027-01-02"),
    ("Fuera de la voz: ruta en barco con los dos protagonistas, eliminar guardias (violencia), búnker secreto, truco "
     "tras 'All Survival Challenges'", "guías varias", "no usado"),
]
