"""CURIOSIDAD #14 — En los caballitos de mar, el que se queda embarazado es el macho."""
import math, random
from art import person
from core import ease, wt, confetti_fall

TAG = "CURIOSIDAD #14"

LINES = [
    "¡En los caballitos de mar, el que se queda embarazado es el papá!",
    "La hembra deposita sus huevos en una bolsa que el macho tiene en la tripa.",
    "Allí él los fecunda y los protege durante unas dos a cuatro semanas.",
    "Y luego da a luz: ¡puede soltar hasta mil crías de golpe!",
    "Nacen como caballitos en miniatura y se van nadando solos desde el primer día.",
    "¿A que no lo sabías? ¡Sígueme para una curiosidad cada día!",
]

FONT = 'font-family="DejaVu Sans" font-weight="bold"'


# ---------------------------------------------------------------- fondos propios
def bg_sea(c1, c2, seed=1, weeds=True):
    random.seed(seed)
    o = [f'<defs><linearGradient id="g{seed}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c1}"/>'
         f'<stop offset="1" stop-color="{c2}"/></linearGradient></defs><rect width="1080" height="1920" fill="url(#g{seed})"/>']
    for i in range(5):  # rayos de luz
        x = random.randint(0, 1000)
        o.append(f'<path d="M{x} 0 L{x + 120} 0 L{x + 320} 1920 L{x + 160} 1920Z" fill="#fff" opacity=".05"/>')
    for _ in range(22):  # burbujas
        x, y, r = random.randint(20, 1060), random.randint(300, 1880), random.randint(6, 22)
        o.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="#fff" stroke-width="3" opacity=".25"/>')
    o.append('<path d="M0 1800 Q270 1740 540 1790 Q810 1840 1080 1770 V1920 H0Z" fill="#e9c46a"/>')
    if weeds:
        for i in range(7):
            x = 60 + i * 160 + random.randint(-30, 30)
            h = random.randint(220, 420)
            o.append(f'<path d="M{x} 1800 Q{x - 50} {1800 - h / 2} {x + 10} {1800 - h} Q{x + 40} {1800 - h / 2} {x + 20} 1800Z" '
                     f'fill="#2a9d8f" stroke="#1b4332" stroke-width="5" opacity=".85"/>')
    return "".join(o)


# ---------------------------------------------------------------- dibujos propios
def seahorse(x, y, k=1.0, col="#f4a261", belly=0.0, mouth=0.0, flip=False, tilt=0, face="smile", bow=False):
    """Caballito de mar de dibujos (mirando a la derecha). belly 0..1 = tamaño de la bolsa (embarazo)."""
    sx = -k if flip else k
    pr = 40 + 70 * belly
    o = [f'<g transform="translate({x:.0f},{y:.0f}) rotate({tilt:.0f}) scale({sx:.2f},{k:.2f})" stroke="#111" stroke-width="7" stroke-linejoin="round">']
    # cola enroscada
    o.append(f'<path d="M-10 150 Q-30 260 30 300 Q90 330 90 270 Q88 230 45 240 Q20 250 35 275" fill="none" stroke="{col}" stroke-width="34" stroke-linecap="round"/>'
             '<path d="M-10 150 Q-30 260 30 300 Q90 330 90 270 Q88 230 45 240 Q20 250 35 275" fill="none" stroke="#111" stroke-width="4" opacity=".0"/>')
    # aleta dorsal
    o.append(f'<path d="M-60 0 Q-140 -20 -120 60 Q-100 40 -60 60Z" fill="#ffd166"/>')
    # cuerpo
    o.append(f'<path d="M-20 -150 Q-80 -60 -60 40 Q-40 130 -10 170 Q40 140 30 60 Q20 -10 40 -80 Z" fill="{col}"/>')
    # bolsa (tripa)
    o.append(f'<ellipse cx="{10 + pr * 0.35:.0f}" cy="70" rx="{pr * 0.75:.0f}" ry="{pr:.0f}" fill="#ffe8a3"/>')
    for i in range(4):
        o.append(f'<path d="M-50 {-40 + i * 45} Q-10 {-30 + i * 45} 25 {-45 + i * 45}" fill="none" stroke-width="4" opacity=".5"/>')
    # cabeza + hocico
    o.append(f'<path d="M-50 -170 Q-40 -250 30 -240 Q70 -230 60 -190 L150 -175 Q165 -160 150 -145 L50 -140 Q10 -110 -20 -130 Z" fill="{col}"/>')
    o.append(f'<path d="M-30 -235 L-20 -280 L0 -240 L15 -285 L30 -240Z" fill="#ffd166" stroke-width="5"/>')  # corona
    m = 6 + 14 * mouth
    o.append(f'<ellipse cx="155" cy="-160" rx="7" ry="{m:.0f}" fill="#7a1f1f" stroke-width="4"/>')
    if face == "joy":
        o.append('<path d="M-5 -195 Q15 -220 35 -195" fill="none" stroke-width="7"/>')
    else:
        o.append('<circle cx="15" cy="-195" r="20" fill="#fff" stroke-width="5"/><circle cx="21" cy="-193" r="10" fill="#111"/>')
    o.append('<circle cx="40" cy="-160" r="12" fill="#ff8fab" stroke="none" opacity=".7"/>')
    if bow:
        o.append('<path d="M-30 -250 L-70 -275 L-70 -225Z M-30 -250 L10 -275 L10 -225Z" fill="#ef476f" stroke-width="5"/>')
    return "".join(o) + '</g>'


