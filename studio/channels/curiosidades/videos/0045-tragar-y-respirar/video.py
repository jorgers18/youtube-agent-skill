"""DATO LOCO #45 — Pruébalo ahora: no puedes tragar saliva y respirar a la vez. Al tragar, el tronco del encéfalo corta
la respiración un instante (pausa respiratoria de la deglución, aparece en todas las personas sanas) y la laringe sube,
la epiglotis se dobla y las cuerdas vocales se cierran para que el bolo no vaya a la tráquea. Un adulto sano traga unas
585 veces al día (media de un estudio japonés), así que paras de respirar cientos de veces sin notarlo.

Ganchos candidatos (CRECIMIENTO.md §11-13: TU CUERPO + PRUÉBALO AHORA, lo que mejor funciona):
  1. "Pruébalo: traga saliva y respira a la vez"   (reto directo, 41 caracteres)   <- ELEGIDO
  2. "No puedes tragar y respirar a la vez"        (sin reto)
  3. "Tu cuerpo deja de respirar 600 veces al día"  (cifra, pero sin prueba inmediata)
Bucle: la última frase acaba en "porque" -> "Pruébalo...". La escena final vuelve a la imagen del gancho; la barra del
museo (50/75, ¡SALA 1 ABIERTA!) desaparece en los últimos 0,35 s.
Duración objetivo: 18-24 s, 5 frases.
"""
import math
from core import ease, wt, confetti_fall
import art

SUBS, GOAL = 50, 75  # suscriptores del canal (02/01/2027) / meta de la sala 2

TAG = "DATO LOCO #45"

LINES = [
    "Pruébalo: traga saliva y respira a la vez.",
    "No puedes. Cuando tragas, tu cerebro corta la respiración un instante.",
    "Y una tapita, la epiglotis, cierra el paso a los pulmones para que nada se vaya por mal sitio.",
    "Lo haces casi seiscientas veces al día sin darte cuenta.",
    "Esta noche, vota el tema de la sala uno. Sígueme, porque",
]

FONT = 'font-family="DejaVu Sans" font-weight="bold" text-anchor="middle"'


def wa(W, keys, default):
    for k in keys:
        s = wt(W, k, None)
        if s is not None:
            return s
    return default


def bg_soft(c1, c2, seed=1):
    o = [f'<defs><linearGradient id="g45_{seed}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c1}"/>'
         f'<stop offset="1" stop-color="{c2}"/></linearGradient></defs><rect width="1080" height="1920" fill="url(#g45_{seed})"/>']
    for i in range(14):
        x, y, r = (i * 293 + seed * 41) % 1080, (i * 211 + seed * 67) % 1920, 20 + (i * 13) % 40
        o.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" opacity=".18"/>')
    return "".join(o)


def card(x, y, k, txt, fill="#fff", col="#111", fs=60, w=300):
    return (f'<g transform="translate({x},{y}) scale({k:.2f})"><rect x="{-w / 2}" y="-60" width="{w}" height="110" rx="26" '
            f'fill="{fill}" stroke="#111" stroke-width="6"/><text y="18" {FONT} font-size="{fs}" fill="{col}">{txt}</text></g>')


def museum_bar(t, t0, y=1000):
    """Cierre: barra del museo 50/75 + '¡SALA 1 ABIERTA!' (copia de 0043)."""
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
    return f"d45_{_UID[0]}"


def burbujas(t, seed=0):
    """Plano lejano: burbujas suaves que suben."""
    o = ['<g opacity=".30">']
    for i in range(10):
        x = (i * 137 + seed * 53) % 1080
        y = 1900 - ((t * (40 + i * 6) + i * 190) % 2000)
        o.append(f'<circle cx="{x}" cy="{y:.0f}" r="{18 + (i * 7) % 26}" fill="none" stroke="#fff" stroke-width="5"/>')
    return "".join(o) + '</g>'


