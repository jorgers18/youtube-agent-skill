"""DATO LOCO #37 — Baarle-Hertog (Bélgica) / Baarle-Nassau (Países Bajos): el término belga está partido en 22 enclaves
dentro de los Países Bajos, y dentro de algunos de ellos hay 7 contraenclaves neerlandeses. La frontera atraviesa calles,
cafés y casas; cada casa es del país donde cae su puerta principal (Loveren 2: la raya pasa por mitad de la puerta).

Ganchos candidatos (CRECIMIENTO.md §11-13: geografía visual, mapa grande desde el fotograma 0, imposible en 6 palabras):
  1. "En este pueblo la frontera cruza las casas."   (imposible visual, 42 caracteres)   <- ELEGIDO
  2. "Este pueblo tiene 30 trozos de dos países."     (cifra, menos imagen)
  3. "Duermes en Bélgica y cenas en Holanda."         (bueno, pero no se entiende sin contexto)
Bucle: la última frase acaba en "porque" -> "En este pueblo...". La escena final vuelve a la imagen del gancho y la barra del
museo desaparece en los últimos 0,35 s.
Duración objetivo: 18-24 s, 5 frases.
"""
import math
from core import ease, wt, confetti_fall

SUBS, GOAL = 48, 50  # suscriptores del canal (29/12/2026) / meta de la 1.ª sala

TAG = "DATO LOCO #37"

LINES = [
    "En este pueblo la frontera cruza las casas.",
    "Es Bárle: un trozo de Bélgica partido en veintidós islas dentro de los Países Bajos.",
    "Y dentro de algunas islas belgas hay otras islas holandesas, como una muñeca rusa.",
    "La raya pasa por cafés y salones, y tu casa es del país donde cae tu puerta.",
    "Faltan dos para abrir el museo: comenta un dato. Sígueme, porque",
]

FONT = 'font-family="DejaVu Sans" font-weight="bold" text-anchor="middle"'


def wa(W, keys, default):
    for k in keys:
        s = wt(W, k, None)
        if s is not None:
            return s
    return default


def bg_soft(c1, c2, seed=1):
    o = [f'<defs><linearGradient id="g{seed}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c1}"/>'
         f'<stop offset="1" stop-color="{c2}"/></linearGradient></defs><rect width="1080" height="1920" fill="url(#g{seed})"/>']
    for i in range(14):
        x, y, r = (i * 293 + seed * 41) % 1080, (i * 211 + seed * 67) % 1920, 20 + (i * 13) % 40
        o.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" opacity=".18"/>')
    return "".join(o)


def card(x, y, k, txt, fill="#fff", col="#111", fs=60, w=300):
    return (f'<g transform="translate({x},{y}) scale({k:.2f})"><rect x="{-w / 2}" y="-60" width="{w}" height="110" rx="26" '
            f'fill="{fill}" stroke="#111" stroke-width="6"/><text y="18" {FONT} font-size="{fs}" fill="{col}">{txt}</text></g>')


def museum_bar(t, t0, y=1000):
    """Cierre: barra del museo 48/50 + '¡FALTAN 2!' + '¡Comenta un dato y sales en el museo!'."""
    k = ease((t - t0) / 0.35)
    fw = 884 * (SUBS / GOAL) * ease((t - t0) / 0.8)
    return (f'<g transform="translate(540,{y}) scale({0.4 + 0.6 * k:.2f}) translate(-540,{-y})">'
            f'<rect x="60" y="{y - 230}" width="960" height="500" rx="34" fill="#14161f" stroke="#4cc9f0" stroke-width="10"/>'
            f'<text x="540" y="{y - 150}" {FONT} font-size="76" fill="#e63946">¡FALTAN {GOAL - SUBS}!</text>'
            f'<text x="540" y="{y - 80}" {FONT} font-size="40" fill="#ffffff">EL MUSEO DEL DATO LOCO</text>'
            f'<rect x="90" y="{y - 40}" width="900" height="90" rx="45" fill="#262a3b" stroke="#ffffff" stroke-width="6"/>'
            f'<rect x="98" y="{y - 32}" width="{fw:.0f}" height="74" rx="37" fill="#4cc9f0"/>'
            f'<text x="540" y="{y + 24}" {FONT} font-size="50" fill="#ffffff" stroke="#111" stroke-width="3" paint-order="stroke">'
            f'{SUBS} / {GOAL} · 1.ª SALA</text>'
            f'<text x="540" y="{y + 140}" {FONT} font-size="56" fill="#ffd60a">¡COMENTA UN DATO</text>'
            f'<text x="540" y="{y + 220}" {FONT} font-size="56" fill="#ffd60a">Y SALES EN EL MUSEO!</text>'
            f'<text x="540" y="{y + 340}" {FONT} font-size="38" fill="#ffffff" stroke="#111" stroke-width="4" paint-order="stroke">★ NUEVOS: @Racin131 · @ManuelSánchez-f1d2b</text></g>')




