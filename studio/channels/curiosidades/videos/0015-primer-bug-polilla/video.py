"""CURIOSIDAD #15 — El primer 'bug' informático documentado fue una polilla de verdad (Harvard Mark II, 1947)."""
import math, random
from art import person
from core import ease, wt, confetti_fall

TAG = "CURIOSIDAD #15"

LINES = [
    "¡El primer «bag» informático de la historia fue un bicho de verdad!",
    "En mil novecientos cuarenta y siete, un ordenador gigante de la universidad de Járvard empezó a fallar.",
    "Los ingenieros lo abrieron y encontraron una polilla atrapada entre sus piezas.",
    "La pegaron en el cuaderno con una nota: primer caso real de «bag» encontrado. «Bag», en inglés, significa bicho.",
    "Y ese cuaderno, con la polilla todavía pegada, se guarda hoy en un museo de Uóshinton.",
    "¿A que no lo sabías? ¡Sígueme para una curiosidad cada día!",
]

FONT = 'font-family="DejaVu Sans" font-weight="bold"'


# ---------------------------------------------------------------- fondos propios
def bg_lab(c1, c2, seed=1, grid=True):
    random.seed(seed)
    o = [f'<defs><linearGradient id="g{seed}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c1}"/>'
         f'<stop offset="1" stop-color="{c2}"/></linearGradient></defs><rect width="1080" height="1920" fill="url(#g{seed})"/>']
    if grid:
        for x in range(0, 1081, 90):
            o.append(f'<line x1="{x}" y1="0" x2="{x}" y2="1920" stroke="#fff" stroke-width="2" opacity=".06"/>')
        for y in range(0, 1921, 90):
            o.append(f'<line x1="0" y1="{y}" x2="1080" y2="{y}" stroke="#fff" stroke-width="2" opacity=".06"/>')
    for _ in range(14):  # chispitas / bits
        x, y = random.randint(30, 1050), random.randint(300, 1850)
        o.append(f'<text x="{x}" y="{y}" {FONT} font-size="{random.randint(30, 60)}" fill="#fff" opacity=".10">{random.choice("01")}</text>')
    o.append('<rect y="1800" width="1080" height="120" fill="#3d405b"/>')
    return "".join(o)


# ---------------------------------------------------------------- dibujos propios
def moth(x, y, k=1.0, flap=0.0, face="smile", col="#c9a27e"):
    """Polilla de dibujos. flap 0..1 = apertura de alas."""
    w = 0.55 + 0.45 * flap
    o = [f'<g transform="translate({x:.0f},{y:.0f}) scale({k:.2f})" stroke="#111" stroke-width="7" stroke-linejoin="round">']
    for s in (-1, 1):
        o.append(f'<g transform="scale({s * w:.2f},1)"><path d="M10 -20 Q150 -170 230 -60 Q240 10 120 20 Z" fill="{col}"/>'
                 f'<path d="M10 10 Q140 30 170 120 Q110 170 20 60 Z" fill="#a47148"/>'
                 f'<circle cx="150" cy="-60" r="26" fill="#6f4518" stroke-width="5"/></g>')
    o.append('<ellipse cx="0" cy="20" rx="32" ry="95" fill="#7f5539"/>')
    for i in range(3):
        o.append(f'<path d="M-28 {30 + i * 25} Q0 {40 + i * 25} 28 {30 + i * 25}" fill="none" stroke-width="4" opacity=".6"/>')
    o.append('<circle cx="0" cy="-85" r="48" fill="#b08968"/>')
    o.append('<path d="M-15 -125 Q-50 -200 -90 -195 M15 -125 Q50 -200 90 -195" fill="none" stroke-width="6"/>')
    if face == "dizzy":
        o.append('<path d="M-32 -100 l20 20 m0 -20 l-20 20 M12 -100 l20 20 m0 -20 l-20 20" stroke-width="6"/>')
        o.append('<path d="M-15 -55 Q0 -68 15 -55" fill="none" stroke-width="5"/>')
    else:
        o.append('<circle cx="-18" cy="-92" r="13" fill="#fff" stroke-width="4"/><circle cx="18" cy="-92" r="13" fill="#fff" stroke-width="4"/>'
                 '<circle cx="-15" cy="-90" r="6" fill="#111"/><circle cx="21" cy="-90" r="6" fill="#111"/>'
                 '<path d="M-15 -62 Q0 -48 15 -62" fill="none" stroke-width="5"/>')
    return "".join(o) + '</g>'


