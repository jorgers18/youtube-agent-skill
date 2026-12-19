"""EASTER EGG #26 — La caseta del perro que es una mini mansión Braithwaite de Red Dead 2 (juego publicado).

GTA 6 salió el 19-11-2026 (PS5 y Xbox Series X|S). Los jugadores encontraron en el jardín trasero de una casa del oeste
de Capri (Leonida) un caniche cuya caseta es una versión en miniatura de la mansión Braithwaite de Red Dead Redemption 2
(también de Rockstar). En el tejado de la caseta hay una carta coleccionable. Rockstar no lo ha confirmado.
Prensa seria: GameSpot ("All GTA 6 Collectible Cards In Mariana County": "dog manor, which actually looks a bit like
Braithwaite Manor"; y "Capri In GTA 6 Has Corrupt Cops And Cursed Compounds"), Vandal (guía de animales: perro en el
jardín de una casa del extremo oeste de Capri junto a una caseta "que parece una mansión en miniatura"); Kotaku
("GTA 6 Includes Compelling Evidence That It's Set In The Same Universe As Red Dead Redemption", por resumen de
búsqueda); también Dexerto, Gfinity, Noobfeed, Dexerto FR.
Fuera: nombre del perro (Gertrude: el nombre remite a un personaje oscuro de RDR2), color del caniche, calle exacta,
nombre de la carta, beneficio de acariciarlo (solo guías), contexto histórico de la mansión.

Ganchos (CRECIMIENTO.md §1):
  1. "Este perro vive en una mansión de Red Ded."          <- ELEGIDO (contradicción + Red Dead, 9 palabras)
  2. "La caseta de perro más lujosa de Ge te a seis."       (superlativo, sin la conexión Red Dead)
  3. "¿Una mansión de Red Ded en Ge te a seis? Casi."      (pregunta, más floja)
Bucle: la última frase acaba en "porque sí:" y enlaza con "Este perro vive en una mansión de Red Ded."

Own art only: a GENERIC cartoon poodle and a small white mansion-style doghouse drawn by us. No screenshot, no game
character, no logo, no real person.
"""
import math
from art import person, car, bg_neon_city, bg_beach_sunset
from core import ease, wt

TAG = "EASTER EGG #26"

LINES = [
    # Fonética: "Red Ded" = Red Dead; "Ge te a seis" = GTA 6; "Bráizuait" = Braithwaite; "Redémpshon" = Redemption;
    # "Cápri" = Capri; "Rocstar" = Rockstar.
    "Este perro vive en una mansión de Red Ded.",
    "Los jugadores de Ge te a seis lo encontraron en el jardín de una casa de Cápri, en Leonida.",
    "Su caseta es una mansión en miniatura, clavada a la mansión Bráizuait de Red Ded Redémpshon dos.",
    "Y hay premio: en el tejado de la caseta te espera una carta coleccionable.",
    "Rocstar no lo ha confirmado, pero los fans de Red Ded la reconocieron al momento.",
    "¿Qué otro sitio de Red Ded meterías tú? Comenta y sígueme, porque sí:",
]

GUY = dict(skin="tan", hair="short", haircol="#111", shirt="#4df3ff", pants="#1d3557")
GIRL = dict(skin="dark", hair="curly", haircol="#1b1b1b", shirt="#ffd60a", pants="#3a0ca3", glasses=True)
PINK, CYAN, GOLD, LIME, RED = "#ff4fd8", "#4df3ff", "#ffd60a", "#80ffdb", "#e63946"
FONT = 'font-family="DejaVu Sans" font-weight="bold"'


def badge(x, y, s, txt, fill=GOLD, ink="#111", rot=0.0, fs=72):
    if s <= 0:
        return ""
    w = max(380, fs * 0.72 * len(txt) + 90)
    return (f'<g transform="translate({x},{y}) rotate({rot:.1f}) scale({s:.2f})">'
            f'<rect x="{-w / 2}" y="-70" width="{w}" height="140" rx="70" fill="{fill}" stroke="#111" stroke-width="8"/>'
            f'<text y="{fs // 3}" {FONT} font-size="{fs}" text-anchor="middle" fill="{ink}">{txt}</text></g>')


