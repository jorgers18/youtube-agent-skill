"""DATO LOCO #19 — En 1938, con España partida en dos por la Guerra Civil, hubo DOS sorteos de Navidad (Barcelona y Burgos), el mismo día.

Ganchos candidatos (CRECIMIENTO.md):
  1. "¡Un año hubo dos Gordos de Navidad!"                    (esto no debería existir)  <- ELEGIDO
  2. "La Lotería de Navidad sobrevivió a una guerra."         (contradicción)
  3. "¿Qué pasa con el Gordo si España se parte en dos?"      (pregunta con conflicto)
Bucle: la última frase acaba en "y recuerda que…" y enlaza con la primera.
Tema del momento: sorteo de Navidad del 22 de diciembre.
"""
import math, random
from art import person
from core import ease, wt, confetti_fall

TAG = "DATO LOCO #19"

LINES = [
    "¡Un año hubo dos Gordos de Navidad!",
    "Fue en mil novecientos treinta y ocho, en plena Guerra Civil, con España partida en dos.",
    "Cada bando organizó su propio sorteo: uno en Barcelona y otro en Burgos.",
    "Y los dos se celebraron el mismo día: el veintidós de diciembre.",
    "Este sorteo existe desde mil ochocientos doce, y ni una guerra lo pudo parar.",
    "¿Qué harías tú con el Gordo? Comenta y sígueme. Y recuerda que…",
]

FONT = 'font-family="DejaVu Sans" font-weight="bold"'


# ---------------------------------------------------------------- fondos
def bg_sky(c1, c2, seed=1, snow=0, ground=None):
    random.seed(seed)
    o = [f'<defs><linearGradient id="g{seed}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c1}"/>'
         f'<stop offset="1" stop-color="{c2}"/></linearGradient></defs><rect width="1080" height="1920" fill="url(#g{seed})"/>']
    for _ in range(snow):
        x, y = random.randint(0, 1080), random.randint(250, 1900)
        o.append(f'<circle cx="{x}" cy="{y}" r="{random.choice((3, 4, 6))}" fill="#fff" opacity="{random.uniform(.3, .9):.2f}"/>')
    if ground:
        o.append(f'<path d="M0 1580 Q270 1520 540 1570 T1080 1540 L1080 1920 L0 1920 Z" fill="{ground}"/>')
    return "".join(o)


def bg_half(seed=1):
    """Pantalla partida: izquierda roja, derecha azul, raya en medio."""
    o = ['<rect width="540" height="1920" fill="#9d0208"/><rect x="540" width="540" height="1920" fill="#03045e"/>']
    random.seed(seed)
    for _ in range(50):
        x, y = random.randint(0, 1080), random.randint(250, 1900)
        o.append(f'<circle cx="{x}" cy="{y}" r="{random.choice((3, 4, 5))}" fill="#fff" opacity="{random.uniform(.3, .8):.2f}"/>')
    o.append('<rect x="528" y="0" width="24" height="1920" fill="#111"/>')
    return "".join(o)


# ---------------------------------------------------------------- dibujos propios
def card(x, y, k, txt, fill="#fff", col="#111", fs=60, w=300):
    return (f'<g transform="translate({x},{y}) scale({k:.2f})"><rect x="{-w / 2}" y="-60" width="{w}" height="110" rx="26" fill="{fill}" stroke="#111" stroke-width="6"/>'
            f'<text y="18" {FONT} font-size="{fs}" text-anchor="middle" fill="{col}">{txt}</text></g>')


def bola(x, y, k, num, rot=0):
    return (f'<g transform="translate({x:.0f},{y:.0f}) rotate({rot:.1f}) scale({k:.2f})">'
            '<circle r="70" fill="#fff8e7" stroke="#111" stroke-width="7"/><circle cx="-22" cy="-24" r="14" fill="#fff" opacity=".9"/>'
            f'<text y="20" {FONT} font-size="56" text-anchor="middle" fill="#111">{num}</text></g>')


def bombo(x, y, k, t, col="#ffd166"):
    """Bombo de la lotería girando, con bolitas dentro."""
    o = [f'<g transform="translate({x:.0f},{y:.0f}) scale({k:.2f})" stroke="#111" stroke-width="9" stroke-linejoin="round">',
         '<path d="M-220 330 L-160 120 L160 120 L220 330 Z" fill="#7f5539"/>',
         f'<circle r="250" fill="{col}" opacity=".35"/>']
    random.seed(4)
    for i in range(14):
        a = t * 3 + i * 0.9
        r = 60 + (i * 37) % 150
        o.append(f'<circle cx="{r * math.cos(a):.0f}" cy="{r * math.sin(a) * 0.8 + 40:.0f}" r="24" fill="#fff8e7" stroke-width="5"/>')
    o.append(f'<g transform="rotate({t * 60:.1f})">')
    for i in range(8):
        a = i * math.pi / 4
        o.append(f'<line x1="0" y1="0" x2="{250 * math.cos(a):.0f}" y2="{250 * math.sin(a):.0f}" stroke="{col}" stroke-width="12"/>')
    o.append('</g>')
    o.append(f'<circle r="250" fill="none" stroke="{col}" stroke-width="22"/><circle r="250" fill="none"/><circle r="30" fill="{col}"/>')
    return "".join(o) + '</g>'


