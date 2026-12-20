"""DATO LOCO #20 — Los koalas tienen huellas dactilares casi idénticas a las humanas (convergencia evolutiva).

Ganchos candidatos (CRECIMIENTO.md):
  1. "¡Los koalas tienen huellas dactilares como las tuyas!"   (contradicción)          <- ELEGIDO
  2. "Este animal podría dejar tus huellas."                     (esto no debería existir)
  3. "¿Qué animal tiene huellas dactilares? No es el perro."     (pregunta directa)
Bucle: la última frase acaba en "porque es verdad:" y enlaza con la primera.
"""
import math, random
from art import person
from core import ease, wt, confetti_fall

TAG = "DATO LOCO #20"

LINES = [
    "¡Los koalas tienen huellas dactilares como las tuyas!",
    "Un científico en Australia las estudió en los años noventa, y casi no las distinguía de las humanas.",
    "Tienen los mismos remolinos y arcos, incluso vistas al microscopio.",
    "Y no somos parientes cercanos: nos separan más de setenta millones de años de evolución.",
    "Les salieron por lo mismo que a nosotros: para agarrarse bien al trepar y coger hojas.",
    "¿Te lo esperabas? Comenta y sígueme, porque es verdad:",
]

FONT = 'font-family="DejaVu Sans" font-weight="bold"'


# ---------------------------------------------------------------- fondos
def bg_sky(c1, c2, seed=1, dots=0, ground=None):
    random.seed(seed)
    o = [f'<defs><linearGradient id="g{seed}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c1}"/>'
         f'<stop offset="1" stop-color="{c2}"/></linearGradient></defs><rect width="1080" height="1920" fill="url(#g{seed})"/>']
    for _ in range(dots):
        x, y = random.randint(0, 1080), random.randint(250, 1900)
        o.append(f'<circle cx="{x}" cy="{y}" r="{random.choice((3, 4, 6))}" fill="#fff" opacity="{random.uniform(.2, .6):.2f}"/>')
    if ground:
        o.append(f'<path d="M0 1580 Q270 1520 540 1570 T1080 1540 L1080 1920 L0 1920 Z" fill="{ground}"/>')
    return "".join(o)


# ---------------------------------------------------------------- dibujos propios
def card(x, y, k, txt, fill="#fff", col="#111", fs=60, w=300):
    return (f'<g transform="translate({x},{y}) scale({k:.2f})"><rect x="{-w / 2}" y="-60" width="{w}" height="110" rx="26" fill="{fill}" stroke="#111" stroke-width="6"/>'
            f'<text y="18" {FONT} font-size="{fs}" text-anchor="middle" fill="{col}">{txt}</text></g>')


def koala(x, y, k=1.0, tilt=0, mouth=0.0, blink=False):
    eye = ('<line x1="-62" y1="-10" x2="-30" y2="-10"/><line x1="30" y1="-10" x2="62" y2="-10"/>' if blink else
           '<circle cx="-46" cy="-10" r="16" fill="#111"/><circle cx="46" cy="-10" r="16" fill="#111"/>'
           '<circle cx="-40" cy="-16" r="5" fill="#fff" stroke="none"/><circle cx="52" cy="-16" r="5" fill="#fff" stroke="none"/>')
    m = f'<ellipse cx="0" cy="95" rx="22" ry="{4 + 16 * mouth:.0f}" fill="#6a040f"/>' if mouth > 0.05 else '<path d="M-20 92 Q0 106 20 92" fill="none"/>'
    return (f'<g transform="translate({x:.0f},{y:.0f}) rotate({tilt:.1f}) scale({k:.2f})" stroke="#111" stroke-width="8" stroke-linejoin="round">'
            '<ellipse cx="0" cy="250" rx="170" ry="190" fill="#9a9a9a"/><ellipse cx="0" cy="280" rx="100" ry="130" fill="#e5e5e5"/>'
            '<circle cx="-170" cy="-90" r="95" fill="#9a9a9a"/><circle cx="170" cy="-90" r="95" fill="#9a9a9a"/>'
            '<circle cx="-170" cy="-90" r="55" fill="#f1dede"/><circle cx="170" cy="-90" r="55" fill="#f1dede"/>'
            '<ellipse cx="0" cy="0" rx="170" ry="150" fill="#a8a8a8"/>'
            + eye +
            '<ellipse cx="0" cy="45" rx="42" ry="58" fill="#2b2b2b"/>' + m + '</g>')


