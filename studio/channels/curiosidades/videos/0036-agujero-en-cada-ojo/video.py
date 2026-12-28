"""DATO LOCO #36 — Cada ojo tiene un punto ciego: el disco óptico, por donde sale el nervio óptico, no tiene
fotorreceptores (ni conos ni bastones). No lo notamos porque el punto ciego de un ojo cae en una zona distinta del
espacio que el del otro, y el cerebro rellena el hueco con lo que hay alrededor.

Ganchos candidatos (CRECIMIENTO.md §11-12: "tú/tu cuerpo", imposible en 6 palabras):
  1. "Tienes un agujero en cada ojo."                   (imposible + tú, 29 caracteres)   <- ELEGIDO
  2. "Hay un trozo del mundo que no ves."               (intriga, sin imagen)
  3. "Tu cerebro se inventa parte de lo que ves."      (bueno, pero más abstracto)
Bucle: la última frase acaba en "porque" -> "Tienes un agujero...". La escena final vuelve a la imagen del gancho y la barra
del museo desaparece en los últimos 0,35 s.
Duración objetivo: 18-24 s, 5 frases.
"""
import math
from core import ease, wt, confetti_fall

SUBS, GOAL = 48, 50  # suscriptores del canal (28/12/2026) / meta de la 1.ª sala

TAG = "DATO LOCO #36"