def decimo(x, y, k, rot, num="", fill="#ffe8a3"):
    return (f'<g transform="translate({x:.0f},{y:.0f}) rotate({rot:.1f}) scale({k:.2f})" stroke="#111" stroke-width="6">'
            f'<rect x="-210" y="-110" width="420" height="220" rx="14" fill="{fill}"/>'
            '<rect x="-190" y="-90" width="120" height="180" rx="10" fill="#e9c46a"/>'
            '<circle cx="-130" cy="0" r="40" fill="#d62828"/>'
            f'<text x="60" y="-20" {FONT} font-size="38" text-anchor="middle" fill="#111" stroke="none">NAVIDAD</text>'
            f'<text x="60" y="50" {FONT} font-size="54" text-anchor="middle" fill="#d62828" stroke="none">{num}</text></g>')


def calendario(x, y, k, top, num, sub):
    return (f'<g transform="translate({x:.0f},{y:.0f}) scale({k:.2f})" stroke="#111" stroke-width="8">'
            '<rect x="-170" y="-200" width="340" height="380" rx="26" fill="#fff"/>'
            '<path d="M-170 -110 L-170 -174 Q-170 -200 -144 -200 L144 -200 Q170 -200 170 -174 L170 -110 Z" fill="#d62828"/>'
            f'<text y="-135" {FONT} font-size="44" text-anchor="middle" fill="#fff" stroke="none">{top}</text>'
            f'<text y="80" {FONT} font-size="170" text-anchor="middle" fill="#111" stroke="none">{num}</text>'
            f'<text y="150" {FONT} font-size="36" text-anchor="middle" fill="#555" stroke="none">{sub}</text></g>')


def gorro(x, y, k):
    return (f'<g transform="translate({x:.0f},{y:.0f}) scale({k:.2f})" stroke="#111" stroke-width="7">'
            '<path d="M-90 0 Q-40 -170 110 -120 Q30 -110 90 0 Z" fill="#d62828"/><rect x="-105" y="-10" width="210" height="44" rx="20" fill="#fff"/>'
            '<circle cx="115" cy="-120" r="26" fill="#fff"/></g>')


# ---------------------------------------------------------------- escenas
def s0(t, a, W, D):  # gancho: dos bombos a la vez
    tg = wt(W, "Gordos", D * 0.6)
    out = bombo(300, 1080, 0.85, t, "#ffd166") + bombo(780, 1080, 0.85, -t, "#ffd166")
    out += gorro(300, 860, 0.8) + gorro(780, 860, 0.8)
    if t >= tg:
        k = ease((t - tg) / 0.3)
        out += bola(300, 1520, k, "1", t * 40) + bola(780, 1520, k, "2", -t * 40)
        out += card(540, 1730, k, "¡DOS GORDOS!", "#ffd60a", "#111", 70, 620)
    return out


def s1(t, a, W, D):  # 1938, España partida en dos
    tg, tp = wt(W, "Guerra", D * 0.45), wt(W, "partida", D * 0.75)
    out = calendario(540, 820, ease(t / 0.4), "AÑO", "1938", "DICIEMBRE")
    if t >= tg:
        out += card(540, 1180, ease((t - tg) / 0.3), "GUERRA CIVIL", "#111", "#fff", 60, 560)
    if t >= tp:
        sep = 140 * ease((t - tp) / 0.5)
        out += (f'<g transform="translate({-sep:.0f},0)"><path d="M180 1380 L540 1300 L540 1700 L200 1720 Z" fill="#e9c46a" stroke="#111" stroke-width="8"/></g>'
                f'<g transform="translate({sep:.0f},0)"><path d="M540 1300 L900 1360 L880 1720 L540 1700 Z" fill="#e9c46a" stroke="#111" stroke-width="8"/></g>')
    return out


def s2(t, a, W, D):  # Barcelona | Burgos
    tb, tu = wt(W, "Barcelona", D * 0.6), wt(W, "Burgos", D * 0.85)
    out = card(540, 700, ease(t / 0.4), "UN SORTEO POR BANDO", "#fff", "#111", 52, 820)
    if t >= tb:
        k = ease((t - tb) / 0.3)
        out += bombo(270, 1150, 0.6 * k, t) + card(270, 1530, k, "BARCELONA", "#fff", "#9d0208", 46, 420)
    if t >= tu:
        k = ease((t - tu) / 0.3)
        out += bombo(810, 1150, 0.6 * k, -t) + card(810, 1530, k, "BURGOS", "#fff", "#03045e", 46, 420)
    return out


def s3(t, a, W, D):  # el mismo día: 22 de diciembre
    tv = wt(W, "veintidós", D * 0.6)
    out = decimo(300, 900, 0.9, -8 + 3 * math.sin(t * 2), "22-XII") + decimo(780, 900, 0.9, 8 - 3 * math.sin(t * 2), "22-XII")
    if t >= tv:
        out += calendario(540, 1420, ease((t - tv) / 0.35), "DICIEMBRE", "22", "EL MISMO DÍA")
    return out


