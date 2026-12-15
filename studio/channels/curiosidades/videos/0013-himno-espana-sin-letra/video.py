"""CURIOSIDAD #13 — El himno de España no tiene letra oficial: el himno sin letra más antiguo del mundo."""
import math, random
from art import person, bg_stadium, trophy, bg_trophyroom
from core import ease, wt, confetti_fall

TAG = "CURIOSIDAD #13"

LINES = [
    "¡El himno de España no tiene letra! Por eso, en los partidos, todo el mundo hace: lo, lo, lo.",
    "Es uno de los poquísimos himnos del mundo sin letra oficial, junto a Bosnia, Kosovo y San Marino.",
    "Su música aparece escrita por primera vez en mil setecientos sesenta y uno, como una marcha militar.",
    "Se ha intentado ponerle letra varias veces, pero ninguna ha convencido a todos.",
    "Y tiene el récord Guinness al himno sin letra más antiguo del mundo.",
    "¿A que no lo sabías? ¡Sígueme para una curiosidad cada día!",
]

FONT = 'font-family="DejaVu Sans" font-weight="bold"'


# ---------------------------------------------------------------- fondos propios
def bg_grad(c1, c2, seed=1):
    random.seed(seed)
    o = [f'<defs><linearGradient id="g{seed}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c1}"/>'
         f'<stop offset="1" stop-color="{c2}"/></linearGradient></defs><rect width="1080" height="1920" fill="url(#g{seed})"/>']
    for _ in range(18):  # notas de fondo
        x, y = random.randint(0, 1000), random.randint(320, 1850)
        o.append(f'<text x="{x}" y="{y}" {FONT} font-size="{random.randint(50, 90)}" fill="#fff" opacity=".12">♪</text>')
    return "".join(o)


def bg_parchment(seed=3):
    random.seed(seed)
    o = ['<rect width="1080" height="1920" fill="#6f4518"/>']
    for i in range(0, 1920, 90):
        o.append(f'<rect x="0" y="{i}" width="1080" height="40" fill="#7f5539" opacity=".5"/>')
    return "".join(o)


# ---------------------------------------------------------------- dibujos propios
def note(x, y, k=1.0, col="#ffd60a", double=False):
    o = f'<g transform="translate({x:.0f},{y:.0f}) scale({k:.2f})" stroke="#111" stroke-width="6">'
    if double:
        o += ('<ellipse cx="-40" cy="40" rx="32" ry="24" fill="{c}" transform="rotate(-20 -40 40)"/>'
              '<ellipse cx="50" cy="20" rx="32" ry="24" fill="{c}" transform="rotate(-20 50 20)"/>'
              '<path d="M-12 36 V-90 L78 -110 V16" fill="none" stroke-width="10"/>'
              '<path d="M-12 -90 L78 -110 V-80 L-12 -60Z" fill="#111"/>').format(c=col)
    else:
        o += (f'<ellipse cx="0" cy="40" rx="34" ry="25" fill="{col}" transform="rotate(-20 0 40)"/>'
              '<path d="M28 34 V-100" fill="none" stroke-width="10"/>'
              '<path d="M28 -100 Q70 -70 60 -20 Q55 -60 28 -70Z" fill="#111"/>')
    return o + '</g>'


def bubble(x, y, k, txt, fs=70, w=360):
    return (f'<g transform="translate({x:.0f},{y:.0f}) scale({k:.2f})">'
            f'<rect x="{-w / 2}" y="-75" width="{w}" height="130" rx="60" fill="#fff" stroke="#111" stroke-width="7"/>'
            '<path d="M-40 52 L-70 110 L0 54Z" fill="#fff" stroke="#111" stroke-width="7"/>'
            f'<rect x="-46" y="46" width="44" height="14" fill="#fff"/>'
            f'<text y="15" {FONT} font-size="{fs}" text-anchor="middle" fill="#111">{txt}</text></g>')


