"""DATO DE @Racin131 (Dato loco #38) — Dato propuesto por @Racin131 en el Museo ep. 1: el oso polar no es blanco. Su piel
es negra y su pelo no tiene pigmento: es transparente y con el centro hueco; se ve blanco porque dispersa y refleja la
luz visible, como la nieve (que es hielo transparente).

Ganchos candidatos (CRECIMIENTO.md §11-13: animal con imagen potente + serie de comunidad con @):
  1. "El oso polar no es blanco."                    (imposible, 25 caracteres; pedido por el estudio)   <- ELEGIDO
  2. "Debajo del pelo, el oso polar es negro."       (bueno, pero revela todo)
  3. "El pelo del oso polar es transparente."        (menos chocante)
Bucle: la última frase acaba en "porque" -> "El oso polar no es blanco". La escena final vuelve a la imagen del gancho y la
barra del museo desaparece en los últimos 0,35 s.
Duración objetivo: 18-24 s, 5 frases. El @ se ve grande (chip + tarjeta) pero NO se dice en voz.
"""
import math
from core import ease, wt, confetti_fall

SUBS, GOAL = 48, 50  # suscriptores del canal (29/12/2026) / meta de la 1.ª sala

TAG = "DATO DE @Racin131"

LINES = [
    "El oso polar no es blanco.",
    "Este dato nos lo mandó un seguidor: debajo del pelo, su piel es negra.",
    "Y su pelo tampoco es blanco: es transparente y hueco por dentro.",
    "Se ve blanco porque rebota la luz, igual que la nieve, que es hielo transparente.",
    "Comenta un dato y el próximo vídeo puede ser el tuyo. Sígueme, porque",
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
def oso(x, y, k, t=0.0, piel=0.0):
    """Oso polar de perfil, grande. piel (0-1): se abre una 'ventana' en el pelo que deja ver la piel negra."""
    b = 4 * math.sin(t * 3)
    fur = "#f8f9fa"
    o = [f'<g transform="translate({x:.0f},{y + b:.0f}) scale({k:.2f})" stroke="#111" stroke-linejoin="round">',
         # patas
         f'<rect x="-300" y="60" width="110" height="230" rx="40" fill="{fur}" stroke-width="10"/>',
         f'<rect x="-120" y="70" width="100" height="220" rx="40" fill="{fur}" stroke-width="10"/>',
         f'<rect x="120" y="60" width="110" height="230" rx="40" fill="{fur}" stroke-width="10"/>',
         f'<rect x="250" y="70" width="100" height="220" rx="40" fill="{fur}" stroke-width="10"/>',
         # cuerpo
         f'<ellipse cx="0" cy="0" rx="400" ry="200" fill="{fur}" stroke-width="12"/>',
         # cabeza
         f'<path d="M300 -60 Q420 -190 520 -100 Q600 -40 560 20 Q500 70 380 60 Z" fill="{fur}" stroke-width="12"/>',
         f'<circle cx="420" cy="-150" r="34" fill="{fur}" stroke-width="10"/>',
         '<circle cx="490" cy="-80" r="14" fill="#111"/>',
         '<ellipse cx="565" cy="0" rx="22" ry="17" fill="#111"/>']
    if piel > 0:
        r = 150 * ease(min(1, piel))
        o.append(f'<circle cx="-60" cy="-20" r="{r:.0f}" fill="#111" stroke="#e63946" stroke-width="10" '
                 'stroke-dasharray="20 12"/>')
        if piel >= 1:
            o.append(f'<text x="-60" y="0" {FONT} font-size="54" fill="#fff" stroke="none">PIEL</text>')
    o.append('</g>')
    return "".join(o)


def pelo(x, y, k, t=0.0, luz=False):
    """Pelo ampliado: tubo transparente con el centro hueco; con luz=True, rayos que entran y rebotan."""
    o = [f'<g transform="translate({x:.0f},{y:.0f}) scale({k:.2f})" stroke-linejoin="round">',
         '<circle cx="0" cy="0" r="380" fill="#caf0f8" fill-opacity=".25" stroke="#fff" stroke-width="14"/>',
         '<rect x="-300" y="-110" width="600" height="220" rx="110" fill="#ffffff" fill-opacity=".35" '
         'stroke="#111" stroke-width="10"/>',
         '<rect x="-260" y="-45" width="520" height="90" rx="45" fill="none" stroke="#111" stroke-width="8" '
         'stroke-dasharray="26 14"/>',
         f'<text x="0" y="16" {FONT} font-size="44" fill="#111">HUECO</text>']
    if luz:
        for i in range(5):
            ph = (t * 1.6 + i * 0.2) % 1
            xx = -240 + i * 120
            y1 = -380 + 270 * min(1, ph * 2)
            o.append(f'<path d="M{xx} -380 L{xx} {y1:.0f}" stroke="#ffd60a" stroke-width="12" stroke-linecap="round"/>')
            if ph > 0.5:
                a = math.radians(-60 - i * 15)
                L = 300 * (ph - 0.5) * 2
                o.append(f'<path d="M{xx} -110 L{xx + L * math.cos(a) * (1 if i % 2 else -1):.0f} '
                         f'{-110 + L * math.sin(a):.0f}" stroke="#ffd60a" stroke-width="10" stroke-linecap="round"/>')
    o.append('</g>')
    return "".join(o)


def nieve(x, y, k, t=0.0):
    """Montón de nieve con cristales de hielo transparentes."""
    o = [f'<g transform="translate({x:.0f},{y:.0f}) scale({k:.2f})" stroke="#111" stroke-linejoin="round">',
         '<path d="M-400 200 Q-300 -60 -100 20 Q0 -140 150 0 Q320 -80 400 200 Z" fill="#fff" stroke-width="10"/>']
    for i in range(6):
        cx, cy = -300 + i * 120, -300 + 40 * math.sin(t * 2 + i)
        o.append(f'<g transform="translate({cx:.0f},{cy:.0f}) rotate({t * 40 + i * 30:.0f})">')
        for j in range(3):
            o.append(f'<path d="M-36 0 L36 0" transform="rotate({j * 60})" stroke="#90e0ef" stroke-width="9"/>')
        o.append('</g>')
    o.append('</g>')
    return "".join(o)


def chip_racin(k=1.0, y=1840):
    return card(540, y, k, "@Racin131", "#ffd60a", "#111", 92, 760)


def hook_image(t):
    return oso(440, 1330, 0.92, t) + card(540, 1840, 1, "¡NO ES BLANCO!", "#e63946", "#fff", 62, 640)


# ---------------------------------------------------------------- escenas
def s0(t, a, W, D):  # gancho: oso enorme desde el fotograma 0
    return hook_image(t)


def s1(t, a, W, D):  # el @ grande + la piel negra
    tp = wa(W, ["piel", "debajo"], D * 0.55)
    out = oso(440, 1330, 0.92, t, piel=max(0.0, (t - tp) / 0.5) if t >= tp else 0.0)
    out += chip_racin(ease(min(1, t / 0.3)), y=1830 if t < tp else 1830)
    if t >= tp:
        out += card(540, 1000, 1, "PIEL NEGRA", "#111", "#fff", 64, 520)
    return out


def s2(t, a, W, D):  # pelo transparente y hueco
    out = pelo(540, 1330, 1.0, t)
    out += card(540, 1840, ease(min(1, t / 0.3)), "TRANSPARENTE Y HUECO", "#fff", "#111", 54, 820)
    return out


def s3(t, a, W, D):  # rebota la luz, como la nieve
    tn = wa(W, ["nieve"], D * 0.5)
    if t < tn:
        out = pelo(540, 1330, 1.0, t, luz=True)
        lab = "REBOTA LA LUZ"
    else:
        out = nieve(540, 1380, 1.1, t)
        lab = "COMO LA NIEVE"
    out += card(540, 1840, 1, lab, "#ffd60a", "#111", 58, 640)
    return out


def s4(t, a, W, D):  # CTA + barra del museo; bucle: termina en la imagen del gancho
    tc = wa(W, ["Comenta", "comenta"], 0.0)
    out = confetti_fall(t, 38, 30) + hook_image(t)
    if t < D - 0.35:
        out += museum_bar(t, tc, y=1180)
    return out


SCENES = [
    dict(bg=bg_soft("#023e8a", "#90e0ef", 1), fn=s0, big="NO ES BLANCO", h="El oso polar"),
    dict(bg=bg_soft("#03045e", "#0096c7", 2), fn=s1, h="Dato de @Racin131", sub="piel negra"),
    dict(bg=bg_soft("#3c096c", "#c77dff", 3), fn=s2, h="Su pelo", sub="es transparente"),
    dict(bg=bg_soft("#9d0208", "#f48c06", 4), fn=s3, h="Se ve blanco", sub="por la luz"),
    dict(bg=bg_soft("#023e8a", "#90e0ef", 5), fn=s4, big="NO ES BLANCO", h="El oso polar"),
]

META = dict(
    title="El oso polar no es blanco",
    thumb="EL OSO POLAR NO ES BLANCO",
    description="Dato de @Racin131: el oso polar tiene la piel negra, y su pelo no tiene pigmento: es transparente y "
                "hueco por dentro. Se ve blanco porque dispersa y refleja la luz, igual que la nieve, que está hecha de "
                "hielo transparente.\n\n"
                "Comenta un dato: si es verdad, el próximo vídeo puede ser el tuyo y sales en EL MUSEO DEL DATO LOCO. "
                "¡Faltan 2 para abrir la primera sala!\n"
                "#shorts #osopolar #animales #curiosidades #datoscuriosos",
    tags=["oso polar", "piel negra", "pelo transparente", "animales", "Ártico", "dato loco", "datos curiosos",
          "sabías que", "shorts"],
    made_for_kids=False,
    pinned="¿Lo sabías? 🐻‍❄️ Gracias @Racin131. ¿Cuál es tu dato? El próximo puede ser el tuyo. Faltan 2 para abrir la sala",
    related="Dato loco #34: Mi museo ya tiene sus dos primeras placas (0034-museo-ep1)",
)

facts = [
    ("El oso polar tiene la piel negra bajo el pelo",
     "NOAA (noaa.gov, ficha 'polar bear'); Ocean Conservancy 'Why do polar bears have white fur?' (20/02/2020); "
     "Polar Bears International — consultadas el 29/12/2026",
     "verificado"),
    ("Su pelo no tiene pigmento (transparente) y el pelo de guarda tiene el centro hueco; se ve blanco porque dispersa "
     "y refleja la luz visible, como la nieve",
     "NOAA; Ocean Conservancy (20/02/2020) — 29/12/2026. Ojo: el mito de que el pelo 'lleva la luz a la piel como fibra "
     "óptica' está desmentido; no se usa",
     "verificado"),
]
