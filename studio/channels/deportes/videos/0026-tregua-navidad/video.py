"""LOCURAS DEL FÚTBOL #26 — La tregua de Navidad de 1914: soldados enemigos jugando al fútbol en tierra de nadie.

Hecho histórico (tema del momento: Navidad). 24-25-12-1914, Primera Guerra Mundial, frente occidental (sobre todo
Flandes, Bélgica): en varios tramos, soldados británicos y alemanes dejan de disparar, salen de las trincheras, se
felicitan la Navidad, cantan villancicos, intercambian regalos (tabaco, comida, botones, gorras) y entierran a sus
muertos; en algunos sitios juegan partidillos improvisados en tierra de nadie (cartas de soldados; Imperial War
Museum: "kickabouts", desorganizados). La tregua no fue general ni oficial y la guerra siguió hasta 1918.
Evitado en voz y pantalla: el "partido" con resultado (3-2 de Frelinghien, discutido), unidades concretas, cuántos
soldados, porterías hechas con gorras (anécdota de cartas sueltas), entierros y cualquier imagen de armas o violencia.
Se dice "en algunos sitios" y "partidillos", nunca "un partido oficial".

CRECIMIENTO.md (tanda 19/12/2026):
Ganchos (hookscore.py, puntuador calibrado en inglés: todo sale WEAK, se decide a mano):
  1. "Navidad de 1914: los enemigos sacaron un balón."  39  (número + contradicción)  <- ELEGIDO: el más alto, fecha
     concreta y tema del momento.
  2. "¡En plena guerra, los enemigos jugaron al fútbol!" 34  (esto no debería existir)
  3. "¿Pararías una guerra para jugar un partido?"       34  (pregunta directa)
Bucle: la última frase acaba en "Porque aquella Navidad..." y el vídeo vuelve a "Navidad de 1914: los enemigos sacaron
un balón"; la escena final repite la imagen del gancho (balón entre dos trincheras).
Título + portada (title.py, 100/100): "Navidad de 1914: el partido IMPOSIBLE en la guerra" + "#26 TREGUA".
"""
import math
from art import person, ball_svg
from core import ease, wt

TAG = "LOCURAS DEL FÚTBOL #26"

LINES = [
    "¡Navidad de mil novecientos catorce: los enemigos sacaron un balón!",
    "Primera Guerra Mundial, en el frente de Bélgica.",
    "Soldados británicos y alemanes salieron de las trincheras... y se felicitaron la Navidad.",
    "Cambiaron tabaco, comida y botones... y en algunos sitios, jugaron partidillos de fútbol.",
    "Fue una tregua no oficial. Días después... la guerra siguió.",
    "¿Tú habrías salido a jugar? Comenta y sígueme. Porque aquella Navidad...",
]

FONT = 'font-family="DejaVu Sans" font-weight="bold" text-anchor="middle"'
# Uniformes genéricos sin insignias: caqui (británicos) y gris verdoso con gorra (alemanes). Sin armas.
UK = dict(skin="light", hair="short", haircol="#5a3b1e", shirt="#8a7a4a", pants="#6f6238", shoes="#3b2a16", cap="#6f6238")
DE = dict(skin="light", hair="short", haircol="#c9a227", shirt="#7d8574", pants="#5e6656", shoes="#222222", cap="#5e6656")


def wa(W, keys, default):
    for k in keys:
        s = wt(W, k, None)
        if s is not None:
            return s
    return default


def m(a):
    return a if a > 0.05 else None


def board(x, y, txt, s=1.0, col="#ffd60a", w=700, fs=124):
    return (f'<g transform="translate({x},{y}) scale({s:.2f})"><rect x="-{w // 2}" y="-100" width="{w}" height="180" rx="26" '
            f'fill="#0d0f16" stroke="{col}" stroke-width="10"/><text x="0" y="45" {FONT} font-size="{fs}" fill="{col}">{txt}</text></g>')


def bg_snow(seed=1, night=True):
    """Winter no-man's-land: dark sky, snowy mud, two trench lines (no wire, no weapons)."""
    import random
    random.seed(seed)
    sky = ("#0b1530", "#23345e") if night else ("#6d7f99", "#b8c4d4")
    o = [f'<defs><linearGradient id="sk{seed}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{sky[0]}"/>'
         f'<stop offset="1" stop-color="{sky[1]}"/></linearGradient></defs><rect width="1080" height="1920" fill="url(#sk{seed})"/>']
    if night:
        o += [f'<circle cx="{random.randint(0, 1080)}" cy="{random.randint(0, 900)}" r="{random.choice([2, 3, 4])}" fill="#fff" opacity=".8"/>'
              for _ in range(60)]
        o.append('<circle cx="960" cy="620" r="55" fill="#f1f1d0" opacity=".9"/>')
    o.append('<path d="M0 1180 Q270 1120 540 1170 T1080 1150 V1920 H0Z" fill="#e9eef5"/>')
    o.append('<path d="M0 1240 Q300 1210 540 1250 T1080 1230 V1920 H0Z" fill="#a39380"/>')
    o.append('<path d="M0 1300 Q260 1270 540 1310 T1080 1290 V1920 H0Z" fill="#dfe6ee"/>')
    for x0 in (0, 760):  # trench lines: sandbag rows
        for i in range(8):
            o.append(f'<ellipse cx="{x0 + 20 + i * 42}" cy="1820" rx="30" ry="18" fill="#8d7b5a" stroke="#5c4d33" stroke-width="4"/>')
    return "".join(o)


