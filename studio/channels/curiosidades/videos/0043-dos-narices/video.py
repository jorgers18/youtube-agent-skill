"""DATO LOCO #43 — Pruébalo ahora: la ilusión de Aristóteles. Cruza el dedo corazón sobre el índice, cierra los ojos y
frota la punta de la nariz entre las dos yemas: casi todo el mundo nota DOS narices. Con los dedos normales, los lados de
fuera del índice y del corazón nunca tocan a la vez el mismo objeto; el cerebro no tiene en cuenta que están cruzados y
"calcula" dos objetos. La describió Aristóteles (siglo IV a. C.). Funciona también con una canica o un lápiz.

Ganchos candidatos (CRECIMIENTO.md §11-13: TU CUERPO + PRUÉBALO AHORA, lo que mejor funciona):
  1. "Pruébalo ahora: vas a tener dos narices."      (reto + imposible, 39 caracteres)   <- ELEGIDO
  2. "Cruza los dedos y tendrás dos narices."        (menos urgente)
  3. "Tu cerebro cree que tienes dos narices."       (sin reto)
Bucle: la última frase acaba en "porque" -> "Pruébalo ahora...". La escena final vuelve a la imagen del gancho y la barra
del museo (50/75, ¡SALA 1 ABIERTA!) desaparece en los últimos 0,35 s.
Duración objetivo: 18-24 s, 5 frases.
"""
import math
from core import ease, wt, confetti_fall
import art

SUBS, GOAL = 50, 75  # suscriptores del canal (01/01/2027) / meta de la sala 2

TAG = "DATO LOCO #43"

LINES = [
    "Pruébalo ahora: vas a tener dos narices.",
    "Cruza el dedo corazón sobre el índice, cierra los ojos y frótate la punta de la nariz con las dos yemas.",
    "Notas dos narices, porque tu cerebro no sabe que tus dedos están cruzados.",
    "Esos dos lados nunca tocan la misma cosa, así que cree que hay dos. Ya lo contó Aristóteles.",
    "¡Somos cincuenta! Esta noche abrimos la primera sala del museo: comenta un dato. Sígueme, porque",
]

FONT = 'font-family="DejaVu Sans" font-weight="bold" text-anchor="middle"'


def wa(W, keys, default):
    for k in keys:
        s = wt(W, k, None)
        if s is not None:
            return s
    return default


def bg_soft(c1, c2, seed=1):
    o = [f'<defs><linearGradient id="g43_{seed}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c1}"/>'
         f'<stop offset="1" stop-color="{c2}"/></linearGradient></defs><rect width="1080" height="1920" fill="url(#g43_{seed})"/>']
    for i in range(14):
        x, y, r = (i * 293 + seed * 41) % 1080, (i * 211 + seed * 67) % 1920, 20 + (i * 13) % 40
        o.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" opacity=".18"/>')
    return "".join(o)


def card(x, y, k, txt, fill="#fff", col="#111", fs=60, w=300):
    return (f'<g transform="translate({x},{y}) scale({k:.2f})"><rect x="{-w / 2}" y="-60" width="{w}" height="110" rx="26" '
            f'fill="{fill}" stroke="#111" stroke-width="6"/><text y="18" {FONT} font-size="{fs}" fill="{col}">{txt}</text></g>')


def museum_bar(t, t0, y=1000):
    """Cierre: barra del museo 50/75 + '¡SALA 1 ABIERTA!' + '¡Comenta un dato y sales en el museo!'."""
    k = ease((t - t0) / 0.35)
    fw = 884 * (SUBS / GOAL) * ease((t - t0) / 0.8)
    return (f'<g transform="translate(540,{y}) scale({0.4 + 0.6 * k:.2f}) translate(-540,{-y})">'
            f'<rect x="60" y="{y - 230}" width="960" height="500" rx="34" fill="#14161f" stroke="#4cc9f0" stroke-width="10"/>'
            f'<text x="540" y="{y - 150}" {FONT} font-size="72" fill="#80ed99">¡SALA 1 ABIERTA!</text>'
            f'<text x="540" y="{y - 80}" {FONT} font-size="40" fill="#ffffff">EL MUSEO DEL DATO LOCO</text>'
            f'<rect x="90" y="{y - 40}" width="900" height="90" rx="45" fill="#262a3b" stroke="#ffffff" stroke-width="6"/>'
            f'<rect x="98" y="{y - 32}" width="{fw:.0f}" height="74" rx="37" fill="#4cc9f0"/>'
            f'<text x="540" y="{y + 24}" {FONT} font-size="50" fill="#ffffff" stroke="#111" stroke-width="3" paint-order="stroke">'
            f'{SUBS} / {GOAL} · SALA 2</text>'
            f'<text x="540" y="{y + 140}" {FONT} font-size="56" fill="#ffd60a">¡COMENTA UN DATO</text>'
            f'<text x="540" y="{y + 220}" {FONT} font-size="56" fill="#ffd60a">Y SALES EN EL MUSEO!</text></g>')