def flag_es(x, y, k=1.0, t=0.0):
    w = 8 * math.sin(t * 5)
    return (f'<g transform="translate({x:.0f},{y:.0f}) scale({k:.2f})">'
            '<rect x="-10" y="-20" width="18" height="460" fill="#6c584c" stroke="#111" stroke-width="5"/>'
            f'<path d="M8 0 L158 {w:.0f} L308 0 L308 50 L158 {50 + w:.0f} L8 50Z" fill="#c60b1e"/>'
            f'<path d="M8 50 L158 {50 + w:.0f} L308 50 L308 150 L158 {150 + w:.0f} L8 150Z" fill="#ffc400"/>'
            f'<path d="M8 150 L158 {150 + w:.0f} L308 150 L308 200 L158 {200 + w:.0f} L8 200Z" fill="#c60b1e"/>'
            f'<path d="M8 0 L158 {w:.0f} L308 0 L308 200 L158 {200 + w:.0f} L8 200Z" fill="none" stroke="#111" stroke-width="7"/>'
            '</g>')


def sheet(x, y, k, t, year=""):
    """Partitura antigua (pergamino) con pentagrama y notas."""
    o = [f'<g transform="translate({x:.0f},{y:.0f}) scale({k:.2f})">',
         '<path d="M-330 -300 H330 V300 H-330Z" fill="#f4e3b2" stroke="#111" stroke-width="10"/>',
         '<ellipse cx="0" cy="-300" rx="350" ry="34" fill="#e9d08a" stroke="#111" stroke-width="8"/>',
         '<ellipse cx="0" cy="300" rx="350" ry="34" fill="#e9d08a" stroke="#111" stroke-width="8"/>']
    for s in (-170, 30):
        for i in range(5):
            o.append(f'<line x1="-280" y1="{s + i * 22}" x2="280" y2="{s + i * 22}" stroke="#6c584c" stroke-width="4"/>')
        for j in range(7):
            nx = -230 + j * 75
            ny = s + 44 + 22 * math.sin(j * 1.7 + s)
            o.append(f'<ellipse cx="{nx}" cy="{ny:.0f}" rx="16" ry="12" fill="#111" transform="rotate(-20 {nx} {ny:.0f})"/>'
                     f'<line x1="{nx + 14}" y1="{ny:.0f}" x2="{nx + 14}" y2="{ny - 70:.0f}" stroke="#111" stroke-width="5"/>')
    if year:
        o.append(f'<text y="250" {FONT} font-size="90" text-anchor="middle" fill="#9b2226">{year}</text>')
    return "".join(o) + '</g>'


def drum(x, y, k, t):
    hit = abs(math.sin(t * 8)) * 20
    return (f'<g transform="translate({x:.0f},{y:.0f}) scale({k:.2f})">'
            '<rect x="-110" y="-60" width="220" height="150" fill="#c60b1e" stroke="#111" stroke-width="8"/>'
            '<path d="M-110 -60 L-60 90 L0 -60 L60 90 L110 -60" fill="none" stroke="#ffc400" stroke-width="8"/>'
            '<ellipse cy="-60" rx="110" ry="30" fill="#f1faee" stroke="#111" stroke-width="8"/>'
            '<ellipse cy="90" rx="110" ry="30" fill="#c60b1e" stroke="#111" stroke-width="8"/>'
            f'<line x1="-150" y1="{-170 + hit:.0f}" x2="-30" y2="-70" stroke="#7f5539" stroke-width="14" stroke-linecap="round"/>'
            f'<line x1="150" y1="{-150 - hit:.0f}" x2="30" y2="-70" stroke="#7f5539" stroke-width="14" stroke-linecap="round"/>'
            '</g>')


def card(x, y, k, txt, fill="#fff", col="#111", fs=60, w=300):
    return (f'<g transform="translate({x},{y}) scale({k:.2f})"><rect x="{-w / 2}" y="-60" width="{w}" height="110" rx="26" fill="{fill}" stroke="#111" stroke-width="6"/>'
            f'<text y="18" {FONT} font-size="{fs}" text-anchor="middle" fill="{col}">{txt}</text></g>')