def snow(t, seed=3, n=70):
    import random
    random.seed(seed)
    out = []
    for _ in range(n):
        x, y0, sp = random.randint(0, 1080), random.randint(0, 1920), random.randint(60, 160)
        y = (y0 + t * sp) % 1920
        out.append(f'<circle cx="{x + 20 * math.sin(t + y0):.0f}" cy="{y:.0f}" r="{random.choice([4, 6, 8])}" fill="#fff" opacity=".85"/>')
    return "".join(out)


def tree(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s:.2f})"><polygon points="0,-260 -120,0 120,0" fill="#1f6f3a"/>'
            f'<polygon points="0,-340 -90,-140 90,-140" fill="#28854a"/><rect x="-22" y="0" width="44" height="60" fill="#5c3b1e"/>'
            f'<circle cx="-50" cy="-60" r="14" fill="#e63946"/><circle cx="40" cy="-150" r="14" fill="#ffd60a"/>'
            f'<circle cx="55" cy="-30" r="14" fill="#3a86ff"/><polygon points="0,-380 12,-350 -12,-350" fill="#ffd60a"/></g>')


def s0(t, a, W, D):  # hook: a ball rolls into no-man's-land between both sides; "1914" board
    tb = wa(W, ["balón", "balon"], D * 0.7)
    out = board(540, 860, "NAVIDAD 1914", 0.9, w=980, fs=96)
    out += person(170, 1620, 0.46, face="smile", mouth=m(a), **UK)
    out += person(910, 1620, 0.46, face="smile", flip=True, **DE)
    k = ease((t - tb) / 0.5) if t >= tb else 0.0
    out += ball_svg(540, 1300 - (60 + 120 * k) * abs(math.sin(t * 5)), 60 + 30 * k, old=True, rot=t * 140)
    return out + snow(t, 1)


def s1(t, a, W, D):  # context: map-like board "BÉLGICA" + empty trenches at night
    tg, tb = wa(W, ["guerra"], D * 0.3), wa(W, ["bélgica", "belgica"], D * 0.75)
    out = ""
    if t >= tg:
        out += board(540, 900, "1.ª GUERRA MUNDIAL", 0.3 + 0.55 * ease((t - tg) / 0.3), col="#ffffff", w=1160, fs=84)
    if t >= tb:
        out += board(540, 1120, "BÉLGICA", 0.3 + 0.6 * ease((t - tb) / 0.3), w=640, fs=120)
    out += person(540, 1640, 0.46, face="sad", mouth=m(a), **UK)
    return out + snow(t, 2)


def s2(t, a, W, D):  # they climb out (rise from the trench) and wave on "Navidad"; Christmas tree pops
    ts, tn = wa(W, ["salieron"], D * 0.45), wa(W, ["navidad"], D * 0.85)
    up = ease((t - ts) / 0.5) if t >= ts else 0.0
    wave = math.sin(t * 9) * 40 if t >= tn else 0
    hu = ((-150, 200), (170, -120 + wave)) if t >= tn else None
    hd = ((-150, 200), (170, -120 - wave)) if t >= tn else None
    out = ""
    if t >= tn:
        out += tree(540, 1230, 0.8 * ease((t - tn) / 0.35))
    out += person(300 + 60 * up, 1800 - 200 * up, 0.46, face="joy" if t >= tn else "smile", mouth=m(a), hands=hu, **UK)
    out += person(780 - 60 * up, 1800 - 200 * up, 0.46, face="joy" if t >= tn else "smile", flip=True, hands=hd, **DE)
    return out + snow(t, 3)


def s3(t, a, W, D):  # swap gifts, then a kickabout on "partidillos"
    tg, tp = wa(W, ["tabaco"], D * 0.1), wa(W, ["partidillos", "fútbol"], D * 0.7)
    k = ease((t - tp) / 0.4) if t >= tp else 0.0
    out = ""
    if t < tp:
        out += board(540, 880, "REGALOS", 0.9, col="#ffffff", w=640, fs=120)
        if t >= tg:  # little gift box passing between them
            g = ease((t - tg) / 0.8)
            gx = 400 + 280 * (0.5 - 0.5 * math.cos(math.pi * 2 * g))
            out += (f'<g transform="translate({gx:.0f},1420)"><rect x="-45" y="-45" width="90" height="90" fill="#e63946"/>'
                    f'<rect x="-8" y="-45" width="16" height="90" fill="#ffd60a"/><rect x="-45" y="-8" width="90" height="16" fill="#ffd60a"/></g>')
        out += person(330, 1600, 0.46, face="smile", mouth=m(a), hands=((-150, 200), (130, 60)), **UK)
        out += person(750, 1600, 0.46, face="smile", flip=True, hands=((-150, 200), (130, 60)), **DE)
    else:
        out += board(540, 880, "¡FÚTBOL!", 0.3 + 0.6 * k, w=640, fs=120)
        bx = 540 + 260 * math.sin(t * 2.6)
        out += person(230, 1600, 0.46, face="joy", mouth=m(a), tilt=10 * math.sin(t * 6), **UK)
        out += person(850, 1600, 0.46, face="joy", flip=True, tilt=-10 * math.sin(t * 6), **DE)
        out += ball_svg(bx, 1620 - 160 * abs(math.sin(t * 5.2)), 45, old=True, rot=t * 300)
    return out + snow(t, 4)