# ---------------------------------------------------------------- dibujos propios
_UID = [0]


def uid():
    _UID[0] += 1
    return f"d43_{_UID[0]}"


def burbujas(t, seed=0):
    """Plano lejano: burbujas suaves que suben."""
    o = ['<g opacity=".30">']
    for i in range(10):
        x = (i * 137 + seed * 53) % 1080
        y = 1900 - ((t * (40 + i * 6) + i * 190) % 2000)
        o.append(f'<circle cx="{x}" cy="{y:.0f}" r="{18 + (i * 7) % 26}" fill="none" stroke="#fff" stroke-width="5"/>')
    return "".join(o) + '</g>'


def mesa(t):
    """Primer plano: borde de mesa de madera con vetas y una taza."""
    i = uid()
    steam = "".join(f'<path d="M{880 + d} {1660 - 20 * math.sin(t * 3 + d)} q20 -40 0 -80 q-20 -40 0 -80" fill="none" '
                    f'stroke="#fff" stroke-width="8" opacity=".45"/>' for d in (-20, 20))
    return (f'<defs><linearGradient id="{i}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#c68b59"/>'
            f'<stop offset="1" stop-color="#6f4518"/></linearGradient></defs>'
            + art.toon(f'<rect x="-20" y="1780" width="1120" height="180" fill="url(#{i})"/>'
                       '<path d="M0 1830 Q300 1815 600 1835 T1080 1825" fill="none" stroke="#8b5a2b" stroke-width="6"/>'
                       '<rect x="820" y="1680" width="130" height="110" rx="18" fill="#e63946"/>'
                       '<path d="M950 1705 q45 0 45 35 q0 35 -45 35" fill="none" stroke="#e63946" stroke-width="16"/>')
            + steam)


