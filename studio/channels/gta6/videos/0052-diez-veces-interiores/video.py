"""DATO #52 — GTA 6: 10 veces más interiores que GTA 5 (comparación con GTA 5, cifra OFICIAL de Rockstar).

Hecho (consultado 01/01/2027 por resúmenes de búsqueda; pcgamer.com, gamesradar.com y gamespot.com no accesibles
desde el entorno):
  - Aaron Garbut, codirector de estudio de Rockstar North, a la revista Edge: GTA 6 tiene "an order of magnitude more
    interiors" (un orden de magnitud = unas diez veces) que los juegos anteriores de Rockstar, GTA 5 incluido.
    PC Gamer, "GTA 6's map is almost as big as Rockstar's last 3 games combined, contains 'an order of magnitude more
    interiors'"; GamesRadar, "GTA 6 lead channels the spirit of Skyrim-era Todd Howard..."; GameSpot (Edge: más que
    cualquier juego anterior de Rockstar). También Shacknews.
  - Garbut en Edge: "Every back alley is as densely detailed and interesting as the others"; las casas de los
    desconocidos no están vacías (Edge vía PC Gamer / GamesRadar).
DUDOSO / fuera de la voz: "10 veces" es la traducción de "order of magnitude" (no es una cifra exacta); recuentos de
la comunidad (700+, 1.563 interiores, x14-15: TweakTown, no oficial); interiores de GTA 5 (80-100, sin fuente oficial);
"cientos de interiores" (Rockstar vía Bloomberg, no en dos medios de la lista con seguridad).

Ganchos (CRECIMIENTO.md §1, §11):
  1. "Ge te a seis: diez veces más interiores que Ge te a cinco."  <- ELEGIDO (cifra + comparación que todos entienden)
  2. "En Ge te a seis puedes entrar en casi todo."                  (exagera)
  3. "Rocstar lo confirma: Vice City tiene muchas más puertas."     (vago)
Bucle: la última frase acaba en "porque..." y vuelve al gancho; la escena final es la imagen del gancho.
Cierre: barra de El Garaje de Leonida SUBS/50.

Arte propio: edificios en corte genéricos, personaje genérico (no parecido a Garbut ni a los protagonistas); nada de
logotipos ni capturas.
"""
import math
from art import person, toon, bg_neon_city, bg_beach_sunset
from core import ease, wt

TAG = "DATO #52"
SUBS, GOAL = 33, 50

LINES = [
    # Fonética: "Ge te a seis" = GTA 6; "Ge te a cinco" = GTA 5; "Rocstar"; "Áron Gárbut".
    "Ge te a seis: diez veces más interiores que Ge te a cinco.",
    "Es oficial: Áron Gárbut, jefe de estudio de Rocstar, habla de un orden de magnitud más interiores.",
    "Y dice que cada callejón tiene tanto detalle como los demás, y que las casas de desconocidos no están vacías.",
    "Un orden de magnitud es, más o menos, multiplicar por diez.",
    "¿Qué edificio quieres ver por dentro? Comenta y tu coche aparca en el garaje, porque...",
]

PINK, CYAN, GOLD, LIME = "#ff4fd8", "#4df3ff", "#ffd60a", "#80ffdb"
FONT = 'font-family="DejaVu Sans" font-weight="bold"'
FAN = dict(skin="light", hair="curly", haircol="#6f4518", shirt="#06d6a0", pants="#22223b")
DEV = dict(skin="brown", hair="short", haircol="#111", shirt="#3a0ca3", pants="#343a40")
DEFS = (
    '<defs>'
    '<linearGradient id="i52wall" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ffafcc"/>'
    '<stop offset="1" stop-color="#c9184a"/></linearGradient>'
    '<linearGradient id="i52wall2" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#bde0fe"/>'
    '<stop offset="1" stop-color="#3a0ca3"/></linearGradient>'
    '<linearGradient id="i52room" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff3b0"/>'
    '<stop offset="1" stop-color="#e09f3e"/></linearGradient>'
    '<linearGradient id="i52dark" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#495057"/>'
    '<stop offset="1" stop-color="#212529"/></linearGradient>'
    '<radialGradient id="i52sh"><stop offset="0" stop-color="#000" stop-opacity=".5"/>'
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
            f'<text x="540" y="{y + 216}" {FONT} font-size="58" text-anchor="middle" fill="{GOLD}">APARCA EN EL GARAJE!</text></g>')


