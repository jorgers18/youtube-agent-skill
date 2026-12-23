"""DATO LOCO #25 — Por la mañana mides un centímetro más que por la noche (discos intervertebrales).

Ganchos candidatos (CRECIMIENTO.md §11-12: cuerpo del espectador, "tú"):
  1. "Por la mañana mides un centímetro más que por la noche."   (dato imposible sobre ti)  <- ELEGIDO
  2. "Cada noche creces. Y cada día encoges."                      (contradicción)
  3. "¿Sabías que ahora mismo eres más bajito que al despertar?"   (pregunta directa)
Bucle: la última frase acaba en "porque es verdad:" y enlaza con la primera.
Duración objetivo: 18-22 s, 5 frases.
"""
import math
from core import ease, wt, confetti_fall
from art import person

TAG = "DATO LOCO #25"

LINES = [
    "Por la mañana mides un centímetro más que por la noche.",
    "Entre tus vértebras hay discos blanditos, como cojines llenos de líquido.",
    "De pie todo el día, tu peso los aplasta y pierden agua: encoges.",
    "Al dormir tumbado se vuelven a hinchar, y recuperas hasta dos centímetros.",
    "¿Te vas a medir esta noche? Comenta y sígueme, porque es verdad:",
]

FONT = 'font-family="DejaVu Sans" font-weight="bold"'


# ---------------------------------------------------------------- fondos
def bg_sky(c1, c2, seed=1, sun=None, moon=None, stars=False):
    o = [f'<defs><linearGradient id="g{seed}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c1}"/>'
         f'<stop offset="1" stop-color="{c2}"/></linearGradient></defs><rect width="1080" height="1920" fill="url(#g{seed})"/>']
    if stars:
        for i in range(40):
            o.append(f'<circle cx="{(i * 263) % 1080}" cy="{(i * 151) % 900 + 40}" r="{3 + i % 3}" fill="#fff" opacity=".7"/>')
    if sun:
        o.append(f'<circle cx="{sun[0]}" cy="{sun[1]}" r="110" fill="#ffd166" stroke="#111" stroke-width="8"/>')
    if moon:
        o.append(f'<circle cx="{moon[0]}" cy="{moon[1]}" r="100" fill="#f1faee" stroke="#111" stroke-width="8"/>'
                 f'<circle cx="{moon[0] + 45}" cy="{moon[1] - 25}" r="90" fill="{c1}"/>')
    o.append('<rect x="0" y="1760" width="1080" height="160" fill="#6d597a"/>')
    return "".join(o)


# ---------------------------------------------------------------- dibujos propios
def card(x, y, k, txt, fill="#fff", col="#111", fs=60, w=300):
    return (f'<g transform="translate({x},{y}) scale({k:.2f})"><rect x="{-w / 2}" y="-60" width="{w}" height="110" rx="26" fill="{fill}" stroke="#111" stroke-width="6"/>'
            f'<text y="18" {FONT} font-size="{fs}" text-anchor="middle" fill="{col}">{txt}</text></g>')


def ruler(x, top, bottom, mark_y=None, col="#e63946"):
    """Tallímetro vertical con marcas; mark_y = altura marcada (línea roja)."""
    o = [f'<rect x="{x - 50}" y="{top}" width="100" height="{bottom - top}" rx="12" fill="#ffd166" stroke="#111" stroke-width="8"/>']
    for i, yy in enumerate(range(int(top) + 30, int(bottom), 30)):
        w = 50 if i % 5 == 0 else 25
        o.append(f'<line x1="{x - 50}" y1="{yy}" x2="{x - 50 + w}" y2="{yy}" stroke="#111" stroke-width="5"/>')
    if mark_y is not None:
        o.append(f'<line x1="{x - 260}" y1="{mark_y:.0f}" x2="{x + 60}" y2="{mark_y:.0f}" stroke="{col}" stroke-width="12" stroke-dasharray="26 12"/>')
    return "".join(o)