def cara(x, y, k, t=0.0, cerrados=False, narices=1.0, rub=0.0):
    """Cara grande con nariz protagonista. narices (0-1): aparece la segunda nariz 'fantasma'."""
    i, j = uid(), uid()
    blink = 1.0 if (t % 3.0) > 0.12 else 0.15
    o = [f'<defs><radialGradient id="{i}" cx=".38" cy=".32" r=".8"><stop offset="0" stop-color="#ffe2c4"/>'
         f'<stop offset=".65" stop-color="#f2c9a0"/><stop offset="1" stop-color="#c98a5e"/></radialGradient>'
         f'<radialGradient id="{j}" cx=".35" cy=".3" r=".8"><stop offset="0" stop-color="#ffd2b0"/>'
         f'<stop offset="1" stop-color="#d9895a"/></radialGradient></defs>']
    g = ['<path d="M-250 -60 Q-260 -330 0 -340 Q260 -330 250 -60 Q250 260 0 300 Q-250 260 -250 -60 Z" '
         f'fill="url(#{i})"/>',
         '<ellipse cx="-262" cy="10" rx="34" ry="60" fill="#e8b48a"/><ellipse cx="262" cy="10" rx="34" ry="60" fill="#e8b48a"/>',
         '<path d="M-250 -90 Q-270 -390 0 -385 Q270 -390 250 -90 Q210 -240 70 -255 Q-50 -215 -250 -90 Z" fill="#2b2d42"/>',
         '<path d="M-160 -300 Q-60 -350 40 -325" fill="none" stroke="#4a4e69" stroke-width="10"/>']
    o.append(art.toon("".join(g)))
    for ex in (-110, 110):
        if cerrados:
            o.append(f'<path d="M{ex - 70} -40 Q{ex} 0 {ex + 70} -40" fill="none" stroke="#1a1420" stroke-width="10" '
                     'stroke-linecap="round"/>')
        else:
            o.append(f'<ellipse cx="{ex}" cy="-40" rx="72" ry="{56 * blink:.0f}" fill="#fff" stroke="#1a1420" stroke-width="7"/>')
            if blink > 0.5:
                o.append(f'<circle cx="{ex}" cy="-34" r="32" fill="#3a86ff" stroke="#1a1420" stroke-width="5"/>'
                         f'<circle cx="{ex}" cy="-34" r="14" fill="#111"/><circle cx="{ex - 11}" cy="-46" r="8" fill="#fff"/>')
        o.append(f'<path d="M{ex - 70} -135 Q{ex} -170 {ex + 70} -135" fill="none" stroke="#2b2d42" stroke-width="16" '
                 'stroke-linecap="round"/>')
    nose = (f'<path d="M-10 -10 Q-70 90 -60 120 Q-30 150 0 140 Q30 150 60 120 Q70 90 10 -10 Z" fill="url(#{j})"/>'
            '<ellipse cx="-24" cy="128" rx="11" ry="7" fill="#8a4b2a"/><ellipse cx="24" cy="128" rx="11" ry="7" fill="#8a4b2a"/>'
            '<ellipse cx="-14" cy="60" rx="9" ry="22" fill="#fff" opacity=".55"/>')
    if narices > 0:
        sh = 95 * ease(narices) + 6 * math.sin(t * 9)
        o.append(f'<g transform="translate({sh:.0f},6)" opacity="{0.55 * ease(narices):.2f}">{nose}</g>')
    o.append(art.toon(nose, ow=3))
    o.append('<path d="M-80 200 Q0 250 80 200" fill="#8a1c2b" stroke="#1a1420" stroke-width="7"/>'
             '<ellipse cx="-170" cy="90" rx="40" ry="22" fill="#ff8fab" opacity=".5"/>'
             '<ellipse cx="170" cy="90" rx="40" ry="22" fill="#ff8fab" opacity=".5"/>')
    return f'<g transform="translate({x + rub:.0f},{y:.0f}) scale({k:.2f})">{"".join(o)}</g>'


def dedo(x0, y0, w, L, ang, grad):
    """Un dedo estirado hacia arriba desde su base (x0, y0), girado ang grados, con uña y arrugas."""
    return (f'<g transform="rotate({ang:.1f} {x0} {y0})">'
            f'<rect x="{x0 - w / 2}" y="{y0 - L}" width="{w}" height="{L + 30}" rx="{w / 2}" fill="url(#{grad})"/>'
            f'<rect x="{x0 - w / 2 + 14}" y="{y0 - L + 12}" width="{w - 28}" height="46" rx="16" fill="#ffe8ef" '
            'stroke="#c98a5e" stroke-width="3"/>'
            f'<path d="M{x0 - 16} {y0 - L * 0.55} h32 M{x0 - 14} {y0 - L * 0.5} h28" stroke="#b9774f" stroke-width="4"/>'
            '</g>')


def mano(x, y, k, t=0.0, cruce=1.0, rot=0.0):
    """Mano grande con el corazón cruzado sobre el índice. cruce (0-1) anima el cruce de dedos."""
    g = uid()
    c = ease(cruce)
    defs = (f'<defs><linearGradient id="{g}" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#ffe2c4"/>'
            f'<stop offset=".6" stop-color="#f2c9a0"/><stop offset="1" stop-color="#c98a5e"/></linearGradient></defs>')
    palm = (f'<path d="M-130 -40 Q-140 200 -60 260 L80 260 Q150 200 140 -40 Z" fill="url(#{g})"/>'
            '<rect x="-80" y="240" width="170" height="160" rx="30" fill="#4361ee"/>'
            '<path d="M-80 300 h170" stroke="#3a0ca3" stroke-width="8"/>'
            f'<rect x="-175" y="20" width="70" height="170" rx="35" fill="url(#{g})" transform="rotate(35 -140 110)"/>')
    folded = "".join(f'<ellipse cx="{cx}" cy="-30" rx="38" ry="44" fill="url(#{g})"/>' for cx in (60, 112))
    idx = dedo(-70, -20, 74, 300, 9 * c, g)
    mid = dedo(5, -20, 78, 330, -27 * c, g)
    body = defs + palm + folded + idx + mid
    wob = 3 * math.sin(t * 4)
    return f'<g transform="translate({x:.0f},{y:.0f}) rotate({rot + wob:.1f}) scale({k:.2f})">{art.toon(body)}</g>'


