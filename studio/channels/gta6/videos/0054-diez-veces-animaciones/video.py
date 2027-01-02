"""DATO #54 — GTA 6: 10 veces más animaciones de personajes que GTA 5 (comparación con GTA 5, cifra OFICIAL de Rockstar).

Hecho (consultado 02/01/2027 por resúmenes de búsqueda; pcgamer.com y gamesradar.com no accesibles desde el entorno):
  - Aaron Garbut (codirector de Rockstar North) a The New York Times: GTA 6 tiene más de 600.000 animaciones de NPC,
    frente a unas 55.000 de GTA 5 (y 300.000 de Red Dead Redemption 2). "We art-directed each individual one of them."
    PC Gamer, "Thanks to a dedicated team 'art-directing' every single NPC, GTA 6 has over 10 times as many unique
    animations as GTA 5"; GamesRadar, "GTA 6's hand-crafted NPCs have over 600,000 animations compared to only 55,000
    animations in GTA 5". También TechRadar, Creative Bloq, PC Games (DE, "fast elfmal").
DUDOSO / fuera de la voz: 600.000/55.000 = 10,9 ("más de diez veces"; PC Games dice casi 11); RDR2 300.000 (TechRadar,
no confirmado en dos medios de la lista); equipo de Los Ángeles dedicado a NPC (TechRadar, GameDev.net); rasgos de
personalidad de los NPC (GamesRadar, un medio).

Ganchos (CRECIMIENTO.md §1, §11):
  1. "Ge te a seis: diez veces más animaciones que Ge te a cinco."   <- ELEGIDO (cifra + comparación con GTA 5)
  2. "Los peatones de Ge te a seis hacen seiscientas mil cosas."     (cifra sin comparación)
  3. "Rocstar lo confirma: los peatones ya no son robots."           (vago)
Bucle: la última frase acaba en "porque..." y vuelve al gancho; la escena final es la imagen del gancho.
Cierre: barra de El Garaje de Leonida SUBS/50.

Arte propio: peatones genéricos, no parecidos a Garbut ni a los protagonistas; sin logotipos ni capturas.
"""
import math
from art import person, toon, bg_neon_city, bg_beach_sunset
from core import ease, wt

TAG = "DATO #54"
SUBS, GOAL = 33, 50

LINES = [
    # Fonética: "Ge te a seis" = GTA 6; "Ge te a cinco" = GTA 5; "Rocstar"; "Áron Gárbut".
    "Ge te a seis: diez veces más animaciones que Ge te a cinco.",
    "Es oficial: Rocstar dice que sus peatones tienen más de seiscientas mil animaciones.",
    "Ge te a cinco tenía unas cincuenta y cinco mil: más de diez veces menos.",
    "Y Áron Gárbut, jefe de estudio de Rocstar, dice que las dirigieron una a una.",
    "¿Qué peatón te ha sorprendido más? Comenta y tu coche aparca en el garaje, porque...",
]

PINK, CYAN, GOLD, LIME = "#ff4fd8", "#4df3ff", "#ffd60a", "#80ffdb"
FONT = 'font-family="DejaVu Sans" font-weight="bold"'
NPCS = [
    dict(skin="brown", hair="curly", haircol="#111", shirt="#ff006e", pants="#1d3557"),
    dict(skin="light", hair="short", haircol="#e9c46a", shirt="#3a86ff", pants="#343a40", cap="#ffbe0b"),
    dict(skin="tan", hair="long", haircol="#6f1d1b", shirt="#06d6a0", pants="#22223b", glasses=True),
    dict(skin="dark", hair="short", haircol="#111", shirt="#fb5607", pants="#3d405b"),
    dict(skin="light", hair="curly", haircol="#9c6644", shirt="#8338ec", pants="#264653"),
]
DEV = dict(skin="light", hair="short", haircol="#5e503f", shirt="#3a0ca3", pants="#343a40", glasses=True)
DEFS = (
    '<defs>'
    '<linearGradient id="a54bar5" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#adb5bd"/>'
    '<stop offset="1" stop-color="#6c757d"/></linearGradient>'
    '<linearGradient id="a54bar6" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffafcc"/>'
    '<stop offset=".5" stop-color="#ff4fd8"/><stop offset="1" stop-color="#9d0191"/></linearGradient>'
    '<linearGradient id="a54film" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#343a40"/>'
    '<stop offset="1" stop-color="#111"/></linearGradient>'
    '<radialGradient id="a54spot"><stop offset="0" stop-color="#fff3b0" stop-opacity=".55"/>'
    '<stop offset="1" stop-color="#fff3b0" stop-opacity="0"/></radialGradient>'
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
            f'<text x="540" y="{y + 216}" {FONT} font-size="58" text-anchor="middle" fill="{GOLD}">APARCA EN EL GARAJE!</text></g>')