def mesa(t):
    """Primer plano: borde de mesa con vetas, un vaso de agua y una pajita."""
    i, j = uid(), uid()
    lvl = 8 * math.sin(t * 2)
    return (f'<defs><linearGradient id="{i}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#c68b59"/>'
            f'<stop offset="1" stop-color="#6f4518"/></linearGradient>'
            f'<linearGradient id="{j}" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#90e0ef"/>'
            f'<stop offset="1" stop-color="#0077b6"/></linearGradient></defs>'
            + art.toon(f'<rect x="-20" y="1790" width="1120" height="170" fill="url(#{i})"/>'
                       '<path d="M0 1840 Q300 1825 600 1845 T1080 1835" fill="none" stroke="#8b5a2b" stroke-width="6"/>'
                       '<path d="M830 1620 L960 1620 L945 1800 L845 1800 Z" fill="#e0fbfc" opacity=".8"/>'
                       f'<path d="M836 {1670 + lvl:.0f} L954 {1670 - lvl:.0f} L945 1800 L845 1800 Z" fill="url(#{j})"/>'
                       '<rect x="905" y="1540" width="16" height="200" rx="6" fill="#ff006e" transform="rotate(12 913 1640)"/>')
            + '<rect x="850" y="1640" width="14" height="140" rx="7" fill="#fff" opacity=".6"/>')


def cara(x, y, k, t=0.0, mejillas=1.0, trago=0.0):
    """Cara grande con mofletes hinchados (aguanta el aire) y una gota de sudor. trago (0-1) sube la nuez."""
    i = uid()
    blink = 1.0 if (t % 2.6) > 0.12 else 0.15
    o = [f'<defs><radialGradient id="{i}" cx=".38" cy=".32" r=".8"><stop offset="0" stop-color="#ffe2c4"/>'
         f'<stop offset=".65" stop-color="#f2c9a0"/><stop offset="1" stop-color="#c98a5e"/></radialGradient></defs>']
    nz = -40 * ease(trago)
    g = [f'<rect x="-95" y="230" width="190" height="230" rx="40" fill="url(#{i})"/>',
         f'<ellipse cx="0" cy="{370 + nz:.0f}" rx="34" ry="26" fill="#e0a57a"/>',
         '<path d="M-260 470 Q0 400 260 470 L300 560 L-300 560 Z" fill="#06d6a0"/>',
         '<path d="M-60 440 Q0 480 60 440" fill="none" stroke="#049a73" stroke-width="10"/>',
         f'<path d="M-250 -60 Q-260 -330 0 -340 Q260 -330 250 -60 Q250 260 0 300 Q-250 260 -250 -60 Z" fill="url(#{i})"/>',
         '<ellipse cx="-262" cy="10" rx="34" ry="60" fill="#e8b48a"/><ellipse cx="262" cy="10" rx="34" ry="60" fill="#e8b48a"/>',
         '<path d="M-250 -90 Q-270 -390 0 -385 Q270 -390 250 -90 Q210 -240 70 -255 Q-50 -215 -250 -90 Z" fill="#6a040f"/>',
         '<path d="M-160 -300 Q-60 -350 40 -325" fill="none" stroke="#9d0208" stroke-width="10"/>']
    o.append(art.toon("".join(g)))
    for ex in (-110, 110):
        o.append(f'<ellipse cx="{ex}" cy="-40" rx="72" ry="{62 * blink:.0f}" fill="#fff" stroke="#1a1420" stroke-width="7"/>')
        if blink > 0.5:
            o.append(f'<circle cx="{ex}" cy="-50" r="30" fill="#2a9d8f" stroke="#1a1420" stroke-width="5"/>'
                     f'<circle cx="{ex}" cy="-50" r="13" fill="#111"/><circle cx="{ex - 10}" cy="-61" r="8" fill="#fff"/>')
        o.append(f'<path d="M{ex - 70} -150 Q{ex} -190 {ex + 70} -140" fill="none" stroke="#370617" stroke-width="16" '
                 'stroke-linecap="round"/>')
    m = 1 + 0.12 * mejillas * (0.5 + 0.5 * math.sin(t * 5))
    o.append(f'<ellipse cx="-165" cy="120" rx="{85 * m:.0f}" ry="{70 * m:.0f}" fill="#ff8fab" opacity=".55"/>'
             f'<ellipse cx="165" cy="120" rx="{85 * m:.0f}" ry="{70 * m:.0f}" fill="#ff8fab" opacity=".55"/>'
             '<path d="M-10 0 Q-45 80 -35 100 Q0 120 35 100 Q45 80 10 0 Z" fill="#e0a57a"/>'
             '<ellipse cx="0" cy="200" rx="50" ry="22" fill="#8a1c2b" stroke="#1a1420" stroke-width="7"/>')
    sy = 20 * ((t * 0.8) % 1.0)
    o.append(f'<path d="M205 {-170 + sy:.0f} q22 38 0 56 q-22 -18 0 -56 Z" fill="#90e0ef" stroke="#1a1420" stroke-width="5"/>')
    return f'<g transform="translate({x:.0f},{y:.0f}) scale({k:.2f}) rotate({2 * math.sin(t * 3):.1f})">{"".join(o)}</g>'