def manor(x, y, s, card=0.0, t=0.0):
    """Generic white southern-style mansion with columns (our drawing). Base centre at (x, y)."""
    if s <= 0:
        return ""
    cols = "".join(f'<rect x="{cx - 14}" y="-300" width="28" height="300" fill="#fff" stroke="#111" stroke-width="5"/>'
                   for cx in (-250, -150, -50, 50, 150, 250))
    wins = "".join(f'<rect x="{wx - 34}" y="{wy}" width="68" height="80" fill="#caf0f8" stroke="#111" stroke-width="5"/>'
                   f'<rect x="{wx - 60}" y="{wy}" width="22" height="80" fill="#2d6a4f"/>'
                   f'<rect x="{wx + 38}" y="{wy}" width="22" height="80" fill="#2d6a4f"/>'
                   for wx in (-200, 0, 200) for wy in (-270, -130))
    dorm = "".join(f'<polygon points="{dx - 40},-380 {dx},-430 {dx + 40},-380" fill="#495057" stroke="#111" stroke-width="5"/>'
                   f'<rect x="{dx - 30}" y="-380" width="60" height="44" fill="#caf0f8" stroke="#111" stroke-width="4"/>'
                   for dx in (-140, 0, 140))
    door = '<path d="M-45 0 V-110 Q0 -150 45 -110 V0 Z" fill="#6c584c" stroke="#111" stroke-width="6"/>'
    c = (f'<g transform="translate(0,-470) scale({card:.2f}) rotate({8 * math.sin(t * 5):.1f})">'
         f'<rect x="-60" y="-80" width="120" height="160" rx="12" fill="{GOLD}" stroke="#111" stroke-width="8"/>'
         f'<text y="25" {FONT} font-size="80" text-anchor="middle" fill="#111">★</text></g>') if card > 0 else ""
    return (f'<g transform="translate({x},{y}) scale({s:.2f})">'
            f'<rect x="-320" y="-320" width="640" height="320" fill="#f8f9fa" stroke="#111" stroke-width="10"/>'
            f'<polygon points="-350,-320 0,-440 350,-320" fill="#6c757d" stroke="#111" stroke-width="10"/>'
            f'{dorm}{wins}{cols}<rect x="-320" y="-170" width="640" height="16" fill="#e9ecef" stroke="#111" stroke-width="4"/>'
            f'{door}<rect x="-340" y="0" width="680" height="30" fill="#adb5bd" stroke="#111" stroke-width="6"/>{c}</g>')


def poodle(x, y, s, t=0.0, flip=False, wag=True):
    """Generic cartoon poodle (our drawing)."""
    if s <= 0:
        return ""
    tail = 20 * math.sin(t * 14) if wag else 0
    fur = "#ffc8dd"
    puff = lambda cx, cy, r: f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fur}" stroke="#111" stroke-width="6"/>'
    return (f'<g transform="translate({x},{y}) scale({-s if flip else s},{s})">'
            f'<rect x="-110" y="-40" width="16" height="140" fill="{fur}" stroke="#111" stroke-width="5"/>'
            f'<rect x="80" y="-40" width="16" height="140" fill="{fur}" stroke="#111" stroke-width="5"/>'
            + puff(-102, 100, 26) + puff(88, 100, 26)
            + f'<ellipse cx="0" cy="-60" rx="140" ry="70" fill="{fur}" stroke="#111" stroke-width="6"/>'
            + f'<g transform="rotate({tail:.0f} -140 -80)"><line x1="-140" y1="-80" x2="-200" y2="-170" '
              f'stroke="{fur}" stroke-width="14"/>' + puff(-205, -180, 34) + '</g>'
            + puff(150, -150, 70) + puff(150, -230, 50)
            + f'<ellipse cx="230" cy="-130" rx="60" ry="34" fill="{fur}" stroke="#111" stroke-width="6"/>'
            + f'<circle cx="286" cy="-136" r="12" fill="#111"/><circle cx="175" cy="-160" r="10" fill="#111"/>'
            + f'<ellipse cx="110" cy="-110" rx="30" ry="56" fill="#ffafcc" stroke="#111" stroke-width="5"/>'
            + f'<rect x="90" y="-90" width="110" height="18" rx="9" fill="{CYAN}"/></g>')


def backyard(t):
    """Capri back garden facing the sea (our drawing)."""
    hedge = "".join(f'<circle cx="{x}" cy="1110" r="70" fill="#2d6a4f"/>' for x in range(0, 1150, 110))
    return (f'<rect width="1080" height="1920" fill="#a2d2ff"/><circle cx="860" cy="280" r="100" fill="{GOLD}"/>'
            f'<rect y="760" width="1080" height="300" fill="#48cae4"/>'
            + "".join(f'<path d="M{x} {820 + 30 * i} q30 -16 60 0" stroke="#fff" stroke-width="6" fill="none" '
                      f'transform="translate({(t * 40) % 120},0)"/>' for i, x in enumerate((80, 420, 760, 260, 600)))
            + f'{hedge}<rect y="1120" width="1080" height="800" fill="#80b918"/>')


