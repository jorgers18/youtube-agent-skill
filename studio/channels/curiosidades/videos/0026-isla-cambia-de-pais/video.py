"""DATO LOCO #26 — La isla de los Faisanes (río Bidasoa) es española seis meses y francesa otros seis.

Ganchos candidatos (CRECIMIENTO.md §11-12: tema de España, imposible en 6 palabras):
  1. "Esta isla cambia de país cada seis meses."             (situación imposible)  <- ELEGIDO
  2. "Hay un trozo de España que medio año es Francia."      (contradicción)
  3. "¿De quién es esta isla? Depende del mes."              (pregunta directa)
Bucle: la última frase acaba en "porque es verdad:" y enlaza con la primera.
Duración objetivo: 20-24 s, 5 frases. Gancho de actualidad: el 23/12 es francesa.
"""
import math
from core import ease, wt, confetti_fall

TAG = "DATO LOCO #26"

LINES = [
    "Esta isla cambia de país cada seis meses.",
    "Es la isla de los Faisanes, en el río Bidasoa, entre Irún y Hendaya.",
    "De febrero a julio es española, y de agosto a enero, francesa.",
    "Allí se firmó la paz de los Pirineos en mil seiscientos cincuenta y nueve.",
    "Ahora mismo es francesa. ¿Lo sabías? Comenta y sígueme, porque es verdad:",
]

FONT = 'font-family="DejaVu Sans" font-weight="bold"'


# ---------------------------------------------------------------- fondos
def bg_river(c1, c2, seed=1, water="#48cae4"):
    o = [f'<defs><linearGradient id="g{seed}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c1}"/>'
         f'<stop offset="1" stop-color="{c2}"/></linearGradient></defs><rect width="1080" height="1920" fill="url(#g{seed})"/>',
         f'<rect x="0" y="1150" width="1080" height="770" fill="{water}"/>']
    for i in range(12):
        x, y = (i * 317) % 1000, 1200 + (i * 173) % 680
        o.append(f'<path d="M{x} {y} q30 -14 60 0 t60 0" stroke="#fff" stroke-width="6" fill="none" opacity=".5"/>')
    return "".join(o)


# ---------------------------------------------------------------- dibujos propios
def card(x, y, k, txt, fill="#fff", col="#111", fs=60, w=300):
    return (f'<g transform="translate({x},{y}) scale({k:.2f})"><rect x="{-w / 2}" y="-60" width="{w}" height="110" rx="26" fill="{fill}" stroke="#111" stroke-width="6"/>'
            f'<text y="18" {FONT} font-size="{fs}" text-anchor="middle" fill="{col}">{txt}</text></g>')


def flag(x, y, k, kind, t=0.0):
    """Bandera ondeando en mástil (x,y = pie del mástil). kind: 'es' o 'fr'."""
    w = 8 * math.sin(t * 5)
    if kind == "es":
        body = (f'<path d="M0 -400 Q60 {-420 + w:.0f} 120 -400 T240 -400 L240 -350 Q180 {-370 + w:.0f} 120 -350 T0 -350 Z" fill="#c60b1e"/>'
                f'<path d="M0 -350 Q60 {-370 + w:.0f} 120 -350 T240 -350 L240 -250 Q180 {-270 + w:.0f} 120 -250 T0 -250 Z" fill="#ffc400"/>'
                f'<path d="M0 -250 Q60 {-270 + w:.0f} 120 -250 T240 -250 L240 -200 Q180 {-220 + w:.0f} 120 -200 T0 -200 Z" fill="#c60b1e"/>')
    else:
        body = (f'<path d="M0 -400 L80 {-400 + w:.0f} L80 {-200 + w:.0f} L0 -200 Z" fill="#0055a4"/>'
                f'<path d="M80 {-400 + w:.0f} L160 -400 L160 -200 L80 {-200 + w:.0f} Z" fill="#fff"/>'
                f'<path d="M160 -400 L240 {-400 - w:.0f} L240 {-200 - w:.0f} L160 -200 Z" fill="#ef4135"/>')
    return (f'<g transform="translate({x:.0f},{y:.0f}) scale({k:.2f})" stroke="#111" stroke-width="6" stroke-linejoin="round">'
            f'<rect x="-14" y="-420" width="18" height="420" fill="#6c584c"/>{body}</g>')


