"""DATO LOCO #42 — No puedes ver tus ojos moverse en el espejo: si miras un ojo y luego el otro, parecen quietos. Durante
cada movimiento rápido del ojo (sacada) el cerebro reduce la visión (supresión o enmascaramiento sacádico) para que el
mundo no parezca temblar. Descrito por Erdmann y Dodge en 1898. En un vídeo con el móvil sí se ve, porque la imagen llega
con un pequeño retraso, cuando la sacada ya ha terminado.

Ganchos candidatos (CRECIMIENTO.md §11-13: TU CUERPO + PRUÉBALO, comprobable en el momento):
  1. "No puedes ver tus ojos moverse en el espejo."   (imposible + reto, 44 caracteres)   <- ELEGIDO
  2. "Tu cerebro te deja ciego varias veces por segundo." (más largo y exagerado)
  3. "Mírate al espejo: tus ojos no se mueven."          (menos claro)
Bucle: la última frase acaba en "porque" -> "No puedes ver...". La escena final vuelve a la imagen del gancho y la barra del
museo desaparece en los últimos 0,35 s. Se publica en Nochevieja: cierre con "¡Feliz año!".
Duración objetivo: 18-24 s, 5 frases.
"""
import math
from core import ease, wt, confetti_fall
import art

SUBS, GOAL = 48, 50  # suscriptores del canal (31/12/2026) / meta de la 1.ª sala

TAG = "DATO LOCO #42"

