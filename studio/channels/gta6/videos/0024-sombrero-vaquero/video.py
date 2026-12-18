"""EASTER EGG #24 — El sombrero de Arthur Morgan en un mercadillo (juego publicado).

GTA 6 salió el 19-11-2026 (PS5 y Xbox Series X|S). Los jugadores encontraron en un mercadillo de jardín ("yard sale")
de Port Gellhorn un sombrero de vaquero que se vende como "Genuine Cowboy Hat" y que es clavado al de Arthur Morgan,
protagonista de Red Dead Redemption 2 (también de Rockstar). Se puede comprar barato y llevar puesto. Rockstar no lo
ha confirmado.
Prensa seria: PC Gamer ("I just found a verrrry familiar-looking hat in GTA 6..."), VidaExtra ("GTA 6 esconde excelente
homenaje a Red Dead Redemption 2..."), Vandal (guía "¿Dónde conseguir el sombrero de Arthur Morgan?"); también Insider
Gaming, Gfinity, Dexerto, GIGA, PC Games.
Fuera: precio exacto (5 $ o 35 $ según fuentes), calle exacta, capítulo de desbloqueo, si sale siempre.

Own art only: a GENERIC brown cowboy hat drawn by us, generic garden sale with a blue house, generic hosts. No
screenshot, game character, Arthur likeness, logo or real person.
"""
import math
from art import person, car, bg_neon_city, bg_beach_sunset
from core import ease, wt

TAG = "EASTER EGG"

LINES = [
    # Fonética: "Ge te a seis" = GTA 6; "Árzur Mórgan" = Arthur Morgan; "Red Ded" = Red Dead; "Port Guélhorn" =
    # Port Gellhorn; "Rocstar" = Rockstar.
    "En Ge te a seis puedes comprar el sombrero de Árzur Mórgan, el de Red Ded Redémpshon dos. ¿Lo sabías?",
    "Lo descubrieron los jugadores en un sitio rarísimo: un mercadillo en el jardín de una casa de Port Guélhorn.",
    "Entre trastos viejos hay un sombrero de vaquero que se vende como auténtico. Y es clavado al de Árzur.",
    "Lo mejor: cuesta poquísimo, te lo llevas y te lo puedes poner. Un vaquero de Red Ded paseando por Leonida.",
    "Rocstar no lo ha confirmado, pero la prensa ya lo cuenta como uno de los guiños más bonitos del juego.",
    "¿Qué otro objeto de Red Ded meterías tú? Cuéntamelo en comentarios. ¡Sígueme para más secretos de Leonida!",
]

GUY = dict(skin="tan", hair="short", haircol="#111", shirt="#4df3ff", pants="#1d3557")
GIRL = dict(skin="dark", hair="curly", haircol="#1b1b1b", shirt="#ffd60a", pants="#3a0ca3", glasses=True)
PINK, CYAN, GOLD, LIME, RED = "#ff4fd8", "#4df3ff", "#ffd60a", "#80ffdb", "#e63946"
BROWN, DARK = "#6f4518", "#3e2410"
FONT = 'font-family="DejaVu Sans" font-weight="bold"'


def badge(x, y, s, txt, fill=GOLD, ink="#111", rot=0.0, fs=72):
    if s <= 0:
        return ""
    w = max(380, fs * 0.72 * len(txt) + 90)
    return (f'<g transform="translate({x},{y}) rotate({rot:.1f}) scale({s:.2f})">'
            f'<rect x="{-w / 2}" y="-70" width="{w}" height="140" rx="70" fill="{fill}" stroke="#111" stroke-width="8"/>'
            f'<text y="{fs // 3}" {FONT} font-size="{fs}" text-anchor="middle" fill="{ink}">{txt}</text></g>')


def hat(x, y, s, rot=0.0):
    """Generic brown cowboy hat (our drawing, not a game asset)."""
    if s <= 0:
        return ""
    return (f'<g transform="translate({x},{y}) rotate({rot:.1f}) scale({s:.2f})">'
            f'<ellipse cx="0" cy="0" rx="230" ry="52" fill="{BROWN}" stroke="#111" stroke-width="10"/>'
            f'<path d="M-120 -10 Q-130 -170 -50 -175 Q0 -140 50 -175 Q130 -170 120 -10 Z" fill="{BROWN}" '
            f'stroke="#111" stroke-width="10"/>'
            f'<rect x="-122" y="-50" width="244" height="30" fill="{DARK}"/></g>')