def paper(x, y, k, rot, crossed):
    o = (f'<g transform="translate({x:.0f},{y:.0f}) rotate({rot:.0f}) scale({k:.2f})">'
         '<rect x="-110" y="-140" width="220" height="280" fill="#fff" stroke="#111" stroke-width="7"/>')
    for i in range(6):
        o += f'<line x1="-75" y1="{-95 + i * 38}" x2="{75 - (i % 2) * 40}" y2="{-95 + i * 38}" stroke="#adb5bd" stroke-width="10"/>'
    if crossed:
        o += '<path d="M-90 -120 L90 120 M90 -120 L-90 120" stroke="#e63946" stroke-width="22" stroke-linecap="round"/>'
    return o + '</g>'


# ---------------------------------------------------------------- escenas
def s0(t, a, W, D):  # estadio: aficionado con bandera tararea "lo, lo, lo"
    tl = wt(W, "hace", D * 0.7)
    out = flag_es(150, 1050, 0.75, t)
    out += person(600, 1620, 0.85, skin="light", hair="short", haircol="#3d2b1f", shirt="#c60b1e",
                  pants="#22223b", face="joy" if t >= tl else "smile", mouth=a if a > 0.05 else None,
                  hands=((-150, -230), (150, -230)) if t >= tl else None)
    if t >= tl:
        for i in range(3):
            ti = tl + 0.3 * i
            if t >= ti:
                out += bubble(330 + i * 230, 820 - i * 60 + 10 * math.sin(t * 3 + i), ease((t - ti) / 0.25), "lo", 70, 170)
        for i in range(4):
            ph = (t * 0.5 + i * 0.25) % 1
            out += note(250 + i * 200, 1150 - ph * 500, 0.8, double=i % 2 == 0)
    return out


