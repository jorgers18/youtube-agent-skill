"""OFICIAL #2 — GTA 6 recibe la actualización 1.003 (30-11-2026): arregla misiones atascadas, la hora que no avanzaba,
cierres y pantallas negras. Solo arreglos, sin contenido nuevo. Fuente primaria: notas oficiales de Rockstar (soporte).

Own art only: neon city, beach, generic people, simple icons (download, calendar, swap, clock). No logos or footage.
"""
import math
from art import person, car, bg_neon_city, bg_beach_sunset
from core import ease, wt

TAG = "OFICIAL"

LINES = [
    # Fonética: "Ge te a seis" = GTA 6 (alias en channel.json). En pantalla y META, bien escrito.
    "¡Ge te a seis acaba de recibir una actualización que desbloquea misiones atascadas!",
    "Rockstar la publicó el treinta de noviembre en consolas, con sus notas oficiales.",
    "En el capítulo tres, después de una misión, ya no podías cambiar de personaje. ¡Arreglado!",
    "Y en el capítulo dos había un fallo: la hora del día no avanzaba. También arreglado.",
    "Además corrige cierres inesperados y pantallas en negro, aunque no trae contenido nuevo.",
    "¿Te habías quedado atascado? Cuéntamelo. ¡Sígueme para más de Leonida!",
]

GUY = dict(skin="tan", hair="short", haircol="#1a120c", shirt="#ff7f50", pants="#264653", glasses=True)
GIRL = dict(skin="brown", hair="curly", haircol="#111", shirt="#4df3ff", pants="#3d0066")
PINK, CYAN = "#ff4fd8", "#4df3ff"


def check(x, y, k, s=1.0):
    if k <= 0:
        return ""
    sc = s * (0.4 + 0.6 * ease(k))
    return (f'<g transform="translate({x},{y}) scale({sc:.2f})"><circle r="95" fill="#06d6a0" stroke="#fff" stroke-width="12"/>'
            '<path d="M-45 0 L-12 35 L50 -35" stroke="#fff" stroke-width="22" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g>')


def cross(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><circle r="80" fill="#e63946" stroke="#fff" stroke-width="10"/>'
            '<path d="M-35 -35 L35 35 M35 -35 L-35 35" stroke="#fff" stroke-width="20" stroke-linecap="round"/></g>')


def download(x, y, p, s=1.0):
    """Generic update panel: download arrow + progress bar (p 0..1)."""
    bob = 10 * math.sin(p * 20)
    return (f'<g transform="translate({x},{y}) scale({s})">'
            '<rect x="-300" y="-230" width="600" height="420" rx="40" fill="#14002b" stroke="#4df3ff" stroke-width="12"/>'
            f'<g transform="translate(0,{bob:.0f})"><path d="M-40 -170 H40 V-60 H100 L0 50 L-100 -60 H-40 Z" fill="#ff4fd8" stroke="#fff" stroke-width="8"/></g>'
            '<rect x="-240" y="100" width="480" height="44" rx="22" fill="#2a1450"/>'
            f'<rect x="-240" y="100" width="{480 * p:.0f}" height="44" rx="22" fill="#4df3ff"/></g>')


def s0(t, a, W, D):  # update downloads; on "desbloquea" the bar is full and the guy cheers
    tu = wt(W, "desbloquea", D * 0.6)
    p = min(1.0, t / max(0.5, tu))
    done = t >= tu
    return (download(540, 1100, p) + check(800, 920, (t - tu) / 0.3 if done else 0, 0.8)
            + person(540, 1530 - (abs(math.sin(t * 6)) * 50 if done else 0), 0.75, face="joy" if done else "smile",
                     pose="celebrate" if done else "stand", mouth=a if a > 0.05 else None, **GUY))