def worn_hat(px, py, ps, flip=False):
    """Hat placed on a person() head (head top is about y=-222 in the rig)."""
    return hat(px, py - 200 * ps, 0.62 * ps, rot=-8 if not flip else 8)


def sparkle(x, y, t, k=1.0):
    if k <= 0:
        return ""
    r = 30 + 12 * math.sin(t * 8)
    return (f'<g transform="translate({x},{y}) scale({k:.2f})" fill="#fff">'
            f'<polygon points="0,{-r:.0f} 8,-8 {r:.0f},0 8,8 0,{r:.0f} -8,8 {-r:.0f},0 -8,-8"/></g>')


def yard(t):
    """Sunny front garden of a generic blue house with balloons (our drawing)."""
    balloons = "".join(f'<line x1="{x}" y1="{1150}" x2="{x}" y2="{960 + 8 * math.sin(t * 3 + i)}" stroke="#111" stroke-width="3"/>'
                       f'<ellipse cx="{x}" cy="{930 + 8 * math.sin(t * 3 + i):.0f}" rx="34" ry="42" fill="{c}" '
                       f'stroke="#111" stroke-width="4"/>'
                       for i, (x, c) in enumerate(((120, RED), (180, GOLD), (240, CYAN))))
    return (f'<rect width="1080" height="1920" fill="#a2d2ff"/><circle cx="880" cy="300" r="100" fill="{GOLD}"/>'
            f'<rect x="300" y="620" width="700" height="560" fill="#5aa9e6" stroke="#111" stroke-width="10"/>'
            f'<polygon points="260,640 650,400 1040,640" fill="#e5e5e5" stroke="#111" stroke-width="10"/>'
            f'<rect x="590" y="900" width="140" height="280" fill="#6c584c" stroke="#111" stroke-width="8"/>'
            f'<rect x="380" y="760" width="140" height="120" fill="#caf0f8" stroke="#111" stroke-width="6"/>'
            f'<rect x="800" y="760" width="140" height="120" fill="#caf0f8" stroke="#111" stroke-width="6"/>'
            f'<rect y="1180" width="1080" height="740" fill="#80b918"/>{balloons}')


def sale_table(x, y, s, t, k_hat=1.0):
    """Generic garden-sale table with old junk; hat on a guitar case."""
    if s <= 0:
        return ""
    return (f'<g transform="translate({x},{y}) scale({s:.2f})">'
            f'<rect x="-420" y="-40" width="840" height="40" fill="#ddb892" stroke="#111" stroke-width="8"/>'
            f'<rect x="-390" y="0" width="24" height="220" fill="#7f5539"/><rect x="366" y="0" width="24" height="220" fill="#7f5539"/>'
            f'<rect x="-380" y="-150" width="140" height="110" fill="#adb5bd" stroke="#111" stroke-width="6"/>'
            f'<circle cx="-310" cy="-95" r="34" fill="#495057"/>'
            f'<rect x="-200" y="-110" width="60" height="70" rx="10" fill="{PINK}" stroke="#111" stroke-width="5"/>'
            f'<path d="M-60 -40 Q-80 -110 40 -110 Q150 -100 150 -70 Q240 -90 300 -60 L300 -40 Z" fill="#111"/>'
            + hat(120, -110, 0.55 * k_hat, rot=-6)
            + f'<rect x="-120" y="40" width="170" height="70" rx="10" fill="#fff" stroke="#111" stroke-width="6"/>'
              f'<text x="-35" y="92" {FONT} font-size="48" text-anchor="middle" fill="{RED}">$</text></g>')


def desert(t):
    """Old-west sunset (our drawing) for the Red Dead nod."""
    cacti = "".join(f'<g transform="translate({x},1300)"><rect x="-20" y="-240" width="40" height="240" rx="20" fill="#2d6a4f"/>'
                    f'<rect x="-70" y="-170" width="30" height="90" rx="15" fill="#2d6a4f"/>'
                    f'<rect x="40" y="-200" width="30" height="100" rx="15" fill="#2d6a4f"/></g>' for x in (140, 940))
    return (f'<rect width="1080" height="1920" fill="#ffb703"/><circle cx="540" cy="900" r="200" fill="#fb8500"/>'
            f'<polygon points="0,1100 300,850 600,1100" fill="#9c6644"/><polygon points="450,1100 800,800 1080,1100" fill="#7f5539"/>'
            f'<rect y="1100" width="1080" height="820" fill="#e9c46a"/>{cacti}')