def s0(t, a, W, D):  # hook: dog on a tiny mansion
    k = ease((t - wt(W, "mansión", D * 0.4)) / 0.5)
    return (manor(540, 1520, 0.65 + 0.35 * k)
            + poodle(560, 1520 - 450 * (0.65 + 0.35 * k) - 30 + 10 * math.sin(t * 6), 0.55, t)
            + badge(540, 1660, ease((t - wt(W, "Red", D * 0.6)) / 0.4), "¿UNA MANSIÓN DE RED DEAD?", fs=50, rot=-4)
            + person(920, 1880, 0.36, flip=True, face="shock" if k > 0.5 else "smile",
                     mouth=a if a > 0.05 else None, hands=((-160, -140), (160, -140)), **GIRL))


def s1(t, a, W, D):  # back garden in Capri
    k = ease((t - wt(W, "jardín", D * 0.4)) / 0.5)
    return (backyard(t)
            + manor(540, 1500, 0.6 * k)
            + poodle(240, 1700, 0.5, t)
            + badge(540, 1250, ease((t - wt(W, "jugadores", D * 0.1)) / 0.4), "LO HALLARON LOS JUGADORES",
                    fill="#fff", fs=46, rot=2)
            + badge(540, 760, ease((t - wt(W, "Cápri", D * 0.6)) / 0.4), "CAPRI, LEONIDA", fill=PINK, ink="#fff",
                    fs=60, rot=-3)
            + person(900, 1840, 0.4, flip=True, face="joy", mouth=a if a > 0.05 else None,
                     hands=((-150, -120), (150, -120)), **GUY))


def s2(t, a, W, D):  # miniature vs big: same mansion
    k = ease((t - wt(W, "clavada", D * 0.5)) / 0.5)
    sky = (f'<rect width="1080" height="1000" fill="#f4a261"/><circle cx="540" cy="600" r="160" fill="#e76f51"/>'
           f'<rect y="1000" width="1080" height="920" fill="#80b918"/>')
    return (sky
            + manor(540, 1000, 0.95)
            + manor(260 + 280 * (1 - k), 1600, 0.3 + 0.1 * k)
            + poodle(330 + 280 * (1 - k), 1690, 0.3, t)
            + badge(540, 1120, ease((t - wt(W, "miniatura", D * 0.2)) / 0.4), "MANSIÓN EN MINIATURA", fill="#fff",
                    fs=52, rot=-2)
            + badge(800, 1320, k, "¡CLAVADA!", fill=GOLD, fs=64, rot=4))


def s3(t, a, W, D):  # reward: card on the roof
    k = ease((t - wt(W, "tejado", D * 0.4)) / 0.5)
    glow = (f'<circle cx="540" cy="{1620 - 470 * 0.9:.0f}" r="{160 + 20 * math.sin(t * 6):.0f}" fill="{GOLD}" '
            f'opacity="{0.35 * k:.2f}"/>') if k > 0 else ""
    return (backyard(t)
            + glow
            + manor(540, 1620, 0.9, card=1.2 * k, t=t)
            + poodle(860, 1820, 0.4, t, flip=True)
            + badge(540, 760, ease((t - wt(W, "premio", D * 0.1)) / 0.4), "¡HAY PREMIO!", fill=LIME, fs=64, rot=-3)
            + badge(540, 920, k, "CARTA COLECCIONABLE", fill=GOLD, fs=52, rot=3))


def s4(t, a, W, D):  # Rockstar silent
    r = ease((t - wt(W, "Rocstar", D * 0.1)) / 0.4)
    p = ease((t - wt(W, "fans", D * 0.6)) / 0.4)
    return (manor(540, 1100, 0.7)
            + poodle(560, 1100 - 330 - 20 + 8 * math.sin(t * 6), 0.42, t)
            + badge(540, 1300, r, "ROCKSTAR NO LO CONFIRMA", fill="#fff", fs=44, rot=-2)
            + badge(540, 1480, p, "LOS FANS LA RECONOCEN", fill=PINK, ink="#fff", fs=48, rot=3)
            + person(540, 1860, 0.33, face="smile", mouth=a if a > 0.05 else None, **GIRL))