def s1(t, a, W, D):  # calendar page "30 NOV" drops in on "treinta"; notes sheet slides in on "notas"
    tt, tn = wt(W, "treinta", D * 0.35), wt(W, "notas", D * 0.8)
    k = ease((t - tt) / 0.4) if t >= tt else 0
    cal = (f'<g transform="translate(330,{1000 - 300 * (1 - k):.0f}) rotate(-6)" opacity="{k:.2f}"><rect x="-170" y="-170" width="340" height="340" rx="30" fill="#fff"/>'
           '<rect x="-170" y="-170" width="340" height="100" rx="30" fill="#e63946"/><rect x="-170" y="-110" width="340" height="40" fill="#e63946"/>'
           '<text y="-95" font-family="DejaVu Sans" font-weight="bold" font-size="60" text-anchor="middle" fill="#fff">NOV</text>'
           '<text y="110" font-family="DejaVu Sans" font-weight="bold" font-size="170" text-anchor="middle" fill="#111">30</text></g>') if k > 0 else ""
    kn = ease((t - tn) / 0.4) if t >= tn else 0
    lines = "".join(f'<rect x="-120" y="{-110 + j * 55}" width="{240 - (j % 3) * 50}" height="20" rx="10" fill="#9aa"/>' for j in range(5))
    notes = (f'<g transform="translate({760 + 400 * (1 - kn):.0f},1020) rotate(5)"><rect x="-160" y="-190" width="320" height="380" rx="24" fill="#fdfdfd" stroke="{CYAN}" stroke-width="10"/>{lines}</g>') if kn > 0 else ""
    return cal + notes + person(540, 1500, 0.75, mouth=a if a > 0.05 else None, **GIRL)


def s2(t, a, W, D):  # two characters with a swap icon: crossed out, then a check on "arreglado"
    ta = wt(W, "arreglado", D * 0.85); fixed = t >= ta
    sw = (f'<g transform="translate(540,1010)"><path d="M-110 -30 H90 L60 -60 M110 30 H-90 L-60 60" stroke="#fff" stroke-width="18" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g>')
    mark = check(540, 1010, (t - ta) / 0.3) if fixed else cross(540, 1010, 0.9)
    jump = abs(math.sin(t * 6)) * 50 if fixed else 0
    return (sw + mark + person(250, 1450 - jump, 0.8, face="joy" if fixed else "smile", mouth=a if a > 0.05 else None, **GUY)
            + person(830, 1450 - jump, 0.8, flip=True, face="joy" if fixed else "smile", **GIRL))


def s3(t, a, W, D):  # clock frozen until "también", then the hands spin and a check pops
    tf = wt(W, "también", D * 0.75); fixed = t >= tf
    ang = (t - tf) * 360 if fixed else 0
    shake = 0 if fixed else 3 * math.sin(t * 30)
    ticks = "".join(f'<line x1="0" y1="-200" x2="0" y2="-170" stroke="#14002b" stroke-width="12" transform="rotate({i * 30})"/>' for i in range(12))
    clock = (f'<g transform="translate(540,1000) rotate({shake:.1f})"><circle r="230" fill="#fff" stroke="{PINK}" stroke-width="22"/>{ticks}'
             f'<line x1="0" y1="0" x2="0" y2="-120" stroke="#14002b" stroke-width="18" stroke-linecap="round" transform="rotate({ang / 12:.1f})"/>'
             f'<line x1="0" y1="0" x2="0" y2="-180" stroke="#e63946" stroke-width="10" stroke-linecap="round" transform="rotate({90 + ang:.1f})"/>'
             '<circle r="16" fill="#14002b"/></g>')
    return clock + check(760, 820, (t - tf) / 0.3 if fixed else 0, 0.8) + person(220, 1500, 0.7, mouth=a if a > 0.05 else None, **GUY)


def s4(t, a, W, D):  # a car cruises the neon city; a black "screen" flickers then disappears
    x = -350 + 1800 * (t / max(1.0, D + 0.3))
    tb = wt(W, "negro", D * 0.5)
    scr = ""
    if t < tb + 0.6:
        on = int(t * 5) % 2 == 0 and t >= tb - 0.8
        scr = (f'<g transform="translate(540,1000)"><rect x="-260" y="-160" width="520" height="320" rx="24" fill="{"#000" if on else "#14002b"}" stroke="#fff" stroke-width="10"/></g>')
    else:
        scr = check(540, 1000, (t - tb - 0.6) / 0.3)
    return scr + car(x, 1680, 0.9, color=PINK, lights=True, wheel_rot=-t * 600)