def cerebro(x, y, k, t=0.0, duda=1.0):
    """Cerebro confundido con bocadillo: dos narices y '?'."""
    i = uid()
    pulse = 0.5 + 0.5 * math.sin(t * 6)
    g = (f'<defs><radialGradient id="{i}" cx=".35" cy=".3" r=".8"><stop offset="0" stop-color="#ffd6e5"/>'
         f'<stop offset="1" stop-color="#e05780"/></radialGradient></defs>'
         f'<path d="M-330 40 Q-380 -200 -150 -270 Q50 -340 220 -240 Q360 -150 330 20 Q300 110 160 110 L-200 120 '
         f'Q-310 120 -330 40 Z" fill="url(#{i})"/>'
         '<path d="M-220 -120 Q-150 -200 -60 -150 Q20 -230 110 -150 Q190 -200 250 -100 M-260 0 Q-160 -60 -40 -20 '
         'Q60 -80 180 -20" fill="none" stroke="#a4133c" stroke-width="9"/>'
         '<rect x="-20" y="110" width="70" height="200" rx="30" fill="#ffafcc"/>'
         '<ellipse cx="-110" cy="-40" rx="34" ry="40" fill="#fff"/><ellipse cx="90" cy="-40" rx="34" ry="40" fill="#fff"/>'
         '<circle cx="-100" cy="-30" r="16" fill="#111"/><circle cx="80" cy="-50" r="16" fill="#111"/>'
         '<path d="M-60 60 q30 -20 60 0 q30 20 60 0" fill="none" stroke="#1a1420" stroke-width="8"/>')
    kk = ease(duda)
    nz = ('<path d="M-10 -10 Q-60 80 -50 105 Q-25 130 0 122 Q25 130 50 105 Q60 80 10 -10 Z" fill="#f2b28a" '
          'stroke="#1a1420" stroke-width="6"/>')
    bub = (f'<g transform="translate(0,-520) scale({kk:.2f})">'
           '<ellipse rx="380" ry="190" fill="#fff" stroke="#1a1420" stroke-width="8"/>'
           '<circle cx="-60" cy="230" r="30" fill="#fff" stroke="#1a1420" stroke-width="6"/>'
           f'<g transform="translate(-170,-70)">{nz}</g><g transform="translate(20,-70)">{nz}</g>'
           f'<text x="230" y="60" {FONT} font-size="190" fill="#e63946" stroke="#111" stroke-width="6" '
           f'paint-order="stroke">?</text></g>')
    glow = f'<circle r="{360 + 20 * pulse:.0f}" fill="#ffd60a" opacity="{0.10 + 0.08 * pulse:.2f}"/>'
    return (f'<g transform="translate({x:.0f},{y:.0f}) scale({k:.2f}) rotate({4 * math.sin(t * 2):.1f})">'
            f'{glow}{art.toon(g)}{bub}</g>')