def s5(t, a, W, D):  # CTA, loops back to the hook image (dog on the manor)
    return (car(-300 + 1680 * ((t * 0.25) % 1), 1830, 0.55, color=PINK, wheel_rot=-t * 600)
            + manor(820, 1260, 0.4)
            + poodle(830, 1260 - 190 + 6 * math.sin(t * 6), 0.25, t)
            + badge(540, 760, 1.0, "¿QUÉ MÁS DE RED DEAD?", fs=54, rot=4 * math.sin(t * 2))
            + person(220, 1600, 0.6, hands=((-170, -60), (170, -60)), **GUY)
            + person(560, 1600, 0.6, flip=True, face="joy", mouth=a if a > 0.05 else None,
                     hands=((-150, 240), (170 + 20 * math.sin(t * 12), -120)), **GIRL))


SCENES = [
    dict(bg=bg_neon_city(26), fn=s0, big="#26", h="Un perro con mansión", sub="Easter egg del juego"),
    dict(bg='<rect width="1080" height="1920" fill="#a2d2ff"/>', fn=s1, h="Un jardín de Capri",
         sub="Junto al mar, en Leonida"),
    dict(bg='<rect width="1080" height="1920" fill="#f4a261"/>', fn=s2, h="Mansión Braithwaite",
         sub="Como en Red Dead Redemption 2"),
    dict(bg='<rect width="1080" height="1920" fill="#a2d2ff"/>', fn=s3, h="Mira el tejado",
         sub="Carta coleccionable"),
    dict(bg='<rect width="1080" height="1920" fill="#10002b"/>', fn=s4, h="¿Oficial?",
         sub="Rockstar no lo confirma"),
    dict(bg=bg_beach_sunset(), fn=s5, h="¿Qué más meterías?", sub="Comenta y sígueme"),
]

META = dict(
    title="GTA 6: este perro vive en una mansión de Red Dead",
    thumb="#26 ¿CASETA DE LUJO?",
    description="GTA 6 tiene otro guiño a Red Dead Redemption 2: en el jardín de una casa de Capri (Leonida) vive un "
                "caniche cuya caseta es una mini mansión Braithwaite. Y en su tejado hay una carta coleccionable. Lo "
                "encontraron los jugadores de Grand Theft Auto VI; Rockstar Games no lo ha confirmado. Lo cuentan "
                "GameSpot y Vandal. Easter egg #26 de la serie. Sin spoilers de la historia. Arte propio, sin capturas "
                "ni personajes del juego.\n"
                "#shorts #gta6 #reddeadredemption2 #eastereggs #gtavi",
    tags=["GTA 6", "GTA VI", "GTA 6 easter egg", "GTA 6 Red Dead", "mansión Braithwaite GTA 6", "Red Dead Redemption 2",
          "GTA 6 secretos", "easter eggs GTA 6", "Capri", "Leonida"],
    made_for_kids=False,
    pinned="¿Qué otro sitio de Red Dead meterías en GTA 6? Lo leo todo. Y si te perdiste el #24: en GTA 6 también "
           "puedes comprar el sombrero de Arthur Morgan.",
    related="Easter egg #24: el sombrero de Arthur Morgan (0024-sombrero-vaquero), misma conexión con Red Dead",
)

facts = [
    ("GTA 6 salió el 19-11-2026 en PS5 y Xbox Series X|S (sin PC anunciado)",
     "ideas.md #2 (Take-Two, resultados 09-11-2026); 0016-0024", "consultado 2026-12-19"),
    ("En el juego publicado, en el jardín trasero de una casa del oeste de Capri hay un caniche cuya caseta es una "
     "mansión en miniatura parecida a la mansión Braithwaite de Red Dead Redemption 2",
     "GameSpot (gamespot.com/articles/gta-6-collectible-cards-mariana-county/ y gamespot.com/articles/gta-6-capri-cops-"
     "ritual-belpoint-island/); Vandal (vandal.elespanol.com/guias/guia-grand-theft-auto-vi-trucos-consejos-y-secretos/"
     "animales: caseta 'que parece una mansión en miniatura', sin nombrar Braithwaite); Kotaku (artículo 'same "
     "universe as Red Dead', por resumen de búsqueda); también Dexerto, Gfinity, Noobfeed",
     "consultado 2026-12-19 por resúmenes de búsqueda (gamespot.com y kotaku.com no accesibles desde la sesión)"),
    ("En el tejado de la caseta hay una carta coleccionable", "GameSpot (cartas de Mariana County); Dexerto, Gfinity",
     "consultado 2026-12-19"),
    ("Lo encontraron los jugadores; Rockstar no lo ha confirmado", "ningún comunicado de Rockstar en las búsquedas",
     "consultado 2026-12-19"),
    ("NO usados: nombre del perro, color, calle (Coconut Cove Drive), nombre de la carta, bonus de Concentración al "
     "acariciarlo, historia de la mansión en RDR2", "guías (difieren o son sensibles)", "descartado"),
]