def npc(i, x, y, s, t, a=0.0, talk=False, face="smile"):
    """Peatón genérico con una animación distinta según i (saludar, móvil, bailar, correr, aplaudir)."""
    k = i % 5
    w = math.sin(t * 6 + i)
    if k == 0:    # saluda
        hands, tilt = ((-150, 240), (170 + 30 * w, -140)), 0
    elif k == 1:  # mira el móvil
        hands, tilt = ((-40, 60), (40, 60)), 4 * w
    elif k == 2:  # baila
        hands, tilt = ((-185, -110 + 40 * w), (185, -110 - 40 * w)), 10 * w
    elif k == 3:  # corre
        hands, tilt = ((-150 * w, 120), (150 * w, 120)), 8
    else:         # aplaude
        hands, tilt = ((-30 - 40 * abs(w), 30), (30 + 40 * abs(w), 30)), 0
    bob = 10 * abs(math.sin(t * 5 + i)) * s
    o = person(x, y - bob, s, face=face, mouth=(a if a > 0.05 else None) if talk else None, hands=hands, tilt=tilt, **NPCS[i % 5])
    if k == 1:  # móvil con pantalla que brilla
        o += (f'<g transform="translate({x},{y - bob + 60 * s:.0f}) scale({s:.2f})">'
              + toon(f'<rect x="-30" y="-50" width="60" height="100" rx="10" fill="#111"/>'
                     f'<rect x="-22" y="-40" width="44" height="76" rx="4" fill="{CYAN}" opacity="{0.6 + 0.4 * abs(w):.2f}"/>')
              + '</g>')
    return o


def notes(x, y, t):
    o = ""
    for i in range(4):
        p = (t * 0.7 + i / 4) % 1
        o += (f'<text x="{x + 60 * math.sin(i * 2 + t):.0f}" y="{y - p * 260:.0f}" {FONT} font-size="70" '
              f'fill="{[PINK, CYAN, GOLD, LIME][i]}" opacity="{1 - p:.2f}">♪</text>')
    return o


def counter(x, y, s, val, fill=GOLD):
    if s <= 0:
        return ""
    txt = f"{int(val):,}".replace(",", ".")
    return (f'<g transform="translate({x},{y}) scale({s:.2f})">'
            + toon(f'<rect x="-420" y="-110" width="840" height="220" rx="40" fill="#111"/>'
                   f'<rect x="-400" y="-90" width="800" height="180" rx="30" fill="#1b263b"/>'
                   f'<rect x="-380" y="-80" width="760" height="30" rx="15" fill="#fff" opacity=".12"/>')
            + f'<text y="45" {FONT} font-size="130" text-anchor="middle" fill="{fill}">{txt}</text></g>')


def hook_image(t, a, talk=True):
    o = DEFS + f'<ellipse cx="540" cy="1500" rx="520" ry="420" fill="url(#a54spot)"/>'
    o += npc(3, 140, 1380, 0.42, t) + npc(1, 940, 1380, 0.42, t)
    o += npc(4, 300, 1500, 0.55, t) + npc(0, 800, 1500, 0.55, t)
    o += npc(2, 540, 1500, 1.15, t, a, talk=talk, face="smile")
    o += notes(700, 1100, t)
    o += badge(540, 1000, 0.95 + 0.04 * math.sin(t * 5), "x10 ANIMACIONES", fill=GOLD, fs=76, rot=-4)
    return o


def s0(t, a, W, D):
    return hook_image(t, a)


def s1(t, a, W, D):  # oficial: más de 600.000 animaciones
    o = DEFS + badge(760, 480 + 700, ease(t / 0.3), "OFICIAL", fill=LIME, fs=64, rot=-3)
    v = 600000 * ease((t - 0.3) / 1.6) if t > 0.3 else 0
    o += counter(540, 900, ease(t / 0.35), v)
    o += npc(0, 300, 1480, 0.9, t) + npc(2, 780, 1480, 0.9, t)
    return o


def s2(t, a, W, D):  # GTA 5: 55.000 frente a 600.000
    o = DEFS
    k = ease(t / 1.0)
    base = 1600
    h5, h6 = 80 * k, 880 * k
    for (x, h, lab, val, fill) in ((300, h5, "GTA 5", "55.000", "url(#a54bar5)"), (760, h6, "GTA 6", "600.000", "url(#a54bar6)")):
        o += toon(f'<rect x="{x - 150}" y="{base - h:.0f}" width="300" height="{max(h, 1):.0f}" rx="24" fill="{fill}"/>'
                  f'<rect x="{x - 130}" y="{base - h + 14:.0f}" width="40" height="{max(h - 28, 1):.0f}" rx="16" fill="#fff" opacity=".3"/>')
        o += (f'<text x="{x}" y="{base + 90}" {FONT} font-size="64" text-anchor="middle" fill="#fff" stroke="#111" '
              f'stroke-width="6" paint-order="stroke">{lab}</text>'
              f'<text x="{x}" y="{base - h - 30:.0f}" {FONT} font-size="66" text-anchor="middle" fill="{GOLD}" stroke="#111" '
              f'stroke-width="6" paint-order="stroke">{val}</text>')
    o += npc(1, 300, 1130, 0.38, t) if k > 0.9 else ""
    o += badge(540, 1820, ease((t - 1.0) / 0.3) if t > 1.0 else 0, "MÁS DE x10", fill=PINK, ink="#fff", fs=70, rot=-2)
    return o