def baby(x, y, k, t, i):
    return seahorse(x, y, k, col=("#f4a261", "#ffb4a2", "#ffd166", "#90e0ef")[i % 4], tilt=8 * math.sin(t * 4 + i),
                    flip=i % 2 == 1)


def egg(x, y, r=14):
    return f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r}" fill="#ff9f1c" stroke="#111" stroke-width="4"/><circle cx="{x - 4:.0f}" cy="{y - 4:.0f}" r="4" fill="#fff"/>'


def card(x, y, k, txt, fill="#fff", col="#111", fs=60, w=300):
    return (f'<g transform="translate({x},{y}) scale({k:.2f})"><rect x="{-w / 2}" y="-60" width="{w}" height="110" rx="26" fill="{fill}" stroke="#111" stroke-width="6"/>'
            f'<text y="18" {FONT} font-size="{fs}" text-anchor="middle" fill="{col}">{txt}</text></g>')


def calendar(x, y, k, weeks):
    o = [f'<g transform="translate({x},{y}) scale({k:.2f})" stroke="#111" stroke-width="6">',
         '<rect x="-170" y="-150" width="340" height="300" rx="20" fill="#fff"/>',
         '<rect x="-170" y="-150" width="340" height="80" rx="20" fill="#e63946"/>',
         f'<text y="-90" {FONT} font-size="44" text-anchor="middle" fill="#fff" stroke="none">SEMANAS</text>',
         f'<text y="90" {FONT} font-size="150" text-anchor="middle" fill="#111" stroke="none">{weeks}</text></g>']
    return "".join(o)


# ---------------------------------------------------------------- escenas
def s0(t, a, W, D):  # papá caballito con tripa enorme + carteles
    tp = wt(W, "papá", D * 0.75)
    out = seahorse(560, 1150 + 25 * math.sin(t * 2), 1.5, col="#f4a261", belly=0.25 + 0.75 * ease(t / (tp + 0.3)),
                   mouth=a, face="joy" if t >= tp else "smile")
    if t >= tp:
        out += card(540, 1640, ease((t - tp) / 0.3), "¡EL PAPÁ!", "#ffd60a", "#111", 70, 420)
    return out


def s1(t, a, W, D):  # la hembra pasa los huevos a la bolsa del macho
    th, tb = wt(W, "huevos", D * 0.3), wt(W, "bolsa", D * 0.55)
    out = seahorse(300, 1150 + 15 * math.sin(t * 2), 1.0, col="#ff8fab", bow=True, mouth=a * 0.5)
    out += seahorse(780, 1150 + 15 * math.cos(t * 2), 1.0, col="#f4a261", flip=True, belly=0.3 if t < tb else 0.6)
    if t >= th:
        for i in range(8):
            ph = ((t - th) * 0.8 + i * 0.12) % 1
            ex = 380 + ph * 330
            ey = 1210 + 40 * math.sin(ph * 3.14) - i % 3 * 18
            out += egg(ex, ey)
    if t >= tb:
        out += card(780, 780, ease((t - tb) / 0.3), "bolsa incubadora", "#fff", "#023047", 46, 520)
    return out


def s2(t, a, W, D):  # macho con bolsa llena + calendario
    ts = wt(W, "semanas", D * 0.8)
    wk = "2-4"
    out = seahorse(360, 1200 + 20 * math.sin(t * 2), 1.15, col="#f4a261", belly=0.75, mouth=a * 0.4)
    out += calendar(800, 900, ease((t - wt(W, "protege", D * 0.4)) / 0.4) * 0.95 + 0.01, wk)
    if t >= ts:
        out += card(800, 1160, ease((t - ts) / 0.3), "de embarazo", "#ffd60a", "#111", 50, 360)
    return out