def mainframe(x, y, k=1.0, t=0.0, broken=False, open_=0.0):
    """Armario de ordenador antiguo con lucecitas y relés. open_ 0..1 abre la puerta."""
    o = [f'<g transform="translate({x:.0f},{y:.0f}) scale({k:.2f})" stroke="#111" stroke-width="7" stroke-linejoin="round">',
         '<rect x="-260" y="-420" width="520" height="840" rx="20" fill="#adb5bd"/>',
         '<rect x="-220" y="-380" width="440" height="200" rx="12" fill="#343a40"/>']
    for r in range(3):
        for c in range(6):
            on = (math.sin(t * 6 + r * 2 + c * 1.3) > 0) and not (broken and (r + c) % 2)
            col = ("#e63946" if broken else "#06d6a0") if on else "#495057"
            o.append(f'<circle cx="{-170 + c * 68}" cy="{-335 + r * 60}" r="18" fill="{col}" stroke-width="4"/>')
    # relés (filas de cajitas)
    for r in range(4):
        for c in range(4):
            o.append(f'<rect x="{-200 + c * 105}" y="{-130 + r * 120}" width="80" height="90" rx="8" fill="#ced4da" stroke-width="5"/>'
                     f'<line x1="{-180 + c * 105}" y1="{-85 + r * 120}" x2="{-140 + c * 105}" y2="{-85 + r * 120}" stroke-width="5"/>')
    if open_ > 0:  # puerta abriéndose
        w = 520 * (1 - open_)
        o.append(f'<rect x="-260" y="-420" width="{max(w, 18):.0f}" height="840" rx="20" fill="#6c757d"/>')
    if broken:
        o.append(f'<path d="M190 -430 Q210 -480 180 -520 Q230 -500 220 -560" fill="none" stroke="#adb5bd" stroke-width="16" stroke-linecap="round" opacity=".8"/>')
    return "".join(o) + '</g>'


def notebook(x, y, k, t, show_moth=True, note=0.0):
    o = [f'<g transform="translate({x:.0f},{y:.0f}) scale({k:.2f})" stroke="#111" stroke-width="7">',
         '<rect x="-330" y="-380" width="660" height="760" rx="18" fill="#fefae0"/>']
    for i in range(12):
        o.append(f'<line x1="-290" y1="{-300 + i * 58}" x2="290" y2="{-300 + i * 58}" stroke="#90e0ef" stroke-width="3"/>')
    o.append('<line x1="-230" y1="-380" x2="-230" y2="380" stroke="#ef476f" stroke-width="4"/>')
    o.append(f'<text x="-200" y="-260" font-family="DejaVu Sans" font-size="40" fill="#1d3557" stroke="none">9 / 9 / 1947</text>')
    if show_moth:
        o.append(moth(40, -60, 0.6, flap=1.0, face="dizzy"))
        o.append('<rect x="-90" y="-140" width="260" height="36" fill="#fff" opacity=".6" stroke="none" transform="rotate(-12 40 -120)"/>')
    if note > 0:
        txt = "First actual case of bug being found"
        n = int(len(txt) * min(1, note))
        o.append(f'<text x="0" y="230" font-family="DejaVu Sans" font-style="italic" font-size="34" text-anchor="middle" fill="#1d3557" stroke="none">{txt[:n]}</text>')
    return "".join(o) + '</g>'