def s3(t, a, W, D):  # Garbut: las dirigieron una a una (tira de fotogramas)
    o = DEFS
    off = (t * 160) % 260
    film = f'<rect x="-60" y="560" width="1200" height="340" fill="url(#a54film)"/>'
    for j in range(-1, 6):
        fx = j * 260 - off
        film += (f'<rect x="{fx + 20:.0f}" y="610" width="220" height="240" rx="10" fill="#fff3b0"/>'
                 f'<rect x="{fx + 30:.0f}" y="575" width="30" height="20" rx="4" fill="#fff" opacity=".6"/>'
                 f'<rect x="{fx + 30:.0f}" y="865" width="30" height="20" rx="4" fill="#fff" opacity=".6"/>')
    o += toon(film)
    for j in range(-1, 6):
        fx = j * 260 - off
        o += npc(j % 5, fx + 130, 700, 0.3, t + j)
    o += person(540, 1430, 1.0, face="smile", mouth=m(a), hands=((-150, 240), (190, -60 + 20 * math.sin(t * 4))), **DEV)
    o += badge(540, 1020, ease(t / 0.3), "UNA A UNA", fill=GOLD, fs=80, rot=3)
    return o


def s4(t, a, W, D):
    tc = wa(W, ["Comenta", "comenta"], D * 0.3)
    o = hook_image(t, a, talk=True)
    if t < tc:
        o += badge(540, 1150, ease(t / 0.3), "¿QUÉ PEATÓN?", fill=PINK, ink="#fff", fs=64, rot=3 * math.sin(t * 2))
    elif t < D - 0.35:
        o += garage_bar(t, tc, y=1350)
    return o


NIGHT = ('<defs><linearGradient id="a54bg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#240046"/>'
         '<stop offset="1" stop-color="#10002b"/></linearGradient></defs><rect width="1080" height="1920" fill="url(#a54bg)"/>')
SCENES = [
    dict(bg=bg_neon_city(), fn=s0, big="x10", h="Animaciones", sub="GTA 6 frente a GTA 5"),
    dict(bg=bg_neon_city(seed=3), fn=s1, h="Lo dice Rockstar", sub="más de 600.000 animaciones"),
    dict(bg=NIGHT, fn=s2, h="GTA 5: 55.000", sub="GTA 6: más de 600.000"),
    dict(bg=NIGHT, fn=s3, h="Una a una", sub="Aaron Garbut, Rockstar North"),
    dict(bg=bg_neon_city(), fn=s4, big="x10", h="Animaciones", sub="GTA 6 frente a GTA 5"),
]

META = dict(
    title="GTA 6: 10 veces más animaciones que GTA 5",
    thumb="#54 PEATONES VIVOS",
    description="¿Cuántas animaciones tienen los personajes de GTA 6 frente a GTA 5? Aaron Garbut, de Rockstar North, "
                "contó a The New York Times que GTA 6 tiene más de 600.000 animaciones de NPC, frente a unas 55.000 "
                "de GTA 5: más de diez veces más. Y que las dirigieron una a una. Lo recogen PC Gamer y GamesRadar. "
                "Dato OFICIAL. Arte propio, sin capturas ni logotipos.\n\n"
                "Y comenta: tu coche aparca en El Garaje de Leonida, el garaje que construimos entre todos.\n"
                "#shorts #gta6 #gtavi #gta5 #vicecity",
    tags=["GTA 6", "GTA VI", "GTA 6 vs GTA 5", "GTA 6 animaciones", "GTA 6 NPC", "GTA 6 peatones", "Vice City",
          "Leonida", "Rockstar", "El Garaje de Leonida"],
    made_for_kids=False,
    pinned="¿Qué peatón de Vice City te ha dejado loco? Mañana, más. Comenta y tu coche aparca en el garaje",
    related="Dato #52: GTA 6: 10 veces más interiores que GTA 5 (0052-diez-veces-interiores)",
)

facts = [
    ("Aaron Garbut (Rockstar North) a The New York Times: GTA 6 tiene más de 600.000 animaciones de NPC; GTA 5, "
     "unas 55.000 (más de 10 veces)",
     "PC Gamer ('...GTA 6 has over 10 times as many unique animations as GTA 5'); GamesRadar ('GTA 6's hand-crafted "
     "NPCs have over 600,000 animations compared to only 55,000 animations in GTA 5'); fuente primaria: NYT",
     "consultado 2027-01-02 por resúmenes de búsqueda (webs no accesibles desde el entorno)"),
    ("Garbut: 'We art-directed each individual one of them' (las dirigieron una a una)",
     "PC Gamer (titular: 'art-directing every single NPC'); GamesRadar ('hand-crafted'); NYT", "consultado 2027-01-02"),
    ("Fuera de la voz: RDR2 300.000 (TechRadar), equipo de Los Ángeles, rasgos de personalidad",
     "TechRadar, GameDev.net, GamesRadar", "no usado"),
]