def s5(t, a, W, D):  # question + CTA: she waves, he thinks
    sway = 6 * math.sin(t * 3)
    return (person(330, 1350, 0.9, tilt=sway, hands=((-170, -60), (170, -60)), **GUY)
            + person(770, 1350, 0.9, flip=True, face="joy", mouth=a if a > 0.05 else None,
                     hands=((-150, 240), (170 + 20 * math.sin(t * 12), -120)), **GIRL))


SCENES = [
    dict(bg=bg_neon_city(4), fn=s0, big="1.003", h="Nueva actualización", sub="GTA 6"),
    dict(bg=bg_beach_sunset(), fn=s1, h="Notas oficiales de Rockstar", sub="PS5 · Xbox Series X|S"),
    dict(bg=bg_neon_city(5), fn=s2, h="Capítulo 3", sub="Cambiar de personaje: arreglado"),
    dict(bg='<rect width="1080" height="1920" fill="#1a0533"/>', fn=s3, h="Capítulo 2", sub="La hora no avanzaba: arreglado"),
    dict(bg=bg_neon_city(6), fn=s4, h="Menos cierres", sub="Sin contenido nuevo"),
    dict(bg=bg_beach_sunset(), fn=s5, h="¿Te quedaste atascado?", sub="Sígueme: más de Leonida"),
]

META = dict(
    title="GTA 6 recibe la actualización 1.003: esto arregla",
    thumb="¡ARREGLADO!",
    description="Rockstar publicó el 30 de noviembre de 2026 la actualización 1.003 de GTA 6 para PS5 y Xbox Series X|S: "
                "arregla misiones que se quedaban atascadas (no poder cambiar de personaje en el capítulo 3, la hora que no "
                "avanzaba en el capítulo 2), cierres y pantallas en negro. No añade contenido nuevo. Información de las notas "
                "oficiales de Rockstar. #gta6 #gtavi #leonida #rockstar",
    tags=["GTA 6", "GTA VI", "actualización GTA 6", "parche GTA 6", "1.003", "Leonida", "noticias GTA 6"],
    made_for_kids=False,
)

facts = [
    ("Actualización 1.003 de GTA 6 (01.003.000 en PS5, 1.0.3.0 en Xbox Series X|S) publicada el 30-11-2026; solo arreglos, sin contenido nuevo",
     "Rockstar Games, notas oficiales en su web de soporte (citadas por las fuentes); Push Square (pushsquare.com/news/2026/11/gta-6-ps5-patch-1-003-out-now-get-all-the-details-here); "
     "TheSixthAxis (thesixthaxis.com/2026/11/30/gta-vi-1-003-000-update-out-now-with-lots-of-fixes); Insider Gaming (insider-gaming.com/gta-6-patch-notes-today-update)",
     "verificado 2026-11-30 (por resúmenes de búsqueda: la web de Rockstar y estas webs no son accesibles desde la red del estudio)"),
    ("Capítulo 3: tras la misión 'Missing Tourists' no se podía cambiar de personaje; arreglado",
     "Notas oficiales de Rockstar; Push Square; Insider Gaming; endgametools.com/en/gta-6/news/gta-6-update-1-003", "verificado 2026-11-30"),
    ("Capítulo 2: la hora del día no avanzaba; arreglado", "Notas oficiales de Rockstar; Insider Gaming; Den of Geek ('Rockstar rolls out second GTA 6 update')", "verificado 2026-11-30"),
    ("Corrige cierres (crashes) y pantallas en negro", "Notas oficiales de Rockstar; TheSixthAxis; playtoearn.com (1.003 patch notes)", "verificado 2026-11-30"),
    ("NO usados: número de arreglos (116 o 117 según la fuente), tamaño de descarga y si es 'la mayor' actualización",
     "las fuentes no coinciden o no es dato de Rockstar", "descartado"),
]