def pulmones(x, y, k, t=0.0, pausa=1.0):
    """Pulmones grandes con tráquea y bronquios; con pausa>0 aparece el símbolo de pausa y dejan de inflarse."""
    i = uid()
    br = 1 + 0.06 * (1 - ease(pausa)) * math.sin(t * 4)
    g = (f'<defs><radialGradient id="{i}" cx=".35" cy=".3" r=".8"><stop offset="0" stop-color="#ffc2d1"/>'
         f'<stop offset="1" stop-color="#d00050"/></radialGradient></defs>'
         '<rect x="-30" y="-380" width="60" height="230" rx="26" fill="#f4acb7"/>'
         + "".join(f'<rect x="-34" y="{-370 + 30 * n}" width="68" height="12" rx="6" fill="#d8879a"/>' for n in range(7))
         + f'<path d="M-40 -150 Q-300 -170 -330 100 Q-340 320 -150 330 Q-50 330 -40 150 Z" fill="url(#{i})"/>'
           f'<path d="M40 -150 Q300 -170 330 100 Q340 320 150 330 Q50 330 40 150 Z" fill="url(#{i})"/>'
           '<path d="M0 -150 L-140 0 M-140 0 L-220 90 M-140 0 L-120 150 M0 -150 L140 0 M140 0 L220 90 M140 0 L120 150" '
           'fill="none" stroke="#9d0208" stroke-width="12" stroke-linecap="round"/>'
           '<ellipse cx="-230" cy="-40" rx="40" ry="22" fill="#fff" opacity=".45"/>'
           '<ellipse cx="230" cy="-40" rx="40" ry="22" fill="#fff" opacity=".45"/>')
    kk = ease(pausa)
    ps = (f'<g transform="translate(0,420) scale({kk:.2f})"><circle r="120" fill="#ffd60a" stroke="#111" stroke-width="8"/>'
          '<rect x="-50" y="-60" width="34" height="120" rx="8" fill="#111"/><rect x="16" y="-60" width="34" height="120" '
          'rx="8" fill="#111"/></g>') if kk > 0 else ""
    return (f'<g transform="translate({x:.0f},{y:.0f}) scale({k * br:.3f},{k:.3f})">'
            f'<ellipse cx="0" cy="560" rx="260" ry="34" fill="#000" opacity=".22"/>{art.toon(g)}{ps}</g>')