def finger(x, y, k, whorl=True, col="#f4c9a8", rot=0):
    """Yema de dedo con huella (arcos concéntricos)."""
    o = [f'<g transform="translate({x:.0f},{y:.0f}) rotate({rot:.1f}) scale({k:.2f})">',
         f'<path d="M-150 260 L-150 -60 Q-150 -230 0 -230 Q150 -230 150 -60 L150 260 Z" fill="{col}" stroke="#111" stroke-width="9"/>']
    for i in range(1, 8):
        rx, ry = 18 * i, 24 * i
        if whorl:
            o.append(f'<ellipse cx="0" cy="-40" rx="{rx}" ry="{ry}" fill="none" stroke="#7f4f24" stroke-width="7"/>')
        else:
            o.append(f'<path d="M{-rx * 1.1:.0f} {40 + i * 4} Q0 {-40 - ry:.0f} {rx * 1.1:.0f} {40 + i * 4}" fill="none" stroke="#7f4f24" stroke-width="7"/>')
    return "".join(o) + '</g>'


def lupa(x, y, k, rot=0):
    return (f'<g transform="translate({x:.0f},{y:.0f}) rotate({rot:.1f}) scale({k:.2f})" stroke="#111" stroke-width="12">'
            '<line x1="110" y1="110" x2="230" y2="230" stroke-width="40" stroke="#6c3d1f"/>'
            '<circle r="150" fill="#caf0f8" fill-opacity=".25"/><circle r="150" fill="none" stroke="#adb5bd" stroke-width="26"/></g>')


def eucalipto(x, y, k, t):
    o = [f'<g transform="translate({x:.0f},{y:.0f}) scale({k:.2f})" stroke="#111" stroke-width="8">',
         '<path d="M-40 400 L-30 -600 L30 -600 L40 400 Z" fill="#a98467"/>']
    for i in range(6):
        yy = -520 + i * 140
        s = 1 if i % 2 else -1
        o.append(f'<g transform="translate(0,{yy}) rotate({s * (30 + 4 * math.sin(t * 2 + i)):.1f})">'
                 f'<line x1="0" y1="0" x2="{s * 150}" y2="0" stroke="#6b4f3a"/>'
                 f'<ellipse cx="{s * 170}" cy="0" rx="70" ry="26" fill="#74c69d"/></g>')
    return "".join(o) + '</g>'


def arbol_evo(t, k):
    """Árbol evolutivo: un tronco que se separa en dos ramas (koala / humano)."""
    p = k
    return (f'<g stroke="#111" stroke-width="14" fill="none" stroke-linecap="round">'
            f'<path d="M540 1650 L540 {1650 - 300 * p:.0f}"/>'
            f'<path d="M540 1350 Q380 1200 {540 - 300 * p:.0f} {1350 - 420 * p:.0f}" opacity="{min(1, p * 2):.2f}"/>'
            f'<path d="M540 1350 Q700 1200 {540 + 300 * p:.0f} {1350 - 420 * p:.0f}" opacity="{min(1, p * 2):.2f}"/></g>')


