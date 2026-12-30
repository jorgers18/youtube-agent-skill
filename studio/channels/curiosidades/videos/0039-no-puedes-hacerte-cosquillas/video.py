"""DATO LOCO #39 — No puedes hacerte cosquillas a ti mismo: el cerebelo predice lo que vas a sentir con tu propio
movimiento (copia de la orden motora) y atenúa la sensación. Si un robot repite tu movimiento con un pequeño retraso
(~200 ms), la predicción falla y vuelve a hacer más cosquillas (Blakemore, Wolpert y Frith, 1998-2000).

Ganchos candidatos (CRECIMIENTO.md §11-13: tu cuerpo + comprobable en casa, "pruébalo"):
  1. "No puedes hacerte cosquillas a ti mismo."       (imposible + reto, 40 caracteres)   <- ELEGIDO
  2. "Tu cerebro te borra las cosquillas."             (menos claro sin contexto)
  3. "Intenta hacerte cosquillas. No puedes."          (bueno, pero el título se corta peor)
Bucle: la última frase acaba en "porque" -> "No puedes hacerte cosquillas...". La escena final vuelve a la imagen del gancho y
la barra del museo desaparece en los últimos 0,35 s.
Duración objetivo: 18-24 s, 5 frases.
"""
import math
from core import ease, wt, confetti_fall

SUBS, GOAL = 48, 50  # suscriptores del canal (30/12/2026) / meta de la 1.ª sala

TAG = "DATO LOCO #39"