def room(x, y, w, h, t, i, lit=True):
    """Habitación en corte: suelo, ventana, lámpara y un mueble distinto según i."""
    if not lit:
        return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="url(#i52dark)"/>'
                f'<rect x="{x + w * .3:.0f}" y="{y + h * .2:.0f}" width="{w * .4:.0f}" height="{h * .6:.0f}" fill="#111" opacity=".5"/>')
    fl = 0.85 + 0.15 * math.sin(t * 4 + i)
    o = (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="url(#i52room)" opacity="{fl:.2f}"/>'
         f'<rect x="{x}" y="{y + h * .78:.0f}" width="{w}" height="{h * .22:.0f}" fill="#9c6644"/>'
         f'<rect x="{x}" y="{y + h * .78:.0f}" width="{w}" height="4" fill="#fff" opacity=".3"/>'
         f'<line x1="{x + w / 2:.0f}" y1="{y}" x2="{x + w / 2:.0f}" y2="{y + h * .2:.0f}" stroke="#333" stroke-width="3"/>'
         f'<circle cx="{x + w / 2:.0f}" cy="{y + h * .22:.0f}" r="{h * .06:.0f}" fill="#fff" opacity=".9"/>')
    k = i % 4
    if k == 0:  # sofá
        o += (f'<rect x="{x + w * .15:.0f}" y="{y + h * .55:.0f}" width="{w * .7:.0f}" height="{h * .25:.0f}" rx="10" fill="{CYAN}"/>'
              f'<rect x="{x + w * .15:.0f}" y="{y + h * .45:.0f}" width="{w * .7:.0f}" height="{h * .14:.0f}" rx="10" fill="#219ebc"/>')
    elif k == 1:  # tele
        o += (f'<rect x="{x + w * .25:.0f}" y="{y + h * .35:.0f}" width="{w * .5:.0f}" height="{h * .3:.0f}" rx="6" fill="#111"/>'
              f'<rect x="{x + w * .28:.0f}" y="{y + h * .38:.0f}" width="{w * .44:.0f}" height="{h * .24:.0f}" fill="{PINK}" '
              f'opacity="{0.6 + 0.4 * abs(math.sin(t * 7 + i)):.2f}"/>')
    elif k == 2:  # estantería
        o += ''.join(f'<rect x="{x + w * .2:.0f}" y="{y + h * (.3 + j * .16):.0f}" width="{w * .6:.0f}" height="8" fill="#6b4423"/>'
                     f'<rect x="{x + w * .25:.0f}" y="{y + h * (.2 + j * .16):.0f}" width="{w * .08:.0f}" height="{h * .1:.0f}" fill="{GOLD}"/>'
                     for j in range(3))
    else:  # planta
        o += (f'<rect x="{x + w * .42:.0f}" y="{y + h * .6:.0f}" width="{w * .16:.0f}" height="{h * .18:.0f}" fill="#bc6c25"/>'
              f'<circle cx="{x + w * .5:.0f}" cy="{y + h * .5:.0f}" r="{h * .14:.0f}" fill="#2d6a4f"/>')
    return o


def tower(x, y, s, t, cols, rows, lit_n, fill="url(#i52wall)"):
    """Edificio en corte (sin fachada) con cols x rows habitaciones; lit_n encendidas."""
    rw, rh, g = 180, 150, 18
    W, Hh = cols * (rw + g) + g, rows * (rh + g) + g
    o = f'<ellipse cx="{x}" cy="{y + 20 * s}" rx="{W * .6 * s:.0f}" ry="{40 * s:.0f}" fill="url(#i52sh)"/>'
    body = f'<rect x="{-W / 2}" y="{-Hh}" width="{W}" height="{Hh}" rx="14" fill="{fill}"/>'
    body += f'<path d="M{-W / 2 - 30} {-Hh} L0 {-Hh - 120} L{W / 2 + 30} {-Hh} Z" fill="#6a040f"/>'
    n = 0
    for r in range(rows):
        for c in range(cols):
            rx_ = -W / 2 + g + c * (rw + g)
            ry_ = -Hh + g + r * (rh + g)
            body += room(rx_, ry_, rw, rh, t, n, lit=n < lit_n)
            n += 1
    body += f'<rect x="{-W / 2 + 20}" y="{-Hh + 10}" width="{W * .3:.0f}" height="12" rx="6" fill="#fff" opacity=".35"/>'
    return o + f'<g transform="translate({x},{y}) scale({s:.2f})">' + toon(body) + '</g>'