# ---------------------------------------------------------------- escenas
def s0(t, a, W, D):  # gancho: dedo de koala = dedo humano
    tt = wt(W, "tuyas", D * 0.7)
    out = koala(540, 900, 0.55 + 0.02 * math.sin(t * 3), 3 * math.sin(t * 2), blink=(t % 3 > 2.85))
    out += finger(300, 1480, 0.75, True, "#9a9a9a", -6) + finger(780, 1480, 0.75, True, "#f4c9a8", 6)
    if t >= tt:
        k = ease((t - tt) / 0.3)
        out += f'<text x="540" y="1520" {FONT} font-size="{int(140 * k)}" text-anchor="middle" fill="#ffd60a" stroke="#111" stroke-width="6">=</text>'
        out += card(540, 1760, k, "¡IGUALES QUE LAS TUYAS!", "#ffd60a", "#111", 54, 860)
    return out


def s1(t, a, W, D):  # científico en Australia, años 90
    tn, td = wt(W, "noventa", D * 0.5), wt(W, "distinguía", D * 0.8)
    out = eucalipto(860, 1300, 0.9, t) + koala(820, 900, 0.45, -8)
    out += person(330, 1600, 0.85, skin="light", hair="short", haircol="#6b4f3a", shirt="#ffffff", pants="#22223b",
                  face="smile", mouth=None, hands=((140, -260), (-120, -160)))
    out += lupa(470, 1050, 0.45, 10 * math.sin(t * 2))
    if t >= tn:
        out += card(330, 760, ease((t - tn) / 0.3), "AÑOS 90", "#ffd60a", "#111", 58, 380)
    if t >= td:
        out += card(540, 1800, ease((t - td) / 0.3), "¿KOALA O HUMANO?", "#fff", "#111", 56, 720)
    return out


def s2(t, a, W, D):  # remolinos y arcos al microscopio
    tr, tm = wt(W, "remolinos", D * 0.3), wt(W, "microscopio", D * 0.75)
    out = finger(540, 1150, 1.4 + 0.05 * math.sin(t * 2), True, "#c7c7c7")
    if t >= tr:
        out += card(540, 620, ease((t - tr) / 0.3), "REMOLINOS Y ARCOS", "#fff", "#7f4f24", 56, 760)
    if t >= tm:
        k = ease((t - tm) / 0.3)
        out += lupa(560, 1080, 1.1 * k, -10)
        out += card(540, 1780, k, "NI AL MICROSCOPIO", "#ffd60a", "#111", 56, 720)
    return out


def s3(t, a, W, D):  # 70 millones de años de separación
    ts = wt(W, "setenta", D * 0.5)
    p = ease(t / 1.2)
    out = arbol_evo(t, p)
    out += koala(240, 860, 0.45 * p, -6)
    out += person(840, 1060, 0.55 * p, skin="tan", hair="short", haircol="#3d2b1f", shirt="#3a86ff", pants="#22223b",
                  face="shock", mouth=a if a > 0.05 else None)
    if t >= ts:
        out += card(540, 1780, ease((t - ts) / 0.3), "+70 MILLONES DE AÑOS", "#fff", "#1b4332", 52, 820)
    return out


def s4(t, a, W, D):  # para agarrarse: trepa el eucalipto
    tg, th = wt(W, "agarrarse", D * 0.5), wt(W, "hojas", D * 0.85)
    climb = 1500 - 500 * ease(t / max(1, D))
    out = eucalipto(540, 1350, 1.0, t) + koala(540, climb - 250, 0.5, 4 * math.sin(t * 4))
    if t >= tg:
        out += card(540, 620, ease((t - tg) / 0.3), "PARA AGARRARSE", "#ffd60a", "#111", 58, 640)
    if t >= th:
        out += card(540, 1800, ease((t - th) / 0.3), "¡Y COMER HOJAS!", "#74c69d", "#111", 56, 620)
    return out


def s5(t, a, W, D):  # CTA + bucle (vuelve el koala con el dedo)
    out = confetti_fall(t, 20, 60)
    out += koala(330, 1250, 0.6, 5 * math.sin(t * 3), mouth=a)
    out += finger(800, 1300, 0.65, True, "#f4c9a8", 8 * math.sin(t * 2))
    out += card(540, 760, ease(t / 0.4), "¿TE LO ESPERABAS?", "#fff", "#1b4332", 58, 780)
    return out