def s4(t, a, W, D):  # desde 1812, ni una guerra lo paró
    tm, tg = wt(W, "doce", D * 0.4), wt(W, "guerra", D * 0.75)
    out = bombo(540, 1100, 0.9 + 0.03 * math.sin(t * 3), t)
    if t >= tm:
        out += card(540, 700, ease((t - tm) / 0.3), "DESDE 1812", "#ffd60a", "#111", 72, 560)
    if t >= tg:
        k = ease((t - tg) / 0.3)
        out += f'<g transform="translate(540,1600) rotate(-6) scale({k:.2f})"><rect x="-380" y="-70" width="760" height="130" rx="20" fill="#d62828" stroke="#111" stroke-width="8"/><text y="22" {FONT} font-size="58" text-anchor="middle" fill="#fff">NI UNA GUERRA LO PARÓ</text></g>'
    return out


def s5(t, a, W, D):  # CTA + bucle (vuelven los dos Gordos)
    out = confetti_fall(t, 19, 70)
    out += decimo(300, 1250, 0.7, -10 + 5 * math.sin(t * 3), "¿?")
    out += person(740, 1580 - abs(math.sin(t * 4)) * 50, 0.8, skin="tan", hair="short", haircol="#3d2b1f",
                  shirt="#d62828", pants="#22223b", face="joy", mouth=a if a > 0.05 else None,
                  hands=((-160, -200), (160, -200)))
    out += card(540, 760, ease(t / 0.4), "¿QUÉ HARÍAS CON EL GORDO?", "#fff", "#9d0208", 48, 940)
    return out


SCENES = [
    dict(bg=bg_sky("#9d0208", "#370617", 1, snow=60), fn=s0, big="#19", h="Dos Gordos", sub="el mismo año"),
    dict(bg=bg_sky("#6c757d", "#212529", 2), fn=s1, h="1938", sub="España partida en dos"),
    dict(bg=bg_half(3), fn=s2, h="Dos sorteos", sub="uno en cada bando"),
    dict(bg=bg_sky("#ffe8d6", "#e9c46a", 4), fn=s3, h="El mismo día", sub="22 de diciembre"),
    dict(bg=bg_sky("#003049", "#14213d", 5, snow=70), fn=s4, h="Desde 1812", sub="no ha fallado nunca"),
    dict(bg=bg_sky("#d62828", "#6a040f", 6, snow=50, ground="#fff"), fn=s5, h="¿Y tú?", sub="Comenta y sígueme"),
]

META = dict(
    title="Lotería de Navidad: el año IMPOSIBLE de los dos Gordos",
    thumb="DATO LOCO #19: ¡DOS GORDOS!",
    description="Lotería de Navidad: en 1938, en plena Guerra Civil y con España partida en dos, hubo dos sorteos de "
                "Navidad el mismo día, el 22 de diciembre: uno en Barcelona y otro en Burgos. El sorteo se celebra "
                "desde 1812 (Cádiz) y ni la guerra lo paró. ¿Qué harías tú con el Gordo? "
                "#shorts #loteriadenavidad #elgordo #curiosidades #navidad",
    tags=["lotería de Navidad", "el Gordo", "sorteo de Navidad", "22 de diciembre", "historia de España",
          "Guerra Civil", "curiosidades", "dato loco", "datos curiosos", "Navidad", "sabías que", "shorts"],
    made_for_kids=False,
    pinned="¿Qué harías tú si te tocara el Gordo este 22 de diciembre? 🎄 Cuéntamelo aquí abajo. "
           "Esta noche, Dato loco #20. ¡Sígueme para no perdértelo!",
    related="Dato loco #16: La primera canción que sonó en el espacio fue un villancico (0016-jingle-bells-espacio)",
)

facts = [
    ("En 1938, durante la Guerra Civil, hubo dos sorteos de Navidad: uno del bando republicano en Barcelona y otro del bando sublevado en Burgos",
     "Xataka ('En 1938 España estaba dividida en dos. Así que se entregaron dos Gordos', xataka.com/magnet); "
     "El Independiente ('Sorteo rojo y sorteo franquista', 19/12/2020); Vozpópuli ('En 1938 la Lotería de Navidad dejó dos Gordos') — consultadas el 20/12/2026",
     "verificado (prensa)"),
    ("Ambos sorteos de 1938 se celebraron el mismo día, el 22 de diciembre",
     "Xataka; Vozpópuli — 20/12/2026",
     "verificado (prensa; sin fuente primaria leída)"),
    ("El primer sorteo de Navidad se celebró en 1812 en Cádiz (18/12/1812) y se celebra cada año desde entonces",
     "Loterías y Apuestas del Estado ('Historia de la Lotería de Navidad', loteriasyapuestas.es); Público ('¿Cuál es el verdadero origen de la Lotería de Navidad?') — 20/12/2026",
     "verificado"),
    ("Evitados por no contrastados: números premiados de 1938 y supuestos dos Gordos en 1937 (una sola fuente)",
     "esdiario; otros — 20/12/2026",
     "descartado"),
]