LINES = [
    "No puedes ver tus ojos moverse en el espejo.",
    "Pruébalo: mírate a un ojo y luego al otro. Parecen quietos, aunque se han movido.",
    "Tu cerebro apaga la vista en cada salto del ojo para que el mundo no tiemble.",
    "En un vídeo con el móvil sí los verás moverse, porque la imagen llega con retraso.",
    "¡Feliz año! Faltan dos para abrir el museo: comenta un dato. Sígueme, porque",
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
_UID = [0]


def uid():
    _UID[0] += 1
    return f"d42_{_UID[0]}"


def azulejos(t):
    """Plano lejano: pared de baño con azulejos y un destello que pasa."""
    o = ['<g opacity=".35">']
    for r in range(9):
        for c in range(6):
            o.append(f'<rect x="{c * 190 - 20}" y="{r * 190 + 300}" width="180" height="180" rx="12" fill="#e0fbfc" '
                     f'stroke="#1a1420" stroke-width="4"/>')
    x = (t * 300) % 1400 - 200
    o.append(f'<path d="M{x:.0f} 300 L{x + 80:.0f} 300 L{x - 220:.0f} 2000 L{x - 300:.0f} 2000 Z" fill="#fff" opacity=".5"/>')
    o.append('</g>')
    return "".join(o)


def lavabo(t):
    """Primer plano: lavabo con grifo y gota que cae."""
    i = uid()
    gy = 1560 + (t * 260) % 160
    return (f'<defs><linearGradient id="{i}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffffff"/>'
            f'<stop offset="1" stop-color="#a9c6d6"/></linearGradient></defs>'
            + art.toon(f'<path d="M60 1660 L1020 1660 Q1000 1940 540 1950 Q80 1940 60 1660 Z" fill="url(#{i})"/>'
                       '<rect x="500" y="1500" width="80" height="120" rx="20" fill="#adb5bd"/>'
                       '<rect x="470" y="1490" width="200" height="50" rx="25" fill="#ced4da"/>'
                       '<ellipse cx="540" cy="1700" rx="300" ry="40" fill="#7fa8bd"/>')
            + f'<ellipse cx="640" cy="{gy:.0f}" rx="12" ry="18" fill="#4cc9f0" stroke="#1a1420" stroke-width="4"/>')


def cara(x, y, k, t=0.0, mira=0.0, borroso=0.0, cejas=0.0):
    """Cara grande (protagonista). mira: -1 (izquierda) .. 1 (derecha) posición de las pupilas.
    borroso (0-1): rastro de movimiento de las pupilas. cejas: sorpresa."""
    i, j = uid(), uid()
    blink = 1.0 if (t % 3.2) > 0.12 else 0.15
    o = [f'<defs><radialGradient id="{i}" cx=".38" cy=".32" r=".8"><stop offset="0" stop-color="#ffe2c4"/>'
         f'<stop offset=".65" stop-color="#f2c9a0"/><stop offset="1" stop-color="#c98a5e"/></radialGradient>'
         f'<radialGradient id="{j}" cx=".35" cy=".35" r=".7"><stop offset="0" stop-color="#7ec8e3"/>'
         f'<stop offset="1" stop-color="#1d4e89"/></radialGradient></defs>']
    g = []
    g.append(f'<path d="M-250 -60 Q-260 -330 0 -340 Q260 -330 250 -60 Q250 260 0 300 Q-250 260 -250 -60 Z" fill="url(#{i})"/>')
    g.append('<ellipse cx="-262" cy="10" rx="34" ry="60" fill="#e8b48a"/><ellipse cx="262" cy="10" rx="34" ry="60" fill="#e8b48a"/>')
    g.append('<path d="M-250 -90 Q-270 -380 0 -380 Q270 -380 250 -90 Q200 -250 60 -250 Q-60 -200 -250 -90 Z" fill="#3d2618"/>')
    g.append('<path d="M-150 -300 Q-60 -350 40 -320" fill="none" stroke="#6b4530" stroke-width="10"/>')
    o.append(art.toon("".join(g)))
    for ex in (-110, 110):
        o.append(f'<ellipse cx="{ex}" cy="-40" rx="80" ry="{62 * blink:.0f}" fill="#fff" stroke="#1a1420" stroke-width="7"/>')
        if blink > 0.5:
            px = ex + 38 * mira
            if borroso > 0:
                for s in range(4):
                    o.append(f'<circle cx="{px - 38 * mira * (s + 1) * 0.45:.0f}" cy="-40" r="34" fill="#1d4e89" '
                             f'opacity="{borroso * (0.35 - s * 0.08):.2f}"/>')
            o.append(f'<circle cx="{px:.0f}" cy="-40" r="36" fill="url(#{j})" stroke="#1a1420" stroke-width="5"/>'
                     f'<circle cx="{px:.0f}" cy="-40" r="16" fill="#111"/>'
                     f'<circle cx="{px - 12:.0f}" cy="-54" r="9" fill="#fff"/>')
        o.append(f'<path d="M{ex - 70} {-130 - 30 * cejas:.0f} Q{ex} {-160 - 30 * cejas:.0f} {ex + 70} {-130 - 30 * cejas:.0f}" '
                 'fill="none" stroke="#3d2618" stroke-width="16" stroke-linecap="round"/>')
    o.append('<path d="M0 0 Q-24 70 -8 90 Q10 96 26 86" fill="none" stroke="#b9774f" stroke-width="8"/>'
             '<path d="M-80 160 Q0 210 80 160" fill="#8a1c2b" stroke="#1a1420" stroke-width="7"/>'
             '<ellipse cx="-170" cy="80" rx="40" ry="22" fill="#ff8fab" opacity=".5"/>'
             '<ellipse cx="170" cy="80" rx="40" ry="22" fill="#ff8fab" opacity=".5"/>')
    return f'<g transform="translate({x:.0f},{y:.0f}) scale({k:.2f})">{"".join(o)}</g>'


def espejo(x, y, k, t=0.0, mira=0.0, borroso=0.0, cejas=0.0):
    """Espejo ovalado con marco dorado, reflejo de vidrio y la cara dentro."""
    i, c = uid(), uid()
    sway = 5 * math.sin(t * 1.8)
    frame = (f'<defs><linearGradient id="{i}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ffe066"/>'
             f'<stop offset=".5" stop-color="#d4a017"/><stop offset="1" stop-color="#7a5a00"/></linearGradient>'
             f'<clipPath id="{c}"><ellipse cx="0" cy="0" rx="400" ry="520"/></clipPath></defs>'
             f'<ellipse cx="0" cy="0" rx="450" ry="570" fill="url(#{i})"/>'
             + "".join(f'<circle cx="{450 * math.cos(a / 8 * math.pi * 2):.0f}" cy="{570 * math.sin(a / 8 * math.pi * 2):.0f}" '
                       'r="18" fill="#fff3b0" stroke="#7a5a00" stroke-width="4"/>' for a in range(8)))
    glass = (f'<g clip-path="url(#{c})"><rect x="-400" y="-520" width="800" height="1040" fill="#bde0fe"/>'
             + cara(0, 80, 1.2, t, mira, borroso, cejas)
             + f'<path d="M-300 -520 L-150 -520 L-400 {-100 + 40 * math.sin(t):.0f} L-400 -300 Z" fill="#fff" opacity=".35"/>'
             '</g>')
    return (f'<g transform="translate({x:.0f},{y + sway:.0f}) scale({k:.2f})">'
            '<ellipse cx="0" cy="620" rx="380" ry="50" fill="#000" opacity=".25"/>'
            + art.toon(frame, ow=5) + glass + '</g>')


def cerebro_off(x, y, k, t=0.0, off=0.0):
    """Cerebro con interruptor: off (0-1) apaga la 'cámara' del ojo."""
    i = uid()
    pulse = 0.5 + 0.5 * math.sin(t * 7)
    g = (f'<defs><radialGradient id="{i}" cx=".35" cy=".3" r=".8"><stop offset="0" stop-color="#ffd6e5"/>'
         f'<stop offset="1" stop-color="#e05780"/></radialGradient></defs>'
         f'<path d="M-330 40 Q-380 -200 -150 -270 Q50 -340 220 -240 Q360 -150 330 20 Q300 110 160 110 L-200 120 '
         f'Q-310 120 -330 40 Z" fill="url(#{i})"/>'
         '<path d="M-220 -120 Q-150 -200 -60 -150 Q20 -230 110 -150 Q190 -200 250 -100 M-260 0 Q-160 -60 -40 -20 '
         'Q60 -80 180 -20" fill="none" stroke="#a4133c" stroke-width="9"/>'
         '<path d="M60 110 Q40 220 160 230 Q290 230 300 120 Q260 80 160 110 Z" fill="#ff8fab"/>'
         '<rect x="-20" y="110" width="70" height="200" rx="30" fill="#ffafcc"/>')
    a = ease(off)
    sw = (f'<g transform="translate(0,-470)"><rect x="-120" y="-80" width="240" height="160" rx="40" '
          f'fill="{"#e63946" if a > 0.5 else "#80ed99"}" stroke="#1a1420" stroke-width="8"/>'
          f'<circle cx="{-60 + 120 * a:.0f}" cy="0" r="62" fill="#fff" stroke="#1a1420" stroke-width="8"/>'
          f'<text y="150" {FONT} font-size="54" fill="#fff" stroke="#111" stroke-width="5" paint-order="stroke">'
          f'{"VISTA OFF" if a > 0.5 else "VISTA ON"}</text></g>')
    glow = f'<circle r="{360 + 20 * pulse:.0f}" fill="#ffd60a" opacity="{0.10 + 0.08 * pulse:.2f}"/>'
    return f'<g transform="translate({x:.0f},{y:.0f}) scale({k:.2f})">{glow}{art.toon(g)}{sw}</g>'


def movil(x, y, k, t=0.0):
    """Móvil grabando: en la pantalla la cara con los ojos que sí se mueven, punto REC."""
    i, c = uid(), uid()
    mira = math.sin(t * 3.5)
    body = (f'<defs><linearGradient id="{i}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#495057"/>'
            f'<stop offset="1" stop-color="#111"/></linearGradient>'
            f'<clipPath id="{c}"><rect x="-230" y="-420" width="460" height="840" rx="40"/></clipPath></defs>'
            f'<rect x="-260" y="-460" width="520" height="920" rx="70" fill="url(#{i})"/>'
            '<rect x="-40" y="-445" width="80" height="16" rx="8" fill="#222"/>'
            '<rect x="262" y="-250" width="14" height="110" rx="6" fill="#343a40"/>')
    rec_on = (t * 2) % 1 < 0.6
    screen = (f'<g clip-path="url(#{c})"><rect x="-230" y="-420" width="460" height="840" fill="#bde0fe"/>'
              + cara(0, 60, 0.85, t, mira, borroso=0.0)
              + (f'<circle cx="-170" cy="-370" r="18" fill="#e63946"/>' if rec_on else '')
              + f'<text x="-110" y="-356" font-family="DejaVu Sans" font-weight="bold" font-size="36" fill="#e63946">REC</text>'
              '</g>')
    return (f'<g transform="translate({x:.0f},{y:.0f}) scale({k:.2f}) rotate({4 * math.sin(t * 1.5):.1f})">'
            '<ellipse cx="0" cy="500" rx="260" ry="40" fill="#000" opacity=".25"/>'
            + art.toon(body) + screen + '</g>')


def hook_image(t):
    m = 1.0 if (t % 1.6) < 0.8 else -1.0
    return (azulejos(t) + espejo(540, 1080, 1.0, t, mira=m) + lavabo(t)
            + card(540, 1840, 1, "¡PARECEN QUIETOS!", "#e63946", "#fff", 60, 720))


# ---------------------------------------------------------------- escenas
def s0(t, a, W, D):  # gancho: espejo enorme con la cara mirando un ojo y otro
    return hook_image(t)


def s1(t, a, W, D):  # pruébalo: mira un ojo y luego el otro
    to = wa(W, ["otro."], D * 0.45)
    m = -1.0 if t < to else 1.0
    out = azulejos(t) + espejo(540, 1080, 1.0, t, mira=m, cejas=1.0 if t >= to else 0.0) + lavabo(t)
    out += card(540, 1840, ease(min(1, t / 0.3)), "¡QUIETOS!" if t >= to else "UN OJO… Y EL OTRO", "#ffd60a", "#111",
                56, 760)
    return out


def s2(t, a, W, D):  # el cerebro apaga la vista en cada salto
    ta = wa(W, ["apaga"], D * 0.35)
    off = ease((t - ta) / 0.3) if t >= ta else 0.0
    off *= 1.0 if (t % 0.9) < 0.45 else 0.0  # parpadea on/off como los saltos del ojo
    out = cerebro_off(540, 1320, 1.15, t, off=off)
    out += card(540, 1840, 1, "VISTA APAGADA" if t >= ta else "TU CEREBRO", "#fff", "#111", 56, 700)
    return out


def s3(t, a, W, D):  # en vídeo sí se ven
    tr = wa(W, ["retraso."], D * 0.8)
    out = azulejos(t) + movil(540, 1250, 1.15, t)
    out += card(540, 1840, 1, "LLEGA CON RETRASO" if t >= tr else "¡EN VÍDEO SÍ!", "#80ed99", "#111", 56, 760)
    return out


def s4(t, a, W, D):  # CTA + barra del museo; bucle: termina en la imagen del gancho
    tc = wa(W, ["Faltan", "faltan"], 0.0)
    out = confetti_fall(t, 42, 40) + hook_image(t)
    if t < D - 0.35:
        out += museum_bar(t, tc, y=1000)
    return out


SCENES = [
    dict(bg=bg_soft("#03045e", "#00b4d8", 1), fn=s0, big="OJOS", h="no los ves moverse"),
    dict(bg=bg_soft("#3a0ca3", "#4cc9f0", 2), fn=s1, h="Pruébalo", sub="un ojo y luego el otro"),
    dict(bg=bg_soft("#7209b7", "#f72585", 3), fn=s2, h="Tu cerebro", sub="apaga la vista"),
    dict(bg=bg_soft("#2d6a4f", "#95d5b2", 4), fn=s3, h="Con el móvil", sub="sí se ven"),
    dict(bg=bg_soft("#03045e", "#00b4d8", 5), fn=s4, big="OJOS", h="no los ves moverse"),
]

META = dict(
    title="No puedes ver tus ojos moverse en el espejo",
    thumb="MÍRATE AL ESPEJO",
    description="Pruébalo: ponte delante de un espejo, mírate un ojo y luego el otro. Tus ojos se han movido, pero no lo "
                "ves. Durante cada salto rápido del ojo (sacada), el cerebro reduce la visión (supresión sacádica) para "
                "que el mundo no parezca temblar. Lo describieron Erdmann y Dodge en 1898. Si te grabas con el móvil, sí "
                "lo verás: la imagen de la pantalla llega con un pequeño retraso, cuando el salto ya ha terminado.\n\n"
                "¡Feliz año! Comenta un dato: si es verdad, el próximo vídeo puede ser el tuyo y sales en EL MUSEO DEL "
                "DATO LOCO. ¡Faltan 2 para abrir la primera sala!\n"
                "#shorts #pruebalo #cerebro #ojos #espejo #curiosidades #datoscuriosos",
    tags=["ojos espejo", "no puedes ver tus ojos moverse", "supresión sacádica", "sacadas", "cerebro", "vista",
          "pruébalo", "cuerpo humano", "dato loco", "datos curiosos", "shorts"],
    made_for_kids=False,
    pinned="¿Te has mirado ya? 👀 ¡Feliz año! Faltan 2: comenta un dato y puede salir tu vídeo",
    related="Dato loco #36: Tienes un agujero en cada ojo (0036-agujero-en-cada-ojo)",
)

facts = [
    ("Al mirarse en un espejo y pasar la vista de un ojo al otro no se ve el movimiento de los propios ojos (un "
     "observador sí lo ve): supresión/enmascaramiento sacádico, descrito por Erdmann y Dodge (1898)",
     "Wikipedia 'Saccadic masking'; Michael Bach, 'Saccadic Suppression' (michaelbach.de); Indiana Public Media, "
     "'A Moment of Science: Saccadic suppression' (15/04/2021) — consultadas el 31/12/2026",
     "verificado"),
    ("El cerebro reduce el procesamiento visual durante la sacada para evitar la imagen borrosa / que el mundo parezca "
     "moverse; en el vídeo del móvil sí se ve porque la imagen se muestra con un pequeño retraso",
     "Wikipedia 'Saccadic masking'; cogsci.nl 'Can you see while your eyes move?'; PMC4558071 — 31/12/2026. "
     "Matiz: 'apaga la vista' simplifica (es una reducción fuerte, no total) y el motivo exacto se debate",
     "verificado"),
]