def island(x, y, k, t=0.0):
    """Islote alargado con árboles y el monolito conmemorativo."""
    o = [f'<g transform="translate({x:.0f},{y:.0f}) scale({k:.2f})" stroke="#111" stroke-width="8">',
         '<ellipse cx="0" cy="30" rx="440" ry="70" fill="#ddb892"/><ellipse cx="0" cy="0" rx="420" ry="70" fill="#70e000"/>']
    for i, tx in enumerate((-300, -170, 190, 320)):
        sw = 6 * math.sin(t * 2 + i)
        o.append(f'<rect x="{tx - 12}" y="-120" width="24" height="120" fill="#7f5539"/>'
                 f'<circle cx="{tx + sw:.0f}" cy="-170" r="80" fill="#38b000"/><circle cx="{tx + 40 + sw:.0f}" cy="-130" r="55" fill="#008000"/>')
    o.append('<rect x="-40" y="-170" width="80" height="170" fill="#e9ecef"/><path d="M-55 -170 L0 -230 L55 -170 Z" fill="#ced4da"/>')
    o.append('</g>')
    return "".join(o)


def calendar_strip(x, y, k, hi):
    """12 meses: FEB-JUL rojo/amarillo (España), AGO-ENE azul (Francia). hi = índice del mes resaltado."""
    ms = ["ENE", "FEB", "MAR", "ABR", "MAY", "JUN", "JUL", "AGO", "SEP", "OCT", "NOV", "DIC"]
    o = [f'<g transform="translate({x:.0f},{y:.0f}) scale({k:.2f})" stroke="#111" stroke-width="5">']
    for i, m in enumerate(ms):
        cx, cy = -375 + (i % 6) * 150, (i // 6) * 170
        es = 1 <= i <= 6
        fill, col = ("#ffc400", "#c60b1e") if es else ("#0055a4", "#fff")
        r = 1.15 if i == hi else 1.0
        o.append(f'<g transform="translate({cx},{cy}) scale({r})"><rect x="-66" y="-70" width="132" height="140" rx="18" fill="{fill}"/>'
                 f'<text y="18" {FONT} font-size="44" text-anchor="middle" fill="{col}" stroke="none">{m}</text></g>')
    o.append('</g>')
    return "".join(o)


def scroll(x, y, k, t):
    return (f'<g transform="translate({x:.0f},{y:.0f}) scale({k:.2f}) rotate({3 * math.sin(t * 2):.1f})" stroke="#111" stroke-width="8">'
            '<rect x="-260" y="-300" width="520" height="600" fill="#fefae0"/>'
            '<rect x="-300" y="-340" width="600" height="60" rx="30" fill="#dda15e"/><rect x="-300" y="280" width="600" height="60" rx="30" fill="#dda15e"/>'
            f'<text y="-170" {FONT} font-size="54" text-anchor="middle" fill="#111" stroke="none">TRATADO DE</text>'
            f'<text y="-100" {FONT} font-size="54" text-anchor="middle" fill="#111" stroke="none">LOS PIRINEOS</text>'
            '<path d="M-180 -20 h360 M-180 40 h300 M-180 100 h340" stroke-width="6"/>'
            f'<text y="230" {FONT} font-size="90" text-anchor="middle" fill="#c60b1e" stroke="none">1659</text></g>')


# ---------------------------------------------------------------- escenas
def s0(t, a, W, D):  # gancho: isla con banderas que se alternan (visible desde t=0)
    out = island(540, 1560, 1.15, t)
    sw = math.cos(t * 2.4)
    out += flag(560, 1450, 1.0, "es" if sw >= 0 else "fr", t)
    return out


def s1(t, a, W, D):  # dónde está: río Bidasoa entre Irún y Hendaya
    tb = wt(W, "Bidasoa", D * 0.5)
    out = (f'<path d="M0 1050 L380 1060 L360 1140 L0 1150 Z" fill="#ffc400" stroke="#111" stroke-width="6"/>'
           f'<path d="M1080 1050 L700 1060 L720 1140 L1080 1150 Z" fill="#0055a4" stroke="#111" stroke-width="6"/>')
    out += card(200, 980, 1, "IRÚN", "#c60b1e", "#fff", 56, 300) + card(880, 980, 1, "HENDAYA", "#0055a4", "#fff", 50, 340)
    out += island(540, 1480, 0.8, t)
    if t >= tb:
        out += card(540, 1800, ease((t - tb) / 0.3), "RÍO BIDASOA", "#48cae4", "#111", 60, 520)
    return out


def s2(t, a, W, D):  # calendario: febrero-julio España, agosto-enero Francia
    tf = wt(W, "francesa", D * 0.85)
    hi = int(t * 4) % 12
    out = calendar_strip(540, 1050, 1.0, hi)
    out += flag(260, 1760, 0.7, "es", t)
    if t >= tf:
        out += flag(640, 1760, ease((t - tf) / 0.3) * 0.7, "fr", t)
    return out


def s3(t, a, W, D):  # paz de los Pirineos, 1659
    out = scroll(540, 1300, ease(t / 0.4), t)
    return out


def s4(t, a, W, D):  # CTA + bucle: hoy (23/12) ondea la francesa
    out = confetti_fall(t, 26, 40) + island(540, 1380, 1.1, t) + flag(560, 1270, 1.0, "fr", t)
    out += card(540, 1800, ease(t / 0.4), "¿LO SABÍAS?", "#fff", "#111", 64, 520)
    return out


SCENES = [
    dict(bg=bg_river("#a2d2ff", "#cdeafe", 1), fn=s0, big="6 MESES", h="España ⇄ Francia"),
    dict(bg=bg_river("#ffe5ec", "#fff1e6", 2, water="#90e0ef"), fn=s1, h="Isla de los Faisanes", sub="Irún · Hendaya"),
    dict(bg=bg_river("#fefae0", "#faedcd", 3, water="#bde0fe"), fn=s2, h="Por turnos", sub="cada 1 de febrero y de agosto"),
    dict(bg=bg_river("#cdb4db", "#ffc8dd", 4, water="#a2d2ff"), fn=s3, h="Aquí se firmó", sub="la paz de 1659"),
    dict(bg=bg_river("#a2d2ff", "#cdeafe", 5), fn=s4, h="Hoy: Francia", sub="Comenta y sígueme"),
]

META = dict(
    title="Esta isla cambia de país cada 6 meses",
    thumb="ESPAÑA 6 MESES, FRANCIA 6",
    description="La isla de los Faisanes, en el río Bidasoa, entre Irún y Hendaya, es un condominio: del 1 de febrero "
                "al 31 de julio está bajo soberanía española y del 1 de agosto al 31 de enero, francesa. En ella se "
                "firmó la paz de los Pirineos en 1659. ¿Lo sabías? "
                "#shorts #españa #francia #curiosidades #datoscuriosos #irun",
    tags=["isla de los faisanes", "isla que cambia de país", "España", "Francia", "Irún", "Hendaya", "Bidasoa",
          "dato loco", "datos curiosos", "sabías que", "shorts"],
    made_for_kids=False,
    pinned="¿Conoces otro sitio de España igual de raro? Dímelo y puede salir en un Dato loco 🏝️ "
           "Mañana, Dato loco #27. ¡Sígueme para no perdértelo!",
    related="Dato loco #13: ¿Por qué el himno de España no tiene letra? (0013-himno-espana-sin-letra)",
)

facts = [
    ("La isla de los Faisanes (río Bidasoa, entre Irún y Hendaya) es un condominio hispano-francés que cambia de "
     "soberanía cada seis meses: España del 1 de febrero al 31 de julio, Francia del 1 de agosto al 31 de enero",
     "Idealista News ('La isla entre España y Francia que cambia de país cada seis meses'); Público "
     "('España traspasa a Francia la jurisdicción de la isla de los Faisanes cada seis meses'); Vozpópuli — "
     "consultadas el 23/12/2026",
     "verificado (Merca2 da 'febrero a agosto': redondeo; la mayoría dice 1/8 como cambio)"),
    ("En la isla se negoció y firmó el Tratado de los Pirineos (1659); el condominio lo formalizó el Tratado de "
     "Bayona (1856) y la alternancia semestral se aplica desde 1901",
     "Que.es (2026, 'isla faisanes condominio'); Vozpópuli; Idealista — 23/12/2026",
     "verificado (el vídeo solo afirma que allí se firmó la paz de 1659)"),
]