def garganta(x, y, k, t=0.0, cierre=1.0, gota=0.0):
    """Corte de la garganta: boca arriba, tráquea (delante) y esófago (detrás), con la epiglotis que se cierra y una
    gota de agua que baja por el esófago."""
    i, j, l = uid(), uid(), uid()
    c = ease(cierre)
    ang = -60 + 95 * c  # epiglotis: abierta (-60) -> cerrada (35)
    g = (f'<defs><linearGradient id="{i}" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#ffe2c4"/>'
         f'<stop offset="1" stop-color="#c98a5e"/></linearGradient>'
         f'<linearGradient id="{j}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ff8fab"/>'
         f'<stop offset="1" stop-color="#c9184a"/></linearGradient>'
         f'<linearGradient id="{l}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffb4a2"/>'
         f'<stop offset="1" stop-color="#e5989b"/></linearGradient></defs>'
         f'<path d="M-330 -520 Q-330 -700 -60 -700 L260 -700 Q330 -650 300 -560 L120 -470 L120 600 L-330 600 Z" fill="url(#{i})"/>'
         f'<path d="M-250 -520 Q-100 -600 120 -560 L120 -480 Q-100 -460 -250 -440 Z" fill="url(#{j})"/>'  # boca/lengua
         f'<rect x="-80" y="-440" width="190" height="1040" fill="url(#{l})"/>'  # esófago (detrás, derecha)
         f'<rect x="-300" y="-300" width="180" height="900" fill="#caf0f8"/>'  # tráquea (delante, izquierda)
         + "".join(f'<rect x="-300" y="{-260 + 70 * n}" width="180" height="22" rx="10" fill="#90e0ef"/>' for n in range(12))
         + '<path d="M-80 -440 L-80 600 M110 -440 L110 600" stroke="#b5838d" stroke-width="8"/>')
    flap = (f'<g transform="rotate({ang:.1f} -110 -320)"><path d="M-110 -320 Q-200 -330 -300 -300 Q-200 -290 -110 -300 Z" '
            'fill="#ff4d6d" stroke="#1a1420" stroke-width="6"/></g>')
    gy = -560 + 1100 * ease(gota)
    gx = -200 + 215 * ease(min(1.0, gota * 3))
    drop = f'<path d="M{gx:.0f} {gy - 40:.0f} q36 50 0 76 q-36 -26 0 -76 Z" fill="#00b4d8" stroke="#1a1420" stroke-width="5"/>'
    lab = (f'<text x="-210" y="560" {FONT} font-size="34" fill="#023e8a">PULMÓN</text>'
           f'<text x="15" y="560" {FONT} font-size="30" fill="#6a040f">ESTÓMAGO</text>')
    return (f'<g transform="translate({x:.0f},{y:.0f}) scale({k:.2f})">{art.toon(g)}{art.toon(flap, ow=3)}{drop}{lab}</g>')


def contador(x, y, k, t, t0, n=585):
    v = int(n * ease((t - t0) / 1.2)) if t >= t0 else 0
    w = 760
    return (f'<g transform="translate({x},{y}) scale({k:.2f})">'
            f'<rect x="{-w / 2}" y="-170" width="{w}" height="300" rx="40" fill="#14161f" stroke="#ffd60a" stroke-width="10"/>'
            f'<text y="60" {FONT} font-size="220" fill="#ffd60a">{v}</text>'
            f'<text y="200" {FONT} font-size="60" fill="#fff" stroke="#111" stroke-width="6" paint-order="stroke">'
            'TRAGOS AL DÍA</text></g>')


def hook_image(t):
    return (burbujas(t) + cara(540, 930, 1.15, t, mejillas=1.0, trago=0.5 + 0.5 * math.sin(t * 3)) + mesa(t)
            + card(540, 1560, 1, "¿A QUE NO PUEDES?", "#e63946", "#fff", 60, 660))


# ---------------------------------------------------------------- escenas
def s0(t, a, W, D):  # gancho: cara aguantando, vaso de agua, reto
    return hook_image(t)


def s1(t, a, W, D):  # el cerebro corta la respiración: pulmones en pausa
    tc = wa(W, ["corta"], D * 0.5)
    p = ease((t - tc) / 0.4) if t >= tc else 0.0
    out = burbujas(t, 2) + pulmones(540, 930, 1.35, t, pausa=p)
    out += card(540, 1700, 1, "RESPIRACIÓN EN PAUSA" if p > 0 else "¡NO PUEDES!", "#ffd60a", "#111", 56, 760)
    return out


def s2(t, a, W, D):  # la epiglotis se cierra y la gota baja al esófago
    te = wa(W, ["epiglotis,", "epiglotis"], D * 0.3)
    cl = ease((t - te) / 0.5) if t >= te else 0.0
    gota = max(0.0, (t - te - 0.4) / max(1.0, D - te - 0.8))
    out = burbujas(t, 3) + garganta(560, 1130, 0.85, t, cierre=cl, gota=gota % 1.0 if cl >= 1 else 0.0)
    out += card(540, 1760, 1, "LA EPIGLOTIS TAPA" if cl > 0 else "UNA TAPITA", "#80ed99", "#111", 56, 700)
    return out