def s3(t, a, W, D):  # parto: salen crías en masa
    tl, tm = wt(W, "luz", D * 0.3), wt(W, "mil", D * 0.7)
    out = seahorse(300, 1200, 1.15, col="#f4a261", belly=max(0.1, 0.9 - 0.8 * ease((t - tl) / 1.5)),
                   mouth=a, face="joy" if t >= tm else "smile")
    if t >= tl:
        random.seed(7)
        n = 40 if t >= tm else 12
        for i in range(n):
            st = tl + random.uniform(0, 1.5)
            if t < st:
                continue
            p = (t - st) * random.uniform(0.25, 0.5)
            bx = 380 + p * random.uniform(500, 900)
            by = 1260 - p * random.uniform(-200, 600)
            if bx < 1040 and 300 < by < 1780:
                out += baby(bx, by, 0.16, t, i)
    if t >= tm:
        out += card(700, 650, ease((t - tm) / 0.3), "¡hasta 1000 crías!", "#ffd60a", "#111", 58, 520)
    return out


def s4(t, a, W, D):  # crías nadando solas
    tn = wt(W, "nadando", D * 0.6)
    out = ""
    for i in range(6):
        sp = 1.6 if t >= tn else 0.5
        bx = (150 + i * 170 + t * 60 * sp * (1 + i % 3 * 0.3)) % 1180 - 50
        by = 900 + (i % 3) * 260 + 30 * math.sin(t * 3 + i)
        out += baby(bx, by, 0.42, t, i)
    if t >= tn:
        out += card(540, 1640, ease((t - tn) / 0.3), "¡solos desde el día 1!", "#fff", "#023047", 50, 640)
    return out


def s5(t, a, W, D):  # CTA
    out = confetti_fall(t, 44, 70)
    out += seahorse(330, 1250 - abs(math.sin(t * 3)) * 50, 1.0, col="#f4a261", face="joy")
    out += person(760, 1560 - abs(math.sin(t * 4)) * 60, 0.8, skin="tan", hair="short", haircol="#3d2b1f",
                  shirt="#00b4d8", pants="#22223b", face="joy", mouth=a if a > 0.05 else None,
                  hands=((-160, -200), (160, -200)))
    return out


SCENES = [
    dict(bg=bg_sea("#48cae4", "#023e8a", 1), fn=s0, h="Caballito de mar", sub="el embarazado es el papá"),
    dict(bg=bg_sea("#90e0ef", "#0077b6", 2), fn=s1, h="Ella pone los huevos", sub="en la bolsa de él"),
    dict(bg=bg_sea("#00b4d8", "#03045e", 3, weeds=False), fn=s2, h="Él los incuba", sub="dentro de su bolsa"),
    dict(bg=bg_sea("#4cc9f0", "#3a0ca3", 4), fn=s3, big="1000", h="¡Parto en masa!", sub="hasta mil crías de golpe"),
    dict(bg=bg_sea("#caf0f8", "#0096c7", 5), fn=s4, h="Mini caballitos", sub="se las apañan solos"),
    dict(bg=bg_sea("#0077b6", "#7209b7", 6), fn=s5, h="¿A que no lo sabías?", sub="Sígueme: una curiosidad cada día"),
]

META = dict(
    title="El animal en el que el PAPÁ se queda EMBARAZADO",
    thumb="¡PAPÁ EMBARAZADO!",
    description="En los caballitos de mar, el que se queda embarazado es el macho: la hembra deposita los huevos en "
                "una bolsa que él tiene en el vientre, allí los fecunda y los incuba unas 2-4 semanas, y luego da a "
                "luz a decenas o hasta unas mil crías de golpe, que nacen como caballitos en miniatura y se valen "
                "solas. ¿A que no lo sabías? "
                "#shorts #curiosidades #caballitodemar #animales #mar #sabiasque #datoscuriosos",
    tags=["curiosidades", "caballito de mar", "animales marinos", "embarazo masculino", "océano", "animales",
          "datos curiosos", "sabías que", "shorts"],
    made_for_kids=False,
)

facts = [
    ("En los caballitos de mar (género Hippocampus) el macho es el que se queda embarazado: la hembra deposita los huevos en la bolsa incubadora del macho",
     "NOAA Ocean Service ('Do seahorses really carry their young?', oceanservice.noaa.gov/facts/seahorse.html); National Geographic ('Seahorse Fathers Take Reins in Childbirth', 2002) — consultadas el 16/12/2026",
     "verificado"),
    ("El macho fecunda los huevos dentro de la bolsa y los incuba (protección, oxígeno, control del medio) unas 2-4 semanas según la especie",
     "National Geographic (2002); Phys.org / revista Placenta 2022 ('Seahorse fathers give birth in a unique way') — 16/12/2026",
     "verificado"),
    ("En cada parto salen de unas pocas docenas hasta unas 1000 crías (NOAA); National Geographic cita hasta 2000 en especies grandes",
     "NOAA Ocean Service; National Geographic (2002) — 16/12/2026",
     "verificado"),
    ("Las crías nacen como adultos en miniatura y no reciben cuidado parental tras el parto (nadan solas)",
     "National Geographic (2002); NOAA Ocean Service — 16/12/2026",
     "verificado"),
]