LINES = [
    "No puedes hacerte cosquillas a ti mismo.",
    "Pruébalo ahora: pásate un dedo por la palma de la mano. Nada.",
    "Tu cerebelo predice cada movimiento tuyo y apaga la sensación antes de que llegue.",
    "Pero si un robot copia tu movimiento con un pequeño retraso, vuelven las cosquillas.",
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
def mano(x, y, k, t=0.0, dedo=True, robot=False, ondas=0.0):
    """Palma abierta vista de frente; un dedo (o una pinza de robot) la recorre. ondas: líneas de cosquillas."""
    skin = "#f4c095"
    o = [f'<g transform="translate({x:.0f},{y:.0f}) scale({k:.2f})" stroke="#111" stroke-linejoin="round">']
    # dedos de la mano abierta
    for i, (dx, h, a) in enumerate([(-170, 230, -14), (-70, 290, -4), (30, 300, 3), (125, 260, 10)]):
        o.append(f'<rect x="{dx - 42}" y="{-120 - h}" width="84" height="{h + 60}" rx="42" fill="{skin}" '
                 f'stroke-width="10" transform="rotate({a} {dx} -120)"/>')
    o.append(f'<rect x="210" y="-60" width="80" height="210" rx="40" fill="{skin}" stroke-width="10" '
             'transform="rotate(48 230 80)"/>')
    o.append(f'<rect x="-230" y="-160" width="430" height="400" rx="120" fill="{skin}" stroke-width="12"/>')
    o.append('<path d="M-150 -40 Q-20 30 120 -60 M-160 60 Q0 120 140 40" fill="none" stroke="#c98a5e" stroke-width="8"/>')
    # punta que recorre la palma
    px = -60 + 110 * math.sin(t * 4)
    py = 40 + 40 * math.cos(t * 3)
    if robot:
        o.append(f'<g transform="translate({px:.0f},{py:.0f})">'
                 '<rect x="-30" y="-420" width="60" height="330" fill="#adb5bd" stroke-width="10"/>'
                 '<rect x="-70" y="-100" width="140" height="80" rx="16" fill="#6c757d" stroke-width="10"/>'
                 '<path d="M-50 -20 L-20 40 M50 -20 L20 40" stroke-width="16" stroke-linecap="round"/>'
                 '<circle cx="0" cy="-260" r="26" fill="#e63946" stroke-width="8"/></g>')
    elif dedo:
        o.append(f'<g transform="translate({px:.0f},{py:.0f}) rotate(-25)">'
                 f'<rect x="-40" y="-460" width="80" height="460" rx="40" fill="#e9a97a" stroke-width="10"/>'
                 '<ellipse cx="0" cy="-30" rx="24" ry="18" fill="#fff" stroke-width="5"/></g>')
    if ondas > 0:
        for i in range(4):
            r = 60 + ((t * 120 + i * 50) % 200)
            o.append(f'<circle cx="{px:.0f}" cy="{py:.0f}" r="{r:.0f}" fill="none" stroke="#ffd60a" '
                     f'stroke-width="10" opacity="{ondas * max(0, 1 - r / 260):.2f}"/>')
    o.append('</g>')
    return "".join(o)


def cerebro(x, y, k, t=0.0, apaga=0.0):
    """Cerebro de perfil con el cerebelo marcado; apaga (0-1): una señal 'X' corta la sensación."""
    o = [f'<g transform="translate({x:.0f},{y:.0f}) scale({k:.2f})" stroke="#111" stroke-linejoin="round">',
         '<path d="M-330 40 Q-380 -200 -150 -270 Q50 -340 220 -240 Q360 -150 330 20 Q300 110 160 110 '
         'L-200 120 Q-310 120 -330 40 Z" fill="#ffafcc" stroke-width="12"/>',
         '<path d="M-220 -120 Q-150 -200 -60 -150 Q20 -230 110 -150 Q190 -200 250 -100 M-260 0 Q-160 -60 -40 -20 '
         'Q60 -80 180 -20" fill="none" stroke="#c9184a" stroke-width="9"/>',
         '<path d="M60 110 Q40 220 160 230 Q290 230 300 120 Q260 80 160 110 Z" fill="#ff8fab" stroke-width="12"/>',
         '<path d="M110 150 L270 150 M110 190 L260 190" stroke="#c9184a" stroke-width="7"/>',
         '<rect x="-20" y="110" width="70" height="200" rx="30" fill="#ffafcc" stroke-width="10"/>',
         f'<text x="185" y="300" {FONT} font-size="46" fill="#fff" stroke="#111" stroke-width="5" paint-order="stroke">'
         'CEREBELO</text>']
    pulse = 0.5 + 0.5 * math.sin(t * 8)
    o.append(f'<circle cx="185" cy="170" r="{120 + 20 * pulse:.0f}" fill="none" stroke="#ffd60a" stroke-width="10" '
             f'opacity="{0.4 + 0.5 * pulse:.2f}"/>')
    if apaga > 0:
        a = ease(apaga)
        o.append(f'<g transform="translate(-200,-420) scale({a:.2f})"><circle r="110" fill="#e63946" stroke-width="10"/>'
                 '<path d="M-50 -50 L50 50 M50 -50 L-50 50" stroke="#fff" stroke-width="22" stroke-linecap="round"/></g>')
    o.append('</g>')
    return "".join(o)


def reloj_retraso(x, y, k, t=0.0):
    o = [f'<g transform="translate({x:.0f},{y:.0f}) scale({k:.2f})" stroke="#111">',
         '<circle r="110" fill="#fff" stroke-width="10"/>',
         f'<path d="M0 0 L0 -80" stroke-width="12" stroke-linecap="round" transform="rotate({t * 360:.0f})"/>',
         '<path d="M0 0 L55 0" stroke-width="12" stroke-linecap="round"/>',
         f'<text y="190" {FONT} font-size="48" fill="#fff" stroke="#111" stroke-width="5" paint-order="stroke">RETRASO</text>',
         '</g>']
    return "".join(o)


def hook_image(t):
    return mano(540, 1420, 1.0, t) + card(540, 1840, 1, "¡A TI MISMO!", "#e63946", "#fff", 64, 600)


# ---------------------------------------------------------------- escenas
def s0(t, a, W, D):  # gancho: mano + dedo enorme desde el fotograma 0
    return hook_image(t)


def s1(t, a, W, D):  # pruébalo ahora
    tn = wa(W, ["Nada"], D * 0.8)
    out = mano(540, 1420, 1.0, t)
    out += card(540, 1840, ease(min(1, t / 0.3)), "¡PRUÉBALO!", "#ffd60a", "#111", 66, 560)
    if t >= tn:
        out += card(540, 1000, ease((t - tn) / 0.25), "NADA", "#111", "#fff", 80, 400)
    return out


def s2(t, a, W, D):  # el cerebelo predice y apaga
    ta = wa(W, ["apaga"], D * 0.55)
    out = cerebro(540, 1350, 1.05, t, apaga=max(0.0, (t - ta) / 0.35) if t >= ta else 0.0)
    out += card(540, 1840, 1, "PREDICE Y APAGA" if t >= ta else "TU CEREBELO", "#fff", "#111", 56, 700)
    return out


def s3(t, a, W, D):  # robot con retraso: vuelven las cosquillas
    tv = wa(W, ["vuelven"], D * 0.6)
    on = ease((t - tv) / 0.3) if t >= tv else 0.0
    out = mano(540, 1460, 0.95, t, robot=True, ondas=on) + reloj_retraso(860, 950, 0.9, t)
    out += card(540, 1840, 1, "¡COSQUILLAS!" if t >= tv else "ROBOT + RETRASO", "#ffd60a", "#111", 58, 680)
    return out


def s4(t, a, W, D):  # CTA + barra del museo; bucle: termina en la imagen del gancho
    tc = wa(W, ["Faltan", "faltan"], 0.0)
    out = confetti_fall(t, 39, 30) + hook_image(t)
    if t < D - 0.35:
        out += museum_bar(t, tc, y=1180)
    return out


SCENES = [
    dict(bg=bg_soft("#7209b7", "#f72585", 1), fn=s0, big="NO PUEDES", h="hacerte cosquillas"),
    dict(bg=bg_soft("#3a0ca3", "#4cc9f0", 2), fn=s1, h="Pruébalo ahora", sub="dedo en la palma"),
    dict(bg=bg_soft("#03045e", "#0096c7", 3), fn=s2, h="Tu cerebelo", sub="lo sabe antes"),
    dict(bg=bg_soft("#9d0208", "#f48c06", 4), fn=s3, h="Un robot", sub="con retraso"),
    dict(bg=bg_soft("#7209b7", "#f72585", 5), fn=s4, big="NO PUEDES", h="hacerte cosquillas"),
]

META = dict(
    title="No puedes hacerte cosquillas a ti mismo",
    thumb="NO PUEDES HACERTE COSQUILLAS",
    description="Pruébalo: no puedes hacerte cosquillas a ti mismo. Tu cerebelo recibe una copia de cada orden que das a "
                "tus músculos, predice lo que vas a sentir y atenúa esa sensación. En un experimento del University "
                "College London, un robot repetía el movimiento de la persona con un pequeño retraso… y entonces sí "
                "hacía más cosquillas.\n\n"
                "¿Te ha funcionado? Comenta un dato: si es verdad, el próximo vídeo puede ser el tuyo y sales en EL MUSEO "
                "DEL DATO LOCO. ¡Faltan 2 para abrir la primera sala!\n"
                "#shorts #cosquillas #cuerpohumano #cerebro #curiosidades #datoscuriosos",
    tags=["cosquillas", "hacerse cosquillas", "cerebelo", "cerebro", "cuerpo humano", "pruébalo", "dato loco",
          "datos curiosos", "sabías que", "shorts"],
    made_for_kids=False,
    pinned="¿Lo has probado? 🤚 Esta noche, Dato loco #40. Faltan 2 para abrir la primera sala: comenta un dato",
    related="Dato loco #36: Tienes un agujero en cada ojo (0036-agujero-en-cada-ojo)",
)

facts = [
    ("Uno mismo no puede hacerse cosquillas (o las siente mucho menos): la sensación autoproducida se valora menos "
     "'cosquillosa', intensa y agradable que la misma producida desde fuera",
     "Blakemore, Wolpert y Frith, 'Central cancellation of self-produced tickle sensation', Nature Neuroscience 1, "
     "635-640 (1998); Scientific American, 'Why can't a person tickle himself?' — consultadas el 30/12/2026",
     "verificado"),
    ("El cerebelo predice las consecuencias sensoriales del propio movimiento (copia eferente) y las atenúa; si un "
     "robot introduce un retraso (~200 ms) o cambia la dirección, aumenta la sensación de cosquillas",
     "Blakemore, Frith y Wolpert, 'Spatio-temporal prediction modulates the perception of self-produced stimuli', "
     "J. Cogn. Neurosci. 11 (1999); Blakemore, Wolpert y Frith, 'Why can't you tickle yourself?', NeuroReport 11 (2000), "
     "PubMed 10943682 — 30/12/2026. Matiz: 'Nada' es simplificación (se siente mucho menos, no cero)",
     "verificado"),
]