SCENES = [
    dict(bg=bg_sky("#74c69d", "#1b4332", 1, dots=30), fn=s0, big="#20", h="Huellas de koala", sub="como las tuyas"),
    dict(bg=bg_sky("#ffb703", "#fb8500", 2, ground="#bc6c25"), fn=s1, h="Australia", sub="años noventa"),
    dict(bg=bg_sky("#023047", "#219ebc", 3, dots=40), fn=s2, h="Al microscopio", sub="casi idénticas"),
    dict(bg=bg_sky("#e9edc9", "#ccd5ae", 4), fn=s3, h="No somos parientes", sub="70 millones de años"),
    dict(bg=bg_sky("#8ecae6", "#219ebc", 5, ground="#606c38"), fn=s4, h="¿Para qué?", sub="para trepar y agarrar"),
    dict(bg=bg_sky("#52b788", "#1b4332", 6, ground="#2d6a4f"), fn=s5, h="¿Y tú?", sub="Comenta y sígueme"),
]

META = dict(
    title="Koalas: sus huellas son IGUALES que las tuyas",
    thumb="DATO LOCO #20: ¿KOALA O HUMANO?",
    description="Koalas con huellas dactilares: los koalas tienen huellas casi idénticas a las humanas, con los "
                "mismos remolinos y arcos, difíciles de distinguir incluso al microscopio (Maciej Henneberg, "
                "Universidad de Adelaida, 1996-1997). No somos parientes cercanos: es convergencia evolutiva, "
                "porque a los dos nos sirven para agarrar. ¿Te lo esperabas? "
                "#shorts #koala #curiosidades #animales #datoscuriosos",
    tags=["koala", "huellas dactilares", "animales", "curiosidades de animales", "Australia", "evolución",
          "dato loco", "datos curiosos", "sabías que", "shorts"],
    made_for_kids=False,
    pinned="¿Qué otro animal crees que tiene huellas dactilares? 🐨 (Pista: son primos nuestros.) "
           "Mañana, Dato loco #21. ¡Sígueme para no perdértelo!",
    related="Dato loco #6: El animal que hace cacas con forma de cubo (0006-wombat-caca-cubos)",
)

facts = [
    ("Los koalas tienen huellas dactilares muy parecidas a las humanas (crestas en bucles y remolinos), difíciles de distinguir incluso al microscopio",
     "Henneberg, Lambert y Leigh, 'Fingerprint homoplasy: koalas and humans', Natural Science 1 (1997), repositorio Univ. de Adelaida; "
     "PBS NOVA ('Koalas have fingerprints almost identical to ours'); Live Science ('Koalas Have Human-like Fingerprints') — consultadas el 20/12/2026",
     "verificado"),
    ("Las estudió Maciej Henneberg (Univ. de Adelaida, Australia) a mediados de los 90 (declaraciones 1996, artículo 1997)",
     "PBS NOVA; Univ. de Adelaida — 20/12/2026",
     "verificado"),
    ("Linajes separados al menos 70 millones de años; es convergencia evolutiva, ligada a agarrar al trepar y comer",
     "Henneberg et al. 1997 (resumen: 'at least 70 million years', 'adapting to climbing and grasping'); PBS NOVA; earth.com — 20/12/2026",
     "verificado"),
    ("Descartado: el bulo de que las huellas de koala han confundido a la policía en escenas del crimen",
     "Snopes ('koala fingerprints crime scene') — 20/12/2026",
     "descartado (no se usa)"),
    ("Comentario fijado: otros animales con huellas dactilares son primates (chimpancés, gorilas)",
     "PBS NOVA; Live Science — 20/12/2026",
     "verificado"),
]