# ---------------------------------------------------------------- dibujos propios
NL, BE = "#f77f00", "#ffd60a"


def blob(cx, cy, r, seed, fill, sw=8):
    """Mancha irregular (enclave) de radio aproximado r."""
    pts = []
    for i in range(12):
        a = math.radians(i * 30)
        rr = r * (0.75 + 0.25 * math.sin(seed * 3.1 + i * 1.7))
        pts.append(f"{cx + rr * math.cos(a):.0f},{cy + rr * math.sin(a):.0f}")
    return f'<polygon points="{" ".join(pts)}" fill="{fill}" stroke="#111" stroke-width="{sw}" stroke-linejoin="round"/>'


ENCL = [(-250, -200, 95, 1), (-40, -260, 70, 2), (180, -170, 110, 3), (-280, 60, 80, 4), (10, 0, 150, 5),
        (260, 90, 75, 6), (-150, 240, 90, 7), (150, 260, 70, 8), (-10, 330, 45, 9), (330, -300, 40, 10)]


def mapa(x, y, k, t=0.0, contra=0.0, flags=True):
    """Mapa del pueblo: fondo neerlandés (naranja) con islas belgas (amarillas) y, con contra>0, islas
    neerlandesas dentro de las belgas."""
    o = [f'<g transform="translate({x:.0f},{y:.0f}) scale({k:.2f})">',
         f'<rect x="-430" y="-430" width="860" height="860" rx="36" fill="{NL}" stroke="#111" stroke-width="12"/>']
    for i in range(7):  # calles
        o.append(f'<path d="M-430 {-360 + i * 120} L430 {-330 + i * 115}" stroke="#fff" stroke-width="10" opacity=".35"/>')
    for (cx, cy, r, s) in ENCL:
        o.append(blob(cx, cy, r, s, BE))
    if contra > 0:
        kk = ease(min(1, contra))
        for (cx, cy, r) in [(10, 0, 55), (180, -170, 38), (-250, -200, 30)]:
            o.append(f'<g transform="translate({cx},{cy}) scale({kk:.2f})">{blob(0, 0, r, cx % 7, NL, 6)}</g>')
    if flags:
        o.append(f'<text x="-330" y="-360" {FONT} font-size="56" fill="#fff" stroke="#111" stroke-width="7" '
                 'paint-order="stroke">NL</text>'
                 f'<text x="10" y="20" {FONT} font-size="60" fill="#111">B</text>')
    o.append('</g>')
    return "".join(o)


def casa(x, y, k, t=0.0, puerta=False):
    """Casa partida por la frontera: mitad belga, mitad neerlandesa, raya blanca con cruces B / NL."""
    p = 0.5 + 0.5 * math.sin(t * 6)
    o = [f'<g transform="translate({x:.0f},{y:.0f}) scale({k:.2f})" stroke="#111" stroke-linejoin="round">',
         '<path d="M-330 -60 L0 -330 L0 300 L-330 300 Z" fill="#ffe8a3" stroke-width="10"/>',
         '<path d="M330 -60 L0 -330 L0 300 L330 300 Z" fill="#ffc285" stroke-width="10"/>',
         '<path d="M-380 -40 L0 -360 L380 -40" fill="none" stroke="#9d0208" stroke-width="34"/>',
         '<rect x="-250" y="-10" width="120" height="110" fill="#90e0ef" stroke-width="8"/>',
         '<rect x="130" y="-10" width="120" height="110" fill="#90e0ef" stroke-width="8"/>',
         '<rect x="-75" y="120" width="150" height="180" rx="10" fill="#6d4c41" stroke-width="8"/>',
         '<circle cx="45" cy="215" r="10" fill="#ffd60a" stroke-width="4"/>']
    o.append(f'<path d="M0 -420 L0 420" stroke="#fff" stroke-width="16" stroke-dasharray="40 22" opacity="{0.6 + 0.4 * p:.2f}"/>')
    o.append(f'<text x="-170" y="400" {FONT} font-size="70" fill="{BE}" stroke="#111" stroke-width="8" paint-order="stroke">B</text>'
             f'<text x="170" y="400" {FONT} font-size="70" fill="{NL}" stroke="#111" stroke-width="8" paint-order="stroke">NL</text>')
    if puerta:
        s = 1 + 0.08 * math.sin(t * 7)
        o.append(f'<g transform="translate(0,210) scale({s:.2f})"><rect x="-110" y="-120" width="220" height="240" rx="20" '
                 'fill="none" stroke="#e63946" stroke-width="12" stroke-dasharray="22 12"/></g>')
    o.append('</g>')
    return "".join(o)