def museum(x, y, k):
    o = [f'<g transform="translate({x:.0f},{y:.0f}) scale({k:.2f})" stroke="#111" stroke-width="7" stroke-linejoin="round">',
         '<path d="M-420 -180 L0 -380 L420 -180 Z" fill="#f8f9fa"/>',
         '<rect x="-400" y="-180" width="800" height="50" fill="#e9ecef"/>']
    for i in range(6):
        o.append(f'<rect x="{-360 + i * 136}" y="-130" width="60" height="420" fill="#f8f9fa"/>')
    o.append('<rect x="-440" y="290" width="880" height="60" fill="#dee2e6"/>')
    o.append(f'<text y="-220" {FONT} font-size="54" text-anchor="middle" fill="#111" stroke="none">MUSEO</text>')
    return "".join(o) + '</g>'


def card(x, y, k, txt, fill="#fff", col="#111", fs=60, w=300):
    return (f'<g transform="translate({x},{y}) scale({k:.2f})"><rect x="{-w / 2}" y="-60" width="{w}" height="110" rx="26" fill="{fill}" stroke="#111" stroke-width="6"/>'
            f'<text y="18" {FONT} font-size="{fs}" text-anchor="middle" fill="{col}">{txt}</text></g>')


# ---------------------------------------------------------------- escenas
def s0(t, a, W, D):  # polilla saliendo del ordenador + cartel BUG = BICHO
    tv = wt(W, "verdad", D * 0.75)
    out = mainframe(540, 1250, 0.95, t, broken=True)
    out += moth(540 + 160 * math.sin(t * 1.5), 700 + 30 * math.sin(t * 3), 0.8, flap=abs(math.sin(t * 8)))
    if t >= tv:
        out += card(540, 1660, ease((t - tv) / 0.3), "BUG = BICHO", "#ffd60a", "#111", 70, 520)
    return out


def s1(t, a, W, D):  # ordenador gigante + persona pequeña + falla
    tf = wt(W, "fallar", D * 0.8)
    out = mainframe(430, 1250, 1.0, t, broken=t >= tf)
    out += person(880, 1700, 0.55, skin="light", hair="short", haircol="#3d2b1f", shirt="#f8f9fa", pants="#22223b",
                  face="smile", mouth=a if a > 0.05 else None)
    out += card(430, 1740, ease(t / 0.4), "HARVARD MARK II", "#fff", "#023047", 50, 520)
    if t >= tf:
        out += card(430, 950, ease((t - tf) / 0.3), "¡ERROR!", "#e63946", "#fff", 62, 320)
    return out


def s2(t, a, W, D):  # abren el ordenador y aparece la polilla
    to, tp = wt(W, "abrieron", D * 0.3), wt(W, "polilla", D * 0.6)
    op = ease((t - to) / 0.8) if t >= to else 0.0
    out = mainframe(540, 1150, 1.0, t, broken=True, open_=op)
    if t >= tp:
        k = ease((t - tp) / 0.4)
        out += moth(540, 1090, 0.25 + 0.35 * k, flap=0.3, face="dizzy")
        out += card(540, 1690, k, "¡una polilla!", "#ffd60a", "#111", 60, 460)
    out += person(170, 1720, 0.45, skin="tan", hair="short", haircol="#111", shirt="#f8f9fa", pants="#22223b",
                  face="shock" if t >= tp else "smile", mouth=a if a > 0.05 else None,
                  hands=((-120, -160), (120, -160)))
    return out


def s3(t, a, W, D):  # cuaderno con la nota
    tn, ti = wt(W, "nota", D * 0.25), wt(W, "inglés", D * 0.7)
    out = notebook(540, 1150, 0.95 + 0.02 * math.sin(t * 2), t, note=(t - tn) / 2.2 if t >= tn else 0.0)
    if t >= ti:
        out += card(540, 1680, ease((t - ti) / 0.3), "bug = bicho", "#fff", "#023047", 60, 440)
    return out


def s4(t, a, W, D):  # museo
    tm = wt(W, "museo", D * 0.7)
    out = museum(540, 1180, 1.0)
    out += notebook(540, 1250, 0.38 + 0.02 * math.sin(t * 2), t, note=1.0)
    if t >= tm:
        out += card(540, 1690, ease((t - tm) / 0.3), "Smithsonian (EE. UU.)", "#ffd60a", "#111", 50, 620)
    return out