def spine(x, y, k, squash=0.0, t=0.0, glow=False):
    """Columna de perfil: vértebras (hueso) y discos (azules). squash 0..1 aplasta los discos."""
    o = [f'<g transform="translate({x:.0f},{y:.0f}) scale({k:.2f})" stroke="#111" stroke-width="7">']
    dh = 46 * (1 - 0.6 * squash)
    yy = 0.0
    for i in range(6):
        o.append(f'<rect x="-120" y="{yy:.0f}" width="240" height="110" rx="34" fill="#f8f1e5"/>')
        o.append(f'<path d="M120 {yy + 25:.0f} l90 20 l-90 30 Z" fill="#f8f1e5"/>')
        yy += 110
        if i < 5:
            pulse = 4 * math.sin(t * 4 + i) if glow else 0
            o.append(f'<ellipse cx="0" cy="{yy + dh / 2:.0f}" rx="{130 + 10 * squash + pulse:.0f}" ry="{dh / 2:.0f}" fill="#4cc9f0"/>')
            o.append(f'<ellipse cx="-30" cy="{yy + dh / 2 - dh / 6:.0f}" rx="40" ry="{max(3, dh / 8):.0f}" fill="#fff" stroke="none" opacity=".7"/>')
            yy += dh
    o.append('</g>')
    return "".join(o)


def drops(x, y, t, n=6):
    o = []
    for i in range(n):
        p = (t * 0.9 + i / n) % 1
        dx = (i - n / 2) * 60
        o.append(f'<path d="M{x + dx * (1 + p):.0f} {y + p * 260:.0f} q-18 30 0 42 q18 -12 0 -42 Z" fill="#4cc9f0" stroke="#111" stroke-width="4" opacity="{1 - p:.2f}"/>')
    return "".join(o)


def weight(x, y, k):
    return (f'<g transform="translate({x:.0f},{y:.0f}) scale({k:.2f})" stroke="#111" stroke-width="8">'
            '<path d="M-150 0 L-110 -170 L110 -170 L150 0 Z" fill="#495057"/><rect x="-40" y="-220" width="80" height="60" rx="20" fill="none" stroke-width="18"/>'
            f'<text y="-50" {FONT} font-size="70" text-anchor="middle" fill="#fff" stroke="none">PESO</text></g>')


def bed(x, y, k, t):
    z = (t * 0.8) % 1
    return (f'<g transform="translate({x:.0f},{y:.0f}) scale({k:.2f})" stroke="#111" stroke-width="8">'
            '<rect x="-400" y="-60" width="800" height="120" rx="20" fill="#9d4edd"/><rect x="-420" y="-200" width="40" height="320" rx="12" fill="#5a189a"/>'
            '<rect x="380" y="-120" width="40" height="240" rx="12" fill="#5a189a"/>'
            '<rect x="-370" y="-130" width="200" height="80" rx="40" fill="#fff"/>'
            '<circle cx="-260" cy="-150" r="70" fill="#F2C9A0"/><path d="M-300 -150 q15 10 30 0 M-245 -150 q15 10 30 0" fill="none" stroke-width="7"/>'
            '<path d="M-180 -110 Q100 -190 360 -80 L360 -40 L-180 -40 Z" fill="#c77dff"/>'
            f'<text x="{-150 + 80 * z:.0f}" y="{-260 - 120 * z:.0f}" {FONT} font-size="{60 + 30 * z:.0f}" fill="#fff" stroke="#111" stroke-width="3" opacity="{1 - z:.2f}">Z</text></g>')


# ---------------------------------------------------------------- escenas
def s0(t, a, W, D):  # gancho: misma persona, mañana más alta que noche (visible desde t=0)
    bob = 6 * math.sin(t * 3)
    out = ruler(540, 840, 1760)
    out += person(300, 1260 + bob, 1.0, shirt="#ffb703", face="joy")             # mañana
    out += person(780, 1290 + bob, 1.0, shirt="#3a0ca3", face="sad", flip=True)  # noche (más bajo)
    out += f'<line x1="170" y1="1028" x2="910" y2="1028" stroke="#e63946" stroke-width="10" stroke-dasharray="24 12"/>'
    out += card(300, 1840, 1, "MAÑANA", "#ffd166", "#111", 54, 330) + card(780, 1840, 1, "NOCHE", "#3a0ca3", "#fff", 54, 330)
    return out


def s1(t, a, W, D):  # discos entre vértebras
    tc = wt(W, "cojines", D * 0.7)
    out = spine(540, 880, 1.1, 0.0, t, glow=True)
    if t >= tc:
        out += card(540, 1800, ease((t - tc) / 0.3), "COJINES DE LÍQUIDO", "#4cc9f0", "#111", 54, 720)
    return out