def s0(t, a, W, D):  # hook: hat drops in neon city
    k = ease((t - wt(W, "sombrero", D * 0.3)) / 0.5)
    return (hat(540, 400 + 700 * k, 1.1 * max(k, 0.01), rot=10 * math.sin(t * 3))
            + sparkle(780, 1000, t, k) + sparkle(300, 1150, t + 1, k)
            + badge(540, 1420, ease((t - wt(W, "Red", D * 0.6)) / 0.4), "¿EL SOMBRERO DE ARTHUR?", fs=54, rot=-4)
            + person(860, 1780, 0.45, flip=True, face="shock" if k > 0.5 else "smile",
                     mouth=a if a > 0.05 else None, **GIRL))


def s1(t, a, W, D):  # garden sale in Port Gellhorn
    k = ease((t - wt(W, "mercadillo", D * 0.45)) / 0.5)
    return (yard(t)
            + sale_table(540, 1420, 0.95 * k, t)
            + badge(540, 680, ease((t - wt(W, "jugadores", D * 0.2)) / 0.4), "PORT GELLHORN", fill=PINK, ink="#fff",
                    fs=60, rot=-3)
            + person(880, 1780, 0.4, flip=True, face="joy", mouth=a if a > 0.05 else None,
                     hands=((-150, -120), (150, -120)), **GUY))


def s2(t, a, W, D):  # junk -> genuine cowboy hat
    k = ease((t - wt(W, "vaquero", D * 0.45)) / 0.5)
    return (yard(t)
            + sale_table(540, 1420, 0.95, t, k_hat=1.0 + 0.4 * k)
            + sparkle(660, 1220, t, k)
            + badge(540, 1080, k, "GENUINE COWBOY HAT", fill="#fff", fs=56, rot=2)
            + badge(540, 1760, ease((t - wt(W, "clavado", D * 0.8)) / 0.4), "¡CLAVADO!", fill=GOLD, fs=64, rot=-3)
            + person(190, 1780, 0.38, face="shock", mouth=a if a > 0.05 else None,
                     hands=((-160, -140), (160, -140)), **GIRL))


def s3(t, a, W, D):  # wear it: cowboy in Leonida
    k = ease((t - wt(W, "poner", D * 0.45)) / 0.5)
    hx, hy, hs = 540, 1700, 0.7
    on = hat(hx + 0, 300 + (hy - 200 * hs - 300) * k, 0.62 * hs, rot=-8)
    return (desert(t)
            + person(hx, hy, hs, face="joy", mouth=a if a > 0.05 else None,
                     hands=((-170, -60), (170, -60)), **GUY)
            + on
            + badge(540, 660, ease((t - wt(W, "poquísimo", D * 0.2)) / 0.4), "BARATÍSIMO", fill=LIME, fs=64, rot=-3)
            + badge(540, 860, ease((t - wt(W, "Leonida", D * 0.8)) / 0.4), "VAQUERO EN LEONIDA", fill=PINK,
                    ink="#fff", fs=52, rot=3))


def s4(t, a, W, D):  # Rockstar silent, press counts it
    r = ease((t - wt(W, "Rocstar", D * 0.1)) / 0.4)
    p = ease((t - wt(W, "prensa", D * 0.6)) / 0.4)
    return (hat(540, 1000, 0.9, rot=4 * math.sin(t * 2))
            + badge(540, 1260, r, "ROCKSTAR NO LO CONFIRMA", fill="#fff", fs=44, rot=-2)
            + badge(540, 1440, p, "LO HALLARON LOS FANS", fill=PINK, ink="#fff", fs=50, rot=3)
            + person(540, 1820, 0.35, face="smile", mouth=a if a > 0.05 else None, **GIRL)
            + worn_hat(540, 1820, 0.35))