def s5(t, a, W, D):  # CTA
    out = confetti_fall(t, 45, 70)
    out += moth(330, 1150 - abs(math.sin(t * 3)) * 50, 0.9, flap=abs(math.sin(t * 8)))
    out += person(760, 1560 - abs(math.sin(t * 4)) * 60, 0.8, skin="tan", hair="short", haircol="#3d2b1f",
                  shirt="#00b4d8", pants="#22223b", face="joy", mouth=a if a > 0.05 else None,
                  hands=((-160, -200), (160, -200)))
    return out


SCENES = [
    dict(bg=bg_lab("#4361ee", "#3a0ca3", 1), fn=s0, h="El primer «bug»", sub="fue un bicho de verdad"),
    dict(bg=bg_lab("#6c757d", "#212529", 2), fn=s1, big="1947", h="Un ordenador gigante", sub="empezó a fallar"),
    dict(bg=bg_lab("#495057", "#1b263b", 3), fn=s2, h="Lo abrieron y...", sub="¡había una polilla dentro!"),
    dict(bg=bg_lab("#ffb703", "#fb8500", 4, grid=False), fn=s3, h="A la libreta", sub="«primer caso real de bug»"),
    dict(bg=bg_lab("#90e0ef", "#0077b6", 5, grid=False), fn=s4, h="Hoy está en un museo", sub="con la polilla pegada"),
    dict(bg=bg_lab("#7209b7", "#f72585", 6), fn=s5, h="¿A que no lo sabías?", sub="Sígueme: una curiosidad cada día"),
]

META = dict(
    title="El primer BUG informático fue un BICHO de verdad",
    thumb="¡UN BICHO DE VERDAD!",
    description="El 9 de septiembre de 1947 el ordenador Harvard Mark II empezó a fallar. Al revisarlo, encontraron "
                "una polilla atrapada en uno de sus relés. La pegaron en el cuaderno de registro con la nota "
                "\"First actual case of bug being found\" (primer caso real de bug encontrado). Ese cuaderno, con la "
                "polilla, se conserva en el Museo Nacional de Historia Estadounidense del Smithsonian, en Washington. "
                "¿A que no lo sabías? "
                "#shorts #curiosidades #informatica #historia #tecnologia #sabiasque #datoscuriosos",
    tags=["curiosidades", "bug", "primer bug", "polilla", "Harvard Mark II", "informática", "historia de la tecnología",
          "Grace Hopper", "datos curiosos", "sabías que", "shorts"],
    made_for_kids=False,
)

facts = [
    ("El 9/9/1947 el equipo del ordenador Harvard Mark II encontró una polilla atrapada en un relé (relé n.º 70, panel F) que causaba el fallo",
     "Smithsonian NMAH ('Log Book With Computer Bug', si.edu/object/nmah_334663); Computer History Museum ('This Day in History: September 9') — consultadas el 17/12/2026",
     "verificado"),
    ("La polilla se pegó con cinta en el cuaderno de registro con la nota 'First actual case of bug being found'",
     "Smithsonian NMAH; National Geographic Education ('Sep 9, 1947 CE: World's First Computer Bug') — 17/12/2026",
     "verificado"),
    ("El cuaderno, con la polilla, está en la colección del National Museum of American History (Smithsonian, Washington D. C.)",
     "Smithsonian NMAH; Computer History Museum — 17/12/2026",
     "verificado"),
    ("Matiz: la palabra 'bug' para un fallo ya se usaba antes (Edison, s. XIX); la nota es 'el primer caso REAL de bug'. No se sabe con certeza quién la pegó (suele atribuirse a Grace Hopper, que estaba en el equipo)",
     "JSTOR Daily ('The Bug in the Computer Bug Story'); Smithsonian NMAH — 17/12/2026",
     "matiz: el guion dice 'primer bug... bicho de verdad', no que inventara la palabra"),
]