def s2(t, a, W, D):  # el peso aplasta los discos y pierden agua
    ta, te = wt(W, "aplasta", D * 0.5), wt(W, "encoges", D * 0.9)
    sq = ease((t - ta) / 0.8) if t >= ta else 0
    out = spine(540, 1000 + 120 * sq, 1.0, sq, t)
    out += weight(540, 990 + 120 * sq, 1.0)
    if t >= ta:
        out += drops(540, 1400, t)
    if t >= te:
        out += card(540, 1820, ease((t - te) / 0.3), "¡ENCOGES!", "#e63946", "#fff", 64, 460)
    return out


def s3(t, a, W, D):  # al dormir se rehidratan: hasta 2 cm
    th = wt(W, "hinchar", D * 0.5)
    out = bed(540, 1500, 1.0, t)
    sq = 1 - ease((t - th) / 1.0) if t >= th else 1
    out += spine(860, 880, 0.55, sq, t, glow=True)
    if t >= th:
        out += card(400, 1050, ease((t - th) / 0.3), "HASTA +2 CM", "#80ed99", "#111", 62, 480)
    return out


def s4(t, a, W, D):  # CTA + bucle: vuelve el tallímetro
    up = 30 * (0.5 + 0.5 * math.sin(t * 2))
    out = confetti_fall(t, 25, 40) + ruler(760, 840, 1760, 1040 - up)
    out += person(460, 1260 - up, 1.0, shirt="#ffb703", face="shock")
    out += card(540, 1840, ease(t / 0.4), "¿TE MIDES ESTA NOCHE?", "#fff", "#111", 52, 860)
    return out


SCENES = [
    dict(bg=bg_sky("#ffafcc", "#ffe5d9", 1, sun=(940, 560)), fn=s0, big="+1 CM", h="por la mañana", sub="que por la noche"),
    dict(bg=bg_sky("#caf0f8", "#ade8f4", 2), fn=s1, h="Tu columna", sub="tiene amortiguadores"),
    dict(bg=bg_sky("#ffd6a5", "#ffadad", 3, sun=(900, 520)), fn=s2, h="Todo el día", sub="de pie = aplastados"),
    dict(bg=bg_sky("#240046", "#3c096c", 4, moon=(900, 560), stars=True), fn=s3, h="Al dormir", sub="se recargan"),
    dict(bg=bg_sky("#ffafcc", "#ffe5d9", 5, sun=(940, 560)), fn=s4, h="¿Y tú?", sub="Comenta y sígueme"),
]

META = dict(
    title="Por la mañana mides 1 cm más que de noche",
    thumb="+1 CM AL DESPERTAR",
    description="Eres más alto por la mañana que por la noche: los discos entre tus vértebras se aplastan y pierden "
                "líquido durante el día, y al dormir tumbado se vuelven a hinchar. La diferencia suele ser de alrededor "
                "de un centímetro y puede llegar a unos dos. ¿Te vas a medir esta noche? "
                "#shorts #cuerpohumano #curiosidades #datoscuriosos #sabiasque",
    tags=["más alto por la mañana", "cuerpo humano", "columna vertebral", "discos intervertebrales", "altura",
          "curiosidades del cuerpo", "dato loco", "datos curiosos", "sabías que", "shorts"],
    made_for_kids=False,
    pinned="Mídete al despertar y antes de dormir y comenta cuántos milímetros pierdes 📏 "
           "Esta noche, Dato loco #26. ¡Sígueme para no perdértelo!",
    related="Dato loco #3: Al nacer tenías casi 100 huesos más que ahora (0003-bebe-300-huesos)",
)

facts = [
    ("Somos más altos por la mañana que por la noche: alrededor de 1 cm, hasta unos 2 cm",
     "Universidad de Mánchester ('Back pain link to 24-hour body clock revealed', hasta 2 cm); "
     "Indiana Public Media, A Moment of Science ('Overnight Results'); estudio de RM presentado en la RSNA (~17 mm) "
     "— consultadas el 23/12/2026",
     "verificado"),
    ("La causa son los discos intervertebrales: bajo la carga de estar de pie pierden líquido y altura; tumbados "
     "se rehidratan y se expanden",
     "Universidad de Mánchester; PubMed 19937492 (pérdida de altura diurna, gran parte en la primera hora tras levantarse) "
     "— 23/12/2026",
     "verificado"),
]