def s3(t, a, W, D):  # ~600 veces al día
    tc = wa(W, ["seiscientas"], D * 0.2)
    out = burbujas(t, 4) + cara(540, 820, 0.8, t, mejillas=0.3, trago=0.5 + 0.5 * math.sin(t * 6))
    out += contador(540, 1440, 1.0 + 0.03 * math.sin(t * 4), t, tc)
    return out


def s4(t, a, W, D):  # CTA + barra del museo; bucle: termina en la imagen del gancho
    tc = wa(W, ["Esta", "noche,"], 0.0)
    out = confetti_fall(t, 45, 40) + hook_image(t)
    if t < D - 0.35:
        out += museum_bar(t, tc, y=1000)
    return out


SCENES = [
    dict(bg=bg_soft("#3a0ca3", "#f72585", 1), fn=s0, big="TRAGA", h="y respira a la vez"),
    dict(bg=bg_soft("#023e8a", "#48cae4", 2), fn=s1, h="Tu cerebro", sub="corta el aire"),
    dict(bg=bg_soft("#7209b7", "#f72585", 3), fn=s2, h="La epiglotis", sub="cierra el paso"),
    dict(bg=bg_soft("#2d6a4f", "#95d5b2", 4), fn=s3, h="Sin darte cuenta", sub="cada día"),
    dict(bg=bg_soft("#3a0ca3", "#f72585", 5), fn=s4, big="TRAGA", h="y respira a la vez"),
]

META = dict(
    title="Pruébalo: traga saliva y respira a la vez",
    thumb="¿A QUE NO PUEDES?",
    description="Pruébalo ahora: traga saliva e intenta respirar al mismo tiempo. No puedes. Cada vez que tragas, el "
                "tronco del encéfalo para la respiración un instante y la epiglotis, una tapita de cartílago, se dobla "
                "sobre la entrada de la laringe (con las cuerdas vocales cerradas) para que la saliva o la comida vayan "
                "al esófago y no a los pulmones. Un adulto traga de media unas 585 veces al día, así que dejas de "
                "respirar cientos de veces sin notarlo.\n\n"
                "¡Somos 50 y la sala 1 de EL MUSEO DEL DATO LOCO está abierta! Vota su tema en el episodio 2.\n"
                "#shorts #pruebalo #cuerpohumano #tragar #respirar #curiosidades #datoscuriosos",
    tags=["tragar y respirar", "epiglotis", "deglución", "pruébalo", "cuerpo humano", "respiración", "reto",
          "dato loco", "datos curiosos", "shorts"],
    made_for_kids=False,
    pinned="¿Lo has conseguido? 😅 Esta noche, Dato loco #46. Y vota el tema de la sala 1 en el episodio 2",
    related="¡Abrimos la primera sala! (50/50)",
)

facts = [
    ("Al tragar se interrumpe siempre la respiración (pausa respiratoria de la deglución, 'swallow apnea'), también en "
     "bebés prematuros; la controla el tronco del encéfalo y ocurre incluso antes del cierre de las cuerdas vocales",
     "Matsuo y Palmer, 'Coordination of mastication, swallowing and breathing', NIH PMC (pmc.ncbi.nlm.nih.gov/articles/"
     "PMC3408079 y PMC2735279); Hårdemark Cedborg et al., 'Breathing and swallowing in normal man', PubMed 20618836 "
     "(2010) — consultadas el 02/01/2027",
     "verificado"),
    ("La epiglotis se dobla sobre la entrada de la laringe y las cuerdas vocales se cierran para que el bolo vaya al "
     "esófago y no a la tráquea",
     "Encyclopaedia Britannica, 'epiglottis' y 'swallowing'; Matsuo y Palmer (NIH PMC) — 02/01/2027. Matiz: la pausa "
     "respiratoria no la causa la epiglotis sino el cerebro; en la voz van como dos cosas distintas ('corta' + 'cierra')",
     "verificado"),
    ("Un adulto sano traga de media unas 585 veces al día (más durante las comidas) -> 'casi seiscientas'",
     "Fujita Medical Journal (J-STAGE, fmj 10(2), 2023-010, resumen de estudios de frecuencia de deglución); la cifra "
     "clásica de 500-700 al día aparece también en literatura de disfagia — 02/01/2027. Cifra media: varía por persona",
     "verificado"),
]
