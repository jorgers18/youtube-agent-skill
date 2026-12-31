"""DATO LOCO #41 — Pruébalo ahora: con el dedo corazón doblado bajo la palma, el anular no se levanta. Los dedos se
extienden con un músculo compartido (extensor común de los dedos) y sus tendones están unidos por bandas (juncturae
tendinum), más fuertes a los lados del anular; con el corazón doblado, su tendón tira del anular hacia abajo. El índice y
el meñique tienen además un extensor propio, por eso sí se levantan.

Ganchos candidatos (CRECIMIENTO.md §11-13: TU CUERPO + PRUÉBALO AHORA, lo que mejor funciona):
  1. "Pruébalo ahora: tu anular no se levanta."      (reto + imposible, 39 caracteres)   <- ELEGIDO
  2. "Hay un dedo que no puedes levantar."             (más vago)
  3. "Tu dedo anular está atado."                       (menos reto)
Bucle: la última frase acaba en "porque" -> "Pruébalo ahora...". La escena final vuelve a la imagen del gancho y la barra
del museo desaparece en los últimos 0,35 s.
Duración objetivo: 18-24 s, 5 frases.
"""
import math
from core import ease, wt, confetti_fall
import art

SUBS, GOAL = 48, 50  # suscriptores del canal (31/12/2026) / meta de la 1.ª sala

TAG = "DATO LOCO #41"