def quote(x, y, s, lines, fill="#fff"):
    if s <= 0:
        return ""
    h = 90 + 70 * len(lines)
    txt = ''.join(f'<text y="{-h / 2 + 95 + i * 70}" {FONT} font-size="54" text-anchor="middle" fill="#111">{ln}</text>'
                  for i, ln in enumerate(lines))
    return (f'<g transform="translate({x},{y}) scale({s:.2f})">'
            + toon(f'<rect x="-440" y="{-h / 2}" width="880" height="{h}" rx="40" fill="{fill}"/>'
                   f'<path d="M-200 {h / 2 - 2} L-260 {h / 2 + 90} L-120 {h / 2 - 2} Z" fill="{fill}"/>')
            + txt + '</g>')


def hook_image(t, a, talk=True):
    o = DEFS
    o += tower(540, 1560, 0.98 + 0.01 * math.sin(t * 2), t, 4, 5, 20)
    o += badge(540, 1660, 0.95 + 0.04 * math.sin(t * 5), "x10 INTERIORES", fill=GOLD, fs=84, rot=-4)
    o += person(150, 1800, 0.4, face="shock", mouth=m(a) if talk else None, **FAN)
    return o


def s0(t, a, W, D):  # gancho: edificio en corte con 20 habitaciones encendidas
    return hook_image(t, a)


def s1(t, a, W, D):  # oficial: Garbut (Rockstar) a Edge, "un orden de magnitud más"
    to = wa(W, ["orden", "magnitud"], D * 0.55)
    o = DEFS + badge(760, 1500, ease(t / 0.3), "OFICIAL", fill=LIME, fs=64, rot=-3)
    o += person(300, 1780, 0.62, face="smile", mouth=m(a), **DEV)
    if t < to:
        o += quote(560, 1000, ease(t / 0.35), ["ENTREVISTA", "EN EDGE"], fill=CYAN)
    else:
        o += quote(560, 1000, ease((t - to) / 0.35), ["«UN ORDEN DE", "MAGNITUD MÁS", "DE INTERIORES»"])
    return o


def s2(t, a, W, D):  # callejón con detalle + casas de desconocidos no vacías
    tc = wa(W, ["casas", "desconocidos"], D * 0.5)
    o = DEFS
    if t < tc:
        o += tower(290, 1500, 0.95, t, 2, 4, 8, fill="url(#i52wall2)")
        o += tower(800, 1500, 0.95, t, 2, 4, 8)
        o += badge(540, 1640, ease(t / 0.3), "CADA CALLEJÓN", fill=PINK, ink="#fff", fs=60, rot=2)
    else:
        o += tower(540, 1500, 1.15, t, 3, 2, 6, fill="url(#i52wall2)")
        o += badge(540, 1640, ease((t - tc) / 0.3), "NO ESTÁN VACÍAS", fill=GOLD, fs=64, rot=-2)
    return o