def s1(t, a, W, D):  # cuatro tarjetas: España, Bosnia, Kosovo, San Marino, con notas sin letra
    names = (("ESPAÑA", "España"), ("BOSNIA", "Bosnia"), ("KOSOVO", "Kosovo"), ("SAN MARINO", "Marino"))
    out = ""
    t0 = wt(W, "poquísimos", D * 0.2)
    if t >= t0:
        out += card(540, 760, ease((t - t0) / 0.3), "himnos SIN letra", "#ffd60a", "#111", 58, 560)
    for i, (lab, key) in enumerate(names):
        ti = wt(W, key, D * (0.15 + 0.2 * i)) if key != "España" else t0 + 0.3
        if t >= ti:
            e = ease((t - ti) / 0.3)
            cx, cy = 300 + (i % 2) * 480, 1050 + (i // 2) * 330
            out += card(cx, cy, e, lab, "#fff", "#c60b1e" if i == 0 else "#023047", 50, 400)
            out += note(cx, cy + 150 + 10 * math.sin(t * 4 + i), e * 0.6, col="#4cc9f0")
    return out


def s2(t, a, W, D):  # partitura antigua con 1761 + tambor militar
    ty, tm = wt(W, "sesenta", D * 0.5), wt(W, "militar", D * 0.85)
    out = sheet(540, 1000, ease(t / 0.5) * 0.95 + 0.01, t, "1761" if t >= ty else "")
    if t >= tm:
        out += drum(540, 1580, ease((t - tm) / 0.3), t)
    return out


def s3(t, a, W, D):  # papeles con letras propuestas, todos tachados
    tv, tn = wt(W, "varias", D * 0.35), wt(W, "ninguna", D * 0.65)
    out = person(540, 1700, 0.7, skin="tan", hair="short", haircol="#22223b", shirt="#2a9d8f",
                 pants="#22223b", face="sad" if t >= tn else "smile", mouth=a if a > 0.05 else None)
    for i, (px, py, r) in enumerate(((260, 900, -12), (540, 820, 4), (820, 900, 14))):
        ti = tv + 0.25 * i
        if t >= ti:
            out += paper(px, py, ease((t - ti) / 0.3), r, t >= tn + 0.2 * i)
    return out


def s4(t, a, W, D):  # trofeo del récord
    tg, ta = wt(W, "Guinness", D * 0.35), wt(W, "antiguo", D * 0.8)
    out = ""
    if t >= tg * 0.7:
        out += trophy(540, 1350, 1.5 * ease((t - tg * 0.7) / 0.4) + 0.01)
        out += note(330, 900 + 20 * math.sin(t * 3), 0.9) + note(760, 880 + 20 * math.cos(t * 3), 0.9, double=True)
    if t >= ta:
        out += card(540, 1560, ease((t - ta) / 0.3), "¡el más antiguo!", "#ffd60a", "#111", 56, 520)
    return out


def s5(t, a, W, D):  # CTA
    out = confetti_fall(t, 43, 80)
    out += flag_es(130, 900 + 20 * math.sin(t * 2), 0.7, t)
    out += person(680, 1520 - abs(math.sin(t * 4)) * 70, 0.85, skin="light", hair="short", haircol="#6c584c",
                  shirt="#ffc400", pants="#22223b", face="joy", mouth=a if a > 0.05 else None,
                  hands=((-160, -200), (160, -200)))
    return out


SCENES = [
    dict(bg=bg_stadium(True, 4), fn=s0, h="El himno de España", sub="¡no tiene letra!"),
    dict(bg=bg_grad("#3a0ca3", "#4361ee", 2), fn=s1, h="Sin letra oficial", sub="solo un puñado en el mundo"),
    dict(bg=bg_parchment(), fn=s2, h="Partitura de 1761", sub="una marcha militar"),
    dict(bg=bg_grad("#264653", "#2a9d8f", 4), fn=s3, h="¿Ponerle letra?", sub="ninguna convenció a todos"),
    dict(bg=bg_trophyroom(), fn=s4, h="Récord Guinness", sub="el himno sin letra más antiguo"),
    dict(bg=bg_grad("#c60b1e", "#ffc400", 6), fn=s5, h="¿A que no lo sabías?", sub="Sígueme: una curiosidad cada día"),
]

META = dict(
    title="¿Por qué el HIMNO DE ESPAÑA no tiene LETRA?",
    thumb="¡SIN LETRA!",
    description="La Marcha Real, el himno de España, no tiene letra oficial: por eso en los partidos se tararea "
                "«lo, lo, lo». Solo un puñado de himnos del mundo no tienen letra (España, Bosnia y Herzegovina, "
                "Kosovo y San Marino). Su partitura más antigua es de 1761 y, según Guinness World Records, es el "
                "himno sin letra más antiguo del mundo. ¿A que no lo sabías? "
                "#shorts #curiosidades #españa #himno #marchareal #sabiasque #datoscuriosos",
    tags=["curiosidades", "himno de España", "Marcha Real", "música", "España", "récords", "Guinness",
          "datos curiosos", "sabías que", "shorts"],
    made_for_kids=False,
)

facts = [
    ("El himno de España (Marcha Real) no tiene letra oficial",
     "Wikipedia ('Marcha Real'); Classic FM / classical-music.com ('Spain national anthem: why no lyrics') — consultadas el 15/12/2026",
     "verificado"),
    ("Solo unos pocos himnos nacionales carecen de letra: España, Bosnia y Herzegovina (Intermeco), Kosovo (Europa) y San Marino",
     "WorldAtlas ('Which country's national anthem has no words'); Wikipedia — 15/12/2026",
     "verificado (Kosovo no es reconocido por todos los países; por eso se dice 'poquísimos', no 'solo cuatro')"),
    ("La primera partitura conocida de la Marcha Real es de 1761 (Libro de Ordenanza de los toques militares de la Infantería Española, Manuel de Espinosa); era una marcha militar",
     "Wikipedia ('Marcha Real'); Guinness World Records ('Oldest wordless national anthem') — 15/12/2026",
     "verificado"),
    ("Hubo letras no oficiales (p. ej. la de Pemán en el franquismo) y un intento de 2007 del Comité Olímpico Español que se retiró; ninguna es oficial",
     "Wikipedia ('Marcha Real'); El Tiempo ('Por qué el himno de España no tiene letra') — 15/12/2026",
     "verificado"),
    ("Guinness World Records: la Marcha Real es el himno nacional sin letra más antiguo",
     "Guinness World Records ('Oldest wordless national anthem'); Classic FM — 15/12/2026",
     "verificado"),
]