def hook_image(t):
    return mapa(540, 1300, 0.92, t) + casa(800, 1560, 0.42, t) + card(540, 1840, 1, "¡B | NL!", "#ffd60a", "#111", 60, 420)


# ---------------------------------------------------------------- escenas
def s0(t, a, W, D):  # gancho: mapa grande + casa partida desde el fotograma 0
    return hook_image(t)


def s1(t, a, W, D):  # 22 islas belgas
    out = mapa(540, 1300, 0.95, t)
    out += card(540, 1840, ease(min(1, t / 0.3)), "22 ISLAS BELGAS", BE, "#111", 58, 640)
    return out


def s2(t, a, W, D):  # islas holandesas dentro de las belgas
    tm = wa(W, ["holandesas", "islas"], D * 0.3)
    out = mapa(540, 1300, 0.95, t, contra=max(0.0, (t - tm) / 0.6))
    lab = "ISLAS DENTRO DE ISLAS" if t >= tm else "Y DENTRO..."
    out += card(540, 1840, 1, lab, NL, "#fff", 54, 760)
    return out


def s3(t, a, W, D):  # la raya cruza la casa; manda la puerta
    tp = wa(W, ["puerta"], D * 0.6)
    out = casa(540, 1300, 1.05, t, puerta=t >= tp)
    lab = "LA RAYA CRUZA EL SALÓN" if t < tp else "MANDA LA PUERTA"
    out += card(540, 1840, 1, lab, "#fff" if t < tp else "#e63946", "#111" if t < tp else "#fff", 52, 800)
    return out


def s4(t, a, W, D):  # CTA + barra del museo; bucle: termina en la imagen del gancho
    tc = wa(W, ["Faltan", "faltan"], 0.0)
    out = confetti_fall(t, 37, 30) + hook_image(t)
    if t < D - 0.35:
        out += museum_bar(t, tc, y=1180)
    return out


SCENES = [
    dict(bg=bg_soft("#003049", "#0077b6", 1), fn=s0, big="LA FRONTERA", h="cruza las casas"),
    dict(bg=bg_soft("#6a040f", "#f48c06", 2), fn=s1, h="Baarle", sub="Bélgica dentro de Países Bajos"),
    dict(bg=bg_soft("#3c096c", "#c77dff", 3), fn=s2, h="Islas dentro", sub="de islas"),
    dict(bg=bg_soft("#1b4332", "#95d5b2", 4), fn=s3, h="¿De qué país es?", sub="manda la puerta"),
    dict(bg=bg_soft("#003049", "#0077b6", 5), fn=s4, big="LA FRONTERA", h="cruza las casas"),
]

META = dict(
    title="En este pueblo la frontera cruza las casas",
    thumb="LA FRONTERA CRUZA TU CASA",
    description="Baarle es un pueblo partido entre Bélgica (Baarle-Hertog) y los Países Bajos (Baarle-Nassau): la parte "
                "belga son 22 islas dentro de territorio neerlandés, y dentro de algunas hay 7 islas neerlandesas. La "
                "frontera cruza calles, cafés y casas, y cada casa pertenece al país donde está su puerta principal.\n\n"
                "Comenta un dato y sales en EL MUSEO DEL DATO LOCO con tu @. ¡Faltan 2 para abrir la primera sala!\n"
                "#shorts #geografia #mapas #fronteras #curiosidades #datoscuriosos",
    tags=["Baarle", "Baarle-Hertog", "Baarle-Nassau", "enclaves", "frontera", "Bélgica", "Países Bajos", "mapas",
          "geografía", "dato loco", "datos curiosos", "shorts"],
    made_for_kids=False,
    pinned="¿Lo sabías? 🗺️ Esta noche, el dato de un seguidor. Faltan 2 para abrir la primera sala",
    related="Dato loco #35: Esta frontera española mide solo 85 metros (0035-frontera-85-metros)",
)

facts = [
    ("Baarle-Hertog (Bélgica) está formado por 22 enclaves dentro de los Países Bajos; dentro de ellos hay 7 "
     "contraenclaves de Baarle-Nassau (Países Bajos); 30 enclaves en total contando el neerlandés en Bélgica",
     "Wikipedia EN 'Baarle-Hertog'; DutchNews.nl 'Dutch destinations: untangle the history of Baarle' (2021); "
     "Euronews (21/03/2018) — consultadas el 29/12/2026",
     "verificado"),
    ("La frontera atraviesa casas, tiendas y cafés; la nacionalidad de cada casa la decide dónde está su puerta "
     "principal (Loveren 2: la raya cruza la puerta y tiene dos números)",
     "Brussels Times 'Hidden Belgium: the house with a border running through the front door'; Atlas Obscura "
     "'House with two numbers'; Wikipedia EN 'Baarle-Hertog' — 29/12/2026",
     "verificado"),
]