LINES = [
    "Pruébalo ahora: tu anular no se levanta.",
    "Pon la mano en la mesa, dobla el dedo corazón debajo e intenta levantar el anular.",
    "No puedes: su tendón está atado a los de sus vecinos con unas bandas.",
    "El índice y el meñique sí se levantan, porque tienen un músculo propio.",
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
_UID = [0]


def uid():
    _UID[0] += 1
    return f"d41_{_UID[0]}"


def mesa(y=1500):
    """Primer plano: mesa de madera con vetas y brillo (tercer plano de profundidad)."""
    i = uid()
    o = [f'<defs><linearGradient id="{i}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#c8864a"/>'
         f'<stop offset="1" stop-color="#6b3e1f"/></linearGradient></defs>',
         f'<rect x="-20" y="{y}" width="1120" height="{1940 - y}" fill="url(#{i})" stroke="#1a1420" stroke-width="8"/>',
         f'<rect x="-20" y="{y}" width="1120" height="22" fill="#e0a56b"/>']
    for j in range(6):
        yy = y + 70 + j * 70
        o.append(f'<path d="M-20 {yy} Q300 {yy - 25} 560 {yy + 10} T1100 {yy - 5}" fill="none" stroke="#5a3218" '
                 f'stroke-width="5" opacity=".55"/>')
    return "".join(o)


def dedo(x, y_base, h, ang, c1, c2, lift=0.0, uña=True, w=96):
    """Dedo visto desde arriba con degradado, nudillos y uña. lift: sube la punta (se acorta y se aclara)."""
    i = uid()
    hh = h * (1 - 0.18 * lift)
    return (f'<g transform="rotate({ang:.1f} {x} {y_base})">'
            f'<defs><linearGradient id="{i}" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{c1}"/>'
            f'<stop offset="1" stop-color="{c2}"/></linearGradient></defs>'
            f'<rect x="{x - w / 2:.0f}" y="{y_base - hh:.0f}" width="{w}" height="{hh + 40:.0f}" rx="{w / 2:.0f}" '
            f'fill="url(#{i})" stroke="#1a1420" stroke-width="8"/>'
            f'<path d="M{x - 26} {y_base - hh * 0.38:.0f} q26 10 52 0 M{x - 26} {y_base - hh * 0.66:.0f} q26 8 52 0" '
            f'fill="none" stroke="#b9774f" stroke-width="5"/>'
            + (f'<rect x="{x - 28}" y="{y_base - hh + 14:.0f}" width="56" height="64" rx="24" fill="#ffe3e0" '
               f'stroke="#c98a7a" stroke-width="4"/><ellipse cx="{x - 10}" cy="{y_base - hh + 34:.0f}" rx="9" ry="16" '
               f'fill="#fff" opacity=".8"/>' if uña else "")
            + '</g>')


def mano(x, y, k, t=0.0, strain=0.0, rayos=False, libres=0.0):
    """Mano apoyada en la mesa (vista desde arriba): corazón doblado debajo; el anular intenta subir y tiembla.
    strain (0-1): esfuerzo; rayos: tendones y bandas a la vista; libres (0-1): índice y meñique se levantan."""
    sk1, sk2 = "#f7cfa6", "#d99a6c"
    sway = 4 * math.sin(t * 2.2)
    shake = strain * 6 * math.sin(t * 40)
    o = [f'<g transform="translate({x:.0f},{y + sway:.0f}) scale({k:.2f})">']
    # sombra en la mesa
    o.append('<ellipse cx="0" cy="250" rx="380" ry="70" fill="#000" opacity=".25"/>')
    inner = []
    li = libres * (0.5 + 0.5 * math.sin(t * 7))
    # dedos: índice, (corazón doblado), anular, meñique, pulgar
    inner.append(dedo(-165, -60, 330, -10, sk1, sk2, lift=li))          # índice
    inner.append(dedo(150, -50, 300 + shake, 6, sk1, sk2, lift=0.08 * strain))  # anular
    inner.append(dedo(290, -10, 240, 18, sk1, sk2, lift=li, w=84))      # meñique
    inner.append(dedo(-300, 120, 210, -52, sk1, sk2, w=100))            # pulgar
    gi = uid()
    inner.append(f'<defs><radialGradient id="{gi}" cx=".35" cy=".3" r=".8"><stop offset="0" stop-color="#ffe2c4"/>'
                 f'<stop offset=".6" stop-color="{sk1}"/><stop offset="1" stop-color="{sk2}"/></radialGradient></defs>'
                 f'<path d="M-260 -120 Q-60 -170 330 -90 Q380 80 260 220 L120 420 L-160 420 L-280 200 Q-330 40 -260 -120 Z" '
                 f'fill="url(#{gi})" stroke="#1a1420" stroke-width="8"/>')
    # corazón doblado: solo asoma el nudillo
    inner.append(f'<ellipse cx="0" cy="-130" rx="62" ry="52" fill="{sk1}" stroke="#1a1420" stroke-width="8"/>'
                 '<path d="M-30 -140 q30 -16 60 0" fill="none" stroke="#b9774f" stroke-width="6"/>')
    # nudillos y venas
    inner.append('<path d="M-200 -60 q20 -14 40 0 M120 -40 q20 -14 40 0 M250 -10 q18 -12 36 0" fill="none" '
                 'stroke="#b9774f" stroke-width="6"/>'
                 '<path d="M-60 360 Q-40 200 -10 60 M60 360 Q80 220 130 40" fill="none" stroke="#9fb4d8" '
                 'stroke-width="7" opacity=".6"/>')
    o.append(art.toon("".join(inner)))
    if rayos:
        # tendones (extensor común) y bandas que unen el anular con sus vecinos
        pulse = 0.6 + 0.4 * math.sin(t * 8)
        o.append('<g fill="none" stroke-linecap="round">'
                 '<path d="M-100 420 L-185 -300" stroke="#fff" stroke-width="16" opacity=".9"/>'
                 '<path d="M0 420 L0 -140" stroke="#fff" stroke-width="16" opacity=".9"/>'
                 '<path d="M80 420 L170 -280" stroke="#ffd60a" stroke-width="18"/>'
                 '<path d="M170 420 L320 -200" stroke="#fff" stroke-width="16" opacity=".9"/>'
                 f'<path d="M10 120 L115 150 M10 200 L100 230 M150 150 L255 160 M140 230 L230 250" stroke="#e63946" '
                 f'stroke-width="{14 + 6 * pulse:.0f}"/></g>')
    if strain > 0:
        for j in range(3):
            r = 40 + ((t * 160 + j * 45) % 140)
            o.append(f'<circle cx="190" cy="-330" r="{r:.0f}" fill="none" stroke="#ffd60a" stroke-width="8" '
                     f'opacity="{strain * max(0, 1 - r / 180):.2f}"/>')
    o.append('</g>')
    return "".join(o)


def fondo_cocina(t):
    """Plano lejano: ventana con luz y estantes difuminados."""
    a = 0.5 + 0.1 * math.sin(t * 1.3)
    return (f'<g opacity=".45" transform="translate(0,220)"><rect x="620" y="260" width="360" height="420" rx="16" fill="#fff6d5" stroke="#1a1420" '
            f'stroke-width="8"/><path d="M800 260 L800 680 M620 470 L980 470" stroke="#1a1420" stroke-width="8"/>'
            f'<circle cx="720" cy="360" r="40" fill="#ffd60a" opacity="{a:.2f}"/>'
            '<rect x="80" y="420" width="380" height="20" fill="#5a3218"/><rect x="110" y="330" width="60" height="90" '
            'rx="10" fill="#e63946"/><rect x="190" y="350" width="70" height="70" rx="35" fill="#4cc9f0"/>'
            '<rect x="290" y="310" width="50" height="110" rx="10" fill="#80ed99"/></g>')


def hook_image(t):
    return (fondo_cocina(t) + mesa(1480) + mano(540, 1200, 1.25, t, strain=0.7)
            + card(540, 1840, 1, "¡NO SUBE!", "#e63946", "#fff", 64, 520))


# ---------------------------------------------------------------- escenas
def s0(t, a, W, D):  # gancho: mano enorme sobre la mesa con el anular temblando
    return hook_image(t)


def s1(t, a, W, D):  # instrucciones: mano en la mesa, corazón debajo, intenta el anular
    ti = wa(W, ["intenta"], D * 0.6)
    st = ease((t - ti) / 0.4) if t >= ti else 0.0
    out = fondo_cocina(t) + mesa(1480) + mano(540, 1200, 1.25, t, strain=st)
    out += card(540, 1840, ease(min(1, t / 0.3)), "LEVANTA EL ANULAR" if t >= ti else "CORAZÓN DEBAJO",
                "#ffd60a", "#111", 56, 760)
    return out


def s2(t, a, W, D):  # rayos X: tendones atados con bandas
    tb = wa(W, ["bandas"], D * 0.7)
    out = mesa(1480) + mano(540, 1200, 1.25, t, strain=0.4, rayos=True)
    out += card(540, 1840, 1, "¡TENDONES ATADOS!" if t >= tb else "SU TENDÓN…", "#fff", "#111", 56, 760)
    return out


def s3(t, a, W, D):  # índice y meñique sí se levantan
    tl = wa(W, ["levantan"], D * 0.4)
    li = ease((t - tl) / 0.4) if t >= tl else 0.0
    out = fondo_cocina(t) + mesa(1480) + mano(540, 1200, 1.25, t, libres=li)
    out += card(540, 1840, 1, "MÚSCULO PROPIO" if t >= tl else "ÍNDICE Y MEÑIQUE", "#80ed99", "#111", 56, 760)
    return out


def s4(t, a, W, D):  # CTA + barra del museo; bucle: termina en la imagen del gancho
    tc = wa(W, ["Faltan", "faltan"], 0.0)
    out = confetti_fall(t, 41, 30) + hook_image(t)
    if t < D - 0.35:
        out += museum_bar(t, tc, y=900)
    return out


SCENES = [
    dict(bg=bg_soft("#3a0ca3", "#f72585", 1), fn=s0, big="ANULAR", h="pruébalo ahora"),
    dict(bg=bg_soft("#023e8a", "#48cae4", 2), fn=s1, h="Mano en la mesa", sub="corazón doblado"),
    dict(bg=bg_soft("#03045e", "#0096c7", 3), fn=s2, h="Tendones atados", sub="con bandas"),
    dict(bg=bg_soft("#2d6a4f", "#95d5b2", 4), fn=s3, h="Índice y meñique", sub="sí pueden"),
    dict(bg=bg_soft("#3a0ca3", "#f72585", 5), fn=s4, big="ANULAR", h="pruébalo ahora"),
]

META = dict(
    title="Pruébalo ahora: tu anular no se levanta",
    thumb="¿PUEDES LEVANTARLO?",
    description="Pruébalo: apoya la mano en la mesa, dobla el dedo corazón por debajo e intenta levantar el anular. No "
                "puedes. Los dedos se estiran con un músculo compartido del antebrazo y sus tendones están unidos por "
                "unas bandas (juncturae tendinum), más fuertes a los lados del anular: con el corazón doblado, su tendón "
                "lo sujeta. El índice y el meñique sí se levantan porque tienen además un músculo extensor propio. "
                "(Hay gente que lo consigue un poco: la fuerza de esas bandas varía.)\n\n"
                "¿Te ha salido? Comenta un dato: si es verdad, el próximo vídeo puede ser el tuyo y sales en EL MUSEO "
                "DEL DATO LOCO. ¡Faltan 2 para abrir la primera sala!\n"
                "#shorts #pruebalo #cuerpohumano #dedos #curiosidades #datoscuriosos",
    tags=["dedo anular", "no puedes levantar el anular", "truco de dedos", "tendones", "juncturae tendinum",
          "cuerpo humano", "pruébalo", "dato loco", "datos curiosos", "shorts"],
    made_for_kids=False,
    pinned="¿Lo has conseguido? 🖐️ Esta noche, Dato loco #42. Faltan 2 para abrir la primera sala: comenta un dato",
    related="Dato loco #39: No puedes hacerte cosquillas a ti mismo (0039-no-puedes-hacerte-cosquillas)",
)

facts = [
    ("Los dedos índice a meñique se extienden con un músculo común (extensor digitorum) cuyos tendones están unidos "
     "por bandas fibrosas (juncturae tendinum), especialmente a los lados del anular; por eso, con el corazón "
     "flexionado, el anular apenas se puede extender",
     "von Schroeder y Botte, 'Anatomy of the extensor tendons of the fingers' (J. Hand Surg.); revisión PMC4461641 "
     "(Indian J. Plast. Surg./J. Hand Microsurg. 2015, extensor mechanism) — consultadas el 31/12/2026",
     "verificado"),
    ("El índice y el meñique tienen extensores propios (extensor indicis y extensor digiti minimi) y pueden "
     "extenderse de forma independiente",
     "Wikipedia 'Extensor indicis muscle' / 'Extensor digiti minimi muscle'; Kenhub, extensores del antebrazo — "
     "31/12/2026. Matiz: hay personas que levantan algo el anular (variación anatómica)",
     "verificado"),
]