def s3(t, a, W, D):  # orden de magnitud = x10: 1 caja -> 10 cajas
    tx = wa(W, ["diez", "multiplicar"], D * 0.55)
    o = DEFS
    o += (f'<g transform="translate(150,760)">' + toon(room(0, 0, 180, 150, t, 0)) + '</g>'
          f'<text x="240" y="980" {FONT} font-size="56" text-anchor="middle" fill="#fff" stroke="#111" '
          f'stroke-width="5" paint-order="stroke">GTA 5</text>')
    n = min(10, int((t - tx) / 0.08) + 1) if t >= tx else 0
    if True:
        for i in range(10):
            cx, cy = 480 + (i % 2) * 230, 700 + (i // 2) * 175
            o += f'<g transform="translate({cx},{cy}) scale(.95)">' + toon(room(0, 0, 180, 150, t, i, lit=i < n)) + '</g>'
        o += (f'<text x="700" y="1640" {FONT} font-size="56" text-anchor="middle" fill="#fff" stroke="#111" '
              f'stroke-width="5" paint-order="stroke">GTA 6</text>')
        o += badge(260, 1400, ease((t - tx) / 0.3) if t >= tx else 0, "x10", fill=GOLD, fs=110, rot=-6)
    return o


def s4(t, a, W, D):  # pregunta + cierre del garaje; bucle: termina en la imagen del gancho
    tc = wa(W, ["Comenta", "comenta"], D * 0.3)
    o = hook_image(t, a, talk=True)
    if t < tc:
        o += badge(540, 1660, ease(t / 0.3), "¿QUÉ EDIFICIO?", fill=PINK, ink="#fff", fs=64, rot=3 * math.sin(t * 2))
    elif t < D - 0.35:
        o += garage_bar(t, tc, y=1350)
    return o


NIGHT = ('<defs><linearGradient id="i52bg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#240046"/>'
         '<stop offset="1" stop-color="#10002b"/></linearGradient></defs><rect width="1080" height="1920" fill="url(#i52bg)"/>')
SCENES = [
    dict(bg=bg_neon_city(), fn=s0, big="x10", h="Interiores", sub="GTA 6 frente a GTA 5"),
    dict(bg=NIGHT, fn=s1, h="Lo dice Rockstar", sub="Aaron Garbut, a la revista Edge"),
    dict(bg=bg_neon_city(seed=3), fn=s2, h="Cada callejón, con detalle", sub="y casas llenas por dentro"),
    dict(bg=NIGHT, fn=s3, h="Orden de magnitud", sub="≈ multiplicar por diez"),
    dict(bg=bg_neon_city(), fn=s4, big="x10", h="Interiores", sub="GTA 6 frente a GTA 5"),
]

META = dict(
    title="GTA 6: 10 veces más interiores que GTA 5",
    thumb="#52 ENTRA EN TODO",
    description="¿Cuántos interiores tiene GTA 6 frente a GTA 5? Aaron Garbut, codirector de estudio de Rockstar, "
                "dijo a la revista Edge que GTA 6 tiene \"un orden de magnitud más interiores\" que sus juegos "
                "anteriores, es decir, unas diez veces más. También contó que cada callejón tiene tanto detalle como "
                "los demás y que las casas de los desconocidos no están vacías. Lo recogen PC Gamer, GamesRadar y "
                "GameSpot. Dato OFICIAL; \"10 veces\" es la forma sencilla de decir \"un orden de magnitud\". Arte "
                "propio, sin capturas ni logotipos.\n\n"
                "Y comenta: tu coche aparca en El Garaje de Leonida, el garaje que construimos entre todos.\n"
                "#shorts #gta6 #gtavi #gta5 #vicecity",
    tags=["GTA 6", "GTA VI", "GTA 6 vs GTA 5", "interiores GTA 6", "GTA 6 interiores", "Vice City", "Leonida",
          "Rockstar", "GTA 6 datos", "El Garaje de Leonida"],
    made_for_kids=False,
    pinned="¿En qué edificio de Vice City has entrado primero? Mañana, más. Comenta y tu coche aparca en el garaje",
    related="Dato #50: GTA 6: el mapa es el doble que el de GTA 5 (0050-mapa-doble-gta5)",
)

facts = [
    ("Aaron Garbut (Rockstar North) a Edge: GTA 6 tiene 'an order of magnitude more interiors' que los juegos "
     "anteriores de Rockstar, GTA 5 incluido",
     "PC Gamer ('GTA 6's map is almost as big as Rockstar's last 3 games combined, contains an order of magnitude more "
     "interiors'); GamesRadar ('GTA 6 lead channels the spirit of Skyrim-era Todd Howard'); GameSpot; fuente primaria: "
     "revista Edge", "consultado 2027-01-01 por resúmenes de búsqueda (webs no accesibles desde el entorno)"),
    ("Garbut: 'Every back alley is as densely detailed and interesting as the others'; las casas de desconocidos no "
     "están vacías", "Edge vía PC Gamer y GamesRadar", "consultado 2027-01-01"),
    ("Un orden de magnitud = aproximadamente x10", "definición", "—"),
    ("Fuera de la voz: recuentos de fans (700+, 1.563, x14-15) e interiores de GTA 5 (80-100)",
     "TweakTown y otros, no oficial", "no usado"),
]