def aristoteles(x, y, k, t=0.0):
    """Busto de mármol de Aristóteles con barba rizada y peana con placa."""
    i = uid()
    g = (f'<defs><radialGradient id="{i}" cx=".35" cy=".3" r=".9"><stop offset="0" stop-color="#ffffff"/>'
         f'<stop offset=".7" stop-color="#dee2e6"/><stop offset="1" stop-color="#8d99ae"/></radialGradient></defs>'
         f'<rect x="-170" y="230" width="340" height="230" rx="10" fill="url(#{i})"/>'
         f'<path d="M-230 240 Q-200 110 0 100 Q200 110 230 240 Z" fill="url(#{i})"/>'
         f'<ellipse cx="0" cy="-60" rx="140" ry="170" fill="url(#{i})"/>'
         f'<path d="M-130 0 Q-150 180 0 200 Q150 180 130 0 Q90 60 0 50 Q-90 60 -130 0 Z" fill="url(#{i})"/>'
         + "".join(f'<circle cx="{cx}" cy="{cy}" r="22" fill="none" stroke="#adb5bd" stroke-width="5"/>'
                   for cx, cy in ((-80, 80), (-30, 130), (30, 130), (80, 80), (0, 170), (-100, 20), (100, 20)))
         + '<path d="M-130 -140 Q0 -270 130 -140" fill="none" stroke="#adb5bd" stroke-width="12"/>'
           '<path d="M-90 -80 q30 -14 60 0 M30 -80 q30 -14 60 0" fill="none" stroke="#6c757d" stroke-width="8"/>'
           '<path d="M-10 -60 q-20 60 10 70" fill="none" stroke="#adb5bd" stroke-width="7"/>'
           '<rect x="-130" y="300" width="260" height="70" rx="8" fill="#c9a227" stroke="#7a5c00" stroke-width="5"/>')
    label = f'<text x="0" y="348" {FONT} font-size="38" fill="#2b1d00">ARISTÓTELES</text>'
    return (f'<g transform="translate({x:.0f},{y + 6 * math.sin(t * 2):.0f}) scale({k:.2f})">'
            '<ellipse cx="0" cy="470" rx="230" ry="36" fill="#000" opacity=".25"/>'
            f'{art.toon(g)}{label}</g>')


def bola(x, y, r, col):
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="{col}" stroke="#1a1420" stroke-width="6"/>'
            f'<circle cx="{x - r * 0.35:.0f}" cy="{y - r * 0.35:.0f}" r="{r * 0.25:.0f}" fill="#fff" opacity=".7"/>')


def hook_image(t):
    rub = 10 * math.sin(t * 9)
    return (burbujas(t) + cara(540, 760, 1.25, t, cerrados=True, narices=1.0)
            + mano(540 + rub, 1250, 1.0, t, cruce=1.0) + mesa(t)
            + card(540, 1560, 1, "¡2 NARICES!", "#e63946", "#fff", 64, 560))


# ---------------------------------------------------------------- escenas
def s0(t, a, W, D):  # gancho: cara enorme con dos narices y la mano cruzada debajo
    return hook_image(t)


def s1(t, a, W, D):  # instrucciones: cruza, cierra los ojos, frota
    tc = wa(W, ["cierra"], D * 0.35)
    tf = wa(W, ["frótate"], D * 0.6)
    if t < tc:
        cr = ease(t / 0.9)
        out = burbujas(t, 2) + mano(540, 1250, 1.45, t, cruce=cr) + mesa(t)
        out += card(540, 1640, 1, "CRUZA LOS DEDOS", "#ffd60a", "#111", 56, 640)
        return out
    rub = 12 * math.sin(t * 10) if t >= tf else 0.0
    out = burbujas(t, 2) + cara(540, 760, 1.25, t, cerrados=True, narices=0.0)
    out += mano(540 + rub, 1250, 1.0, t, cruce=1.0) + mesa(t)
    out += card(540, 1560, 1, "FROTA LA NARIZ" if t >= tf else "CIERRA LOS OJOS", "#ffd60a", "#111", 56, 640)
    return out


def s2(t, a, W, D):  # el cerebro no sabe que están cruzados
    tb = wa(W, ["cerebro"], D * 0.4)
    out = burbujas(t, 3) + cerebro(540, 1300, 1.1, t, duda=(t - tb) / 0.4 if t >= tb else 0.0)
    out += card(540, 1760, 1, "¿DOS NARICES?" if t >= tb else "NOTAS DOS", "#fff", "#111", 56, 640)
    return out


def s3(t, a, W, D):  # por qué: dedos normales vs cruzados + Aristóteles
    ta = wa(W, ["Aristóteles."], D * 0.75)
    if t < ta:
        k2 = ease((t - 0.8) / 0.4)
        out = burbujas(t, 4)
        out += mano(300, 1250, 1.0, t, cruce=0.0) + bola(300 - 150, 880, 60, "#4cc9f0") + bola(300 + 150, 860, 60, "#4cc9f0")
        out += (f'<text x="300" y="720" {FONT} font-size="54" fill="#fff" stroke="#111" stroke-width="6" '
                'paint-order="stroke">NORMAL: 2</text>')
        if k2 > 0:
            out += (f'<g opacity="{k2:.2f}">' + mano(790, 1250, 1.0, t, cruce=1.0) + bola(790, 870, 60, "#ffd60a")
                    + f'<text x="790" y="720" {FONT} font-size="54" fill="#fff" stroke="#111" stroke-width="6" '
                    'paint-order="stroke">CRUZADOS: ¿2?</text></g>')
        out += card(540, 1760, 1, "EL CEREBRO CUENTA DOS", "#80ed99", "#111", 54, 820)
        return out
    out = burbujas(t, 4) + aristoteles(540, 1050, 1.35, t)
    out += card(540, 1760, ease((t - ta) / 0.3), "SIGLO IV ANTES DE CRISTO", "#80ed99", "#111", 50, 820)
    return out