def s5(t, a, W, D):  # beach CTA, both with hats
    return (car(-300 + 1680 * ((t * 0.25) % 1), 1830, 0.55, color=PINK, wheel_rot=-t * 600)
            + badge(540, 900, 1.0, "¿QUÉ MÁS DE RED DEAD?", fs=54, rot=4 * math.sin(t * 2))
            + person(220, 1600, 0.6, hands=((-170, -60), (170, -60)), **GUY) + worn_hat(220, 1600, 0.6)
            + person(860, 1600, 0.6, flip=True, face="joy", mouth=a if a > 0.05 else None,
                     hands=((-150, 240), (170 + 20 * math.sin(t * 12), -120)), **GIRL)
            + worn_hat(860, 1600, 0.6, flip=True))


SCENES = [
    dict(bg=bg_neon_city(65), fn=s0, big="🤠", h="El sombrero de Arthur", sub="Easter egg del juego"),
    dict(bg='<rect width="1080" height="1920" fill="#a2d2ff"/>', fn=s1, h="Un mercadillo",
         sub="Lo hallaron los jugadores"),
    dict(bg='<rect width="1080" height="1920" fill="#a2d2ff"/>', fn=s2, h="Genuine Cowboy Hat",
         sub="Clavado al de Red Dead 2"),
    dict(bg='<rect width="1080" height="1920" fill="#ffb703"/>', fn=s3, h="Te lo puedes poner",
         sub="Un vaquero en Leonida"),
    dict(bg='<rect width="1080" height="1920" fill="#10002b"/>', fn=s4, h="¿Oficial?",
         sub="Rockstar no lo confirma"),
    dict(bg=bg_beach_sunset(), fn=s5, h="¿Qué más meterías?", sub="Sígueme: más de Leonida"),
]

META = dict(
    title="En GTA 6 puedes comprar el sombrero de Arthur Morgan #shorts",
    thumb="¡EL SOMBRERO DE ARTHUR!",
    description="Los jugadores de Grand Theft Auto VI han encontrado un guiño a Red Dead Redemption 2: en un "
                "mercadillo de jardín de Port Gellhorn se vende un sombrero de vaquero, el \"Genuine Cowboy Hat\", "
                "clavado al de Arthur Morgan. Se compra barato y te lo puedes poner. Rockstar Games no lo ha "
                "confirmado. Lo cuentan medios como PC Gamer, VidaExtra y Vandal. Sin spoilers de la historia. Arte "
                "propio, sin capturas ni personajes del juego. #gta6 #gtavi #eastereggs #reddeadredemption2 "
                "#arthurmorgan",
    tags=["GTA 6", "GTA VI", "GTA 6 easter egg", "Arthur Morgan", "sombrero Arthur Morgan GTA 6", "Red Dead Redemption 2",
          "GTA 6 secretos", "easter eggs GTA 6", "Port Gellhorn", "Leonida"],
    made_for_kids=False,
)

facts = [
    ("GTA 6 salió el 19-11-2026 en PS5 y Xbox Series X|S (sin PC anunciado)",
     "ideas.md #2 (Take-Two, resultados 09-11-2026); 0016-0023", "consultado 2026-12-18"),
    ("En el juego publicado, un mercadillo de jardín (yard sale) de Port Gellhorn vende un sombrero de vaquero "
     "parecido al de Arthur Morgan (Red Dead Redemption 2)",
     "PC Gamer (pcgamer.com/games/grand-theft-auto/arthur-morgan-hat-location-rdr2); VidaExtra (vidaextra.com/accion/"
     "gta-6-esconde-excelente-homenaje-a-red-dead-redemption-2-que-puedes-conseguir-mismisimo-sombrero-arthur-morgan); "
     "Vandal (guía GTA VI, 'sombrero-de-arthur-morgan'); también Insider Gaming, Gfinity, Dexerto, GIGA, PC Games",
     "consultado 2026-12-18 por resúmenes de búsqueda (pcgamer.com no accesible desde la sesión)"),
    ("Se llama 'Genuine Cowboy Hat', se compra barato y se puede llevar puesto",
     "Vandal, Beebom, Gfinity, PC Games ('dirt cheap')", "consultado 2026-12-18; en voz sin precio exacto"),
    ("Lo encontraron los jugadores; Rockstar no lo ha confirmado", "ningún comunicado de Rockstar en las búsquedas",
     "consultado 2026-12-18"),
    ("NO usados: precio (5 $ o 35 $), calle (Orchard Avenue, sur de Port Gellhorn), capítulo de desbloqueo, si "
     "aparece siempre, si lo llevan Jason y Lucia", "guías (difieren entre sí)", "descartado"),
]