LINES = [
    "Tienes un agujero en cada ojo.",
    "Es el punto ciego: por ahí sale el nervio óptico, y en ese sitio no hay células que capten la luz.",
    "O sea, en cada ojo hay un trocito del mundo que no ves.",
    "No lo notas porque el otro ojo lo tapa, y tu cerebro rellena el hueco inventándose lo que falta.",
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
def ojo(x, y, k, t=0.0, hueco=True, nervio=False, relleno=0.0):
    """Ojo de frente, grande: iris, pupila y el punto ciego como un agujero negro con borde rojo pulsante.
    relleno (0-1): el cerebro 'pinta' el agujero del color del iris."""
    o = [f'<g transform="translate({x:.0f},{y:.0f}) scale({k:.2f})" stroke="#111" stroke-linejoin="round">',
         '<path d="M-430 0 Q0 -330 430 0 Q0 330 -430 0 Z" fill="#fff" stroke-width="12"/>',
         '<circle cx="0" cy="0" r="190" fill="#2a9d8f" stroke-width="10"/>']
    for i in range(16):
        a = math.radians(i * 22.5)
        o.append(f'<path d="M{95 * math.cos(a):.0f} {95 * math.sin(a):.0f} L{180 * math.cos(a):.0f} '
                 f'{180 * math.sin(a):.0f}" stroke="#1d6f66" stroke-width="6"/>')
    o.append('<circle cx="0" cy="0" r="90" fill="#111"/><circle cx="-35" cy="-40" r="26" fill="#fff" stroke="none"/>')
    if nervio:
        o.append('<path d="M120 40 Q260 160 420 260" fill="none" stroke="#f4a261" stroke-width="44"/>'
                 '<path d="M120 40 Q260 160 420 260" fill="none" stroke="#e76f51" stroke-width="14" stroke-dasharray="20 16"/>'
                 f'<text x="300" y="330" {FONT} font-size="44" fill="#fff" stroke="#111" stroke-width="6" '
                 'paint-order="stroke">NERVIO ÓPTICO</text>')
    if hueco:
        s = 1 + 0.1 * math.sin(t * 7)
        fill = "#111" if relleno < 0.5 else "#2a9d8f"
        op = 1 - abs(relleno - 0.5) * 2 if 0 < relleno < 1 else 1
        o.append(f'<g transform="translate(120,40) scale({s:.2f})"><circle r="52" fill="{fill}" opacity="{op:.2f}" '
                 'stroke="none"/>')
        if relleno < 1:
            o.append('<circle r="62" fill="none" stroke="#e63946" stroke-width="10" stroke-dasharray="18 10"/>')
        o.append('</g>')
    o.append('</g>')
    return "".join(o)


def dos_ojos(x, y, k, t=0.0, relleno=0.0):
    """Dos ojos y sus campos de visión cruzados: cada punto ciego cae en un sitio distinto (y el otro ojo lo cubre)."""
    return (ojo(x - 230, y, k * 0.48, t, relleno=relleno) + ojo(x + 230, y, k * 0.48, t, relleno=relleno)
            + f'<path d="M{x - 230} {y - 120} L{x + 150} {y - 520}" stroke="#ffd60a" stroke-width="10" stroke-dasharray="22 14"/>'
            + f'<path d="M{x + 230} {y - 120} L{x - 150} {y - 520}" stroke="#4cc9f0" stroke-width="10" stroke-dasharray="22 14"/>')


def mundo_tapado(x, y, k, t=0.0):
    """Un paisaje con un círculo negro: el trocito del mundo que no ves."""
    s = 1 + 0.06 * math.sin(t * 6)
    return (f'<g transform="translate({x:.0f},{y:.0f}) scale({k:.2f})" stroke="#111" stroke-linejoin="round">'
            '<rect x="-420" y="-320" width="840" height="640" rx="30" fill="#90e0ef" stroke-width="10"/>'
            '<circle cx="250" cy="-180" r="70" fill="#ffd60a" stroke-width="7"/>'
            '<path d="M-420 120 Q-200 20 0 110 Q200 200 420 90 L420 290 Q420 320 390 320 L-390 320 Q-420 320 -420 290 Z" '
            'fill="#52b788" stroke-width="10"/>'
            '<path d="M-260 110 L-260 -10 M-320 -10 L-260 -110 L-200 -10 Z" fill="#2d6a4f" stroke-width="8"/>'
            f'<g transform="translate(60,-20) scale({s:.2f})"><circle r="110" fill="#111" stroke="#e63946" '
            'stroke-width="10" stroke-dasharray="20 12"/>'
            f'<text y="20" {FONT} font-size="60" fill="#e63946" stroke="none">¿?</text></g></g>')


def hook_image(t):
    return ojo(540, 1330, 1.15, t) + card(540, 1840, 1, "¡EN LOS DOS!", "#ffd60a", "#111", 60, 560)


# ---------------------------------------------------------------- escenas
def s0(t, a, W, D):  # gancho: "UN AGUJERO" (fondo) + ojo enorme con el agujero desde el fotograma 0
    return hook_image(t)


def s1(t, a, W, D):  # punto ciego: sale el nervio óptico, sin células de luz
    tn = wa(W, ["nervio"], D * 0.3)
    out = ojo(540, 1300, 1.05, t, nervio=t >= tn)
    tl = wa(W, ["luz"], D * 0.85)
    lab = "PUNTO CIEGO" if t < tl else "0 CÉLULAS DE LUZ"
    out += card(540, 1840, ease(min(1, t / 0.3)), lab, "#e63946", "#fff", 56, 700)
    return out


def s2(t, a, W, D):  # un trocito del mundo que no ves
    out = mundo_tapado(540, 1320, 1.0, t)
    out += card(540, 1840, ease(min(1, t / 0.3)), "ESTO NO LO VES", "#111", "#ffd60a", 58, 640)
    return out


def s3(t, a, W, D):  # el otro ojo lo tapa y el cerebro rellena
    tc = wa(W, ["cerebro"], D * 0.5)
    rel = 0.0 if t < tc else min(1.0, (t - tc) / 1.2)
    out = dos_ojos(540, 1450, 1.0, t, relleno=rel)
    lab = "EL OTRO OJO LO TAPA" if t < tc else "¡EL CEREBRO LO INVENTA!"
    out += card(540, 1840, 1, lab, "#fff" if t < tc else "#e63946", "#111" if t < tc else "#fff", 52, 800)
    return out


def s4(t, a, W, D):  # CTA + barra del museo; bucle: termina en la imagen del gancho
    tc = wa(W, ["Faltan", "faltan"], 0.0)
    out = confetti_fall(t, 36, 30) + hook_image(t)
    if t < D - 0.35:
        out += museum_bar(t, tc, y=1180)
    return out


SCENES = [
    dict(bg=bg_soft("#03045e", "#00b4d8", 1), fn=s0, big="UN AGUJERO", h="Tienes un agujero en cada ojo"),
    dict(bg=bg_soft("#9d0208", "#f48c06", 2), fn=s1, h="El punto ciego", sub="aquí sale el nervio óptico"),
    dict(bg=bg_soft("#1b4332", "#95d5b2", 3), fn=s2, h="Un trozo del mundo", sub="que no ves"),
    dict(bg=bg_soft("#3c096c", "#c77dff", 4), fn=s3, h="Tu cerebro", sub="rellena el hueco"),
    dict(bg=bg_soft("#03045e", "#00b4d8", 5), fn=s4, big="UN AGUJERO", h="Tienes un agujero en cada ojo"),
]

META = dict(
    title="Tienes un agujero en cada ojo",
    thumb="UN AGUJERO EN TU OJO",
    description="Cada ojo tiene un punto ciego: el sitio por donde sale el nervio óptico no tiene células que capten "
                "la luz. No lo notas porque el punto ciego de un ojo no coincide con el del otro y tu cerebro rellena "
                "el hueco con lo que hay alrededor.\n\n"
                "Comenta un dato y sales en EL MUSEO DEL DATO LOCO con tu @. ¡Faltan 2 para abrir la primera sala!\n"
                "#shorts #cuerpohumano #ojos #cerebro #curiosidades #datoscuriosos",
    tags=["punto ciego", "ojo humano", "nervio óptico", "cerebro", "cuerpo humano", "visión", "dato loco",
          "datos curiosos", "sabías que", "shorts"],
    made_for_kids=False,
    pinned="¿Lo sabías? 👁️ Mañana, más. Faltan 2: comenta un dato y sales en el museo",
    related="Dato loco #35: Esta frontera española mide solo 85 metros (0035-frontera-85-metros)",
)

facts = [
    ("Cada ojo tiene un punto ciego en el disco óptico, por donde salen las fibras del nervio óptico; ahí no hay "
     "fotorreceptores (conos ni bastones)",
     "American Academy of Ophthalmology (aao.org, 'Blind Spot'); Scientific American 'Mind the Gap' (2008); "
     "Wikipedia 'Blind spot (vision)' — consultadas el 28/12/2026",
     "verificado"),
    ("No se nota porque el punto ciego de cada ojo cae en una zona distinta del espacio (el otro ojo lo cubre) y el "
     "cerebro lo rellena (interpolación, 'filling-in') con la información de alrededor",
     "Scientific American 'Mind the Gap'; Wikipedia 'Blind spot (vision)'; Athabasca University (biotutorial) — "
     "28/12/2026",
     "verificado"),
]