def s4(t, a, W, D):  # CTA + barra del museo; bucle: termina en la imagen del gancho
    tc = wa(W, ["Somos", "somos"], 0.0)
    out = confetti_fall(t, 43, 40) + hook_image(t)
    if t < D - 0.35:
        out += museum_bar(t, tc, y=1000)
    return out


SCENES = [
    dict(bg=bg_soft("#3a0ca3", "#f72585", 1), fn=s0, big="NARIZ", h="pruébalo ahora"),
    dict(bg=bg_soft("#023e8a", "#48cae4", 2), fn=s1, h="Cruza los dedos", sub="y cierra los ojos"),
    dict(bg=bg_soft("#7209b7", "#f72585", 3), fn=s2, h="Tu cerebro", sub="se lía"),
    dict(bg=bg_soft("#2d6a4f", "#95d5b2", 4), fn=s3, h="¿Por qué?", sub="dedos cruzados"),
    dict(bg=bg_soft("#3a0ca3", "#f72585", 5), fn=s4, big="NARIZ", h="pruébalo ahora"),
]

META = dict(
    title="Pruébalo ahora: vas a tener dos narices",
    thumb="¿DOS NARICES?",
    description="Pruébalo: cruza el dedo corazón sobre el índice, cierra los ojos y frota la punta de la nariz entre las "
                "dos yemas. Casi todo el mundo nota dos narices. Es la ilusión de Aristóteles: con los dedos normales, el "
                "lado de fuera del índice y el del corazón nunca tocan a la vez el mismo objeto, así que el cerebro, que "
                "no tiene en cuenta que los has cruzado, interpreta que hay dos. Funciona también con una canica o un "
                "lápiz. Ya la describió Aristóteles hace más de 2.300 años.\n\n"
                "¡Somos 50! Esta noche abrimos la primera sala de EL MUSEO DEL DATO LOCO. Comenta un dato: si es verdad, "
                "el próximo vídeo puede ser el tuyo.\n"
                "#shorts #pruebalo #ilusion #cerebro #nariz #curiosidades #datoscuriosos",
    tags=["ilusión de Aristóteles", "dos narices", "cruzar los dedos", "ilusión táctil", "cerebro", "pruébalo",
          "cuerpo humano", "dato loco", "datos curiosos", "shorts"],
    made_for_kids=False,
    pinned="¿Has notado las dos narices? 👃👃 Esta noche, abrimos la primera sala del Museo. Comenta un dato",
    related="Dato loco #41: Pruébalo ahora: tu anular no se levanta (0041-anular-no-se-levanta)",
)

facts = [
    ("Ilusión de Aristóteles: con el dedo corazón cruzado sobre el índice, un objeto único (la nariz, una canica, un "
     "lápiz) tocado por los dos lados de fuera se siente como dos objetos; más fuerte con los ojos cerrados; recogida "
     "ya por Aristóteles",
     "Scientific American, 'Touching Illusions' (Martinez-Conde y Macknik, dic. 2007); Illusions Index "
     "(illusionsindex.org/i/80-aristotle); Hanover College ISLE 'Aristotle's illusion' — consultadas el 01/01/2027",
     "verificado"),
    ("Explicación: en la postura normal esos dos lados de los dedos no pueden tocar a la vez un solo objeto, y el "
     "cerebro no corrige la posición cruzada, así que interpreta dos objetos",
     "Scientific American (2007); Gustavus Adolphus College, Psychological Science blog (09/04/2020); Popular Science "
     "— 01/01/2027. Matiz: no le funciona a todo el mundo, por eso 'casi todo el mundo' en la descripción",
     "verificado"),
]