def s4(t, a, W, D):  # day breaks: they walk back apart, sad; "NO OFICIAL" then "LA GUERRA SIGUIÓ"
    tn, tg = wa(W, ["oficial"], D * 0.25), wa(W, ["guerra"], D * 0.8)
    back = ease((t - tg) / 0.8) if t >= tg else 0.0
    out = ""
    if tn <= t < tg:
        out += board(540, 880, "NO OFICIAL", 0.3 + 0.6 * ease((t - tn) / 0.3), col="#ffffff", w=820, fs=100)
    if t >= tg:
        out += board(540, 880, "LA GUERRA SIGUIÓ", 0.3 + 0.55 * back, col="#e63946", w=1120, fs=86)
    out += person(420 - 220 * back, 1600, 0.46, face="sad", mouth=m(a), flip=True, **UK)
    out += person(660 + 220 * back, 1600, 0.46, face="sad", **DE)
    out += ball_svg(540, 1760, 40, old=True)
    return out + snow(t, 5)


def s5(t, a, W, D):  # CTA + loop: same image as the hook (ball between both trenches)
    out = person(170, 1620, 0.46, face="smile", **UK) + person(910, 1620, 0.46, face="smile", flip=True, **DE)
    out += ball_svg(540, 1300 - 140 * abs(math.sin(t * 4)), 80, old=True, rot=t * 140)
    return out + snow(t, 6)


SCENES = [
    dict(bg=bg_snow(1), fn=s0, h="Navidad de 1914", sub="Enemigos con un balón"),
    dict(bg=bg_snow(2, night=False), fn=s1, h="Primera Guerra Mundial", sub="Frente de Bélgica"),
    dict(bg=bg_snow(3), fn=s2, h="Fuera de las trincheras", sub="¡Feliz Navidad!"),
    dict(bg=bg_snow(4, night=False), fn=s3, h="Regalos... y un balón", sub="Partidillos en tierra de nadie"),
    dict(bg=bg_snow(5), fn=s4, h="La tregua de Navidad", sub="No oficial, y no duró"),
    dict(bg=bg_snow(6), fn=s5, h="¿Habrías salido a jugar?", sub="Comenta y sígueme"),
]

META = dict(
    title="Navidad de 1914: el partido IMPOSIBLE en la guerra",
    thumb="#26 TREGUA",
    description="Navidad de 1914, Primera Guerra Mundial: en el frente de Bélgica, soldados británicos y alemanes "
                "salieron de las trincheras, se felicitaron la Navidad, cambiaron regalos y en algunos sitios jugaron "
                "al fútbol. Locuras del fútbol #26.\n#shorts #navidad #futbol #historia #treguadenavidad",
    tags=["tregua de Navidad", "Navidad 1914", "fútbol en la guerra", "Primera Guerra Mundial", "historia del fútbol",
          "Locuras del fútbol", "curiosidades fútbol", "Navidad", "shorts"],
    pinned="¿Tú habrías salido a jugar? Mañana, Locuras del fútbol #28. Sígueme para no perdértelo.",
    related="Locuras del fútbol: recopilación '24 curiosidades del fútbol' (o el Short #8, el perro que encontró la Copa)",
    made_for_kids=False,
)

facts = [
    ("Navidad de 1914 (24-25 dic.), Primera Guerra Mundial: tregua no oficial en varios tramos del frente occidental, "
     "sobre todo en Flandes (Bélgica), entre soldados británicos y alemanes",
     "Imperial War Museums (iwm.org.uk, 'The real story of the Christmas truce'); BBC History / BBC News (2014, centenario)",
     "verificado"),
    ("Salieron de las trincheras, se felicitaron, cantaron y cambiaron regalos (tabaco, comida, botones)",
     "Imperial War Museums; National Army Museum (nam.ac.uk, 'Christmas truce 1914')",
     "verificado"),
    ("En algunos sitios se jugaron partidillos de fútbol improvisados en tierra de nadie (cartas de soldados)",
     "Imperial War Museums ('kickabouts'); BBC (2014); UEFA/FA conmemoración 2014",
     "verificado"),
    ("La tregua no fue oficial ni general y la guerra continuó (hasta 1918)",
     "National Army Museum; Imperial War Museums",
     "verificado"),
]
