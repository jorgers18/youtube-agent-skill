"""DATO LOCO #35 — El Peñón de Vélez de la Gomera (plaza de soberanía española frente a la costa de Marruecos) era una
isla hasta 1930, cuando la arena lo unió al continente africano. Desde entonces tiene una frontera terrestre con
Marruecos de unos 85 metros, considerada la más corta del mundo.

Ganchos candidatos (CRECIMIENTO.md §11-13: geografía visual + España + cifra absurda):
  1. "Esta frontera española mide solo 85 metros."      (cifra absurda + España, mapa)   <- ELEGIDO
  2. "La frontera más corta del mundo es española."    (superlativo, sin cifra en grande)
  3. "España tiene frontera con Marruecos… de 85 metros." (largo)
Bucle: la última frase acaba en "porque" -> "Esta frontera española...". La escena final vuelve a la imagen del gancho y la
barra del museo desaparece en los últimos 0,35 s.
Duración objetivo: 18-24 s, 5 frases. Título 42 caracteres. Mapa grande desde el fotograma 0.
"""
import math
from core import ease, wt, confetti_fall

SUBS, GOAL = 48, 50  # suscriptores del canal (28/12/2026) / meta de la 1.ª sala

TAG = "DATO LOCO #35"

LINES = [
    "Esta frontera española mide solo ochenta y cinco metros.",
    "Es el Peñón de Vélez de la Gomera, un trocito de España pegado a Marruecos.",
    "Hasta mil novecientos treinta era una isla, pero la arena lo unió a África.",
    "Y esa lengua de arena es hoy la frontera terrestre más corta del mundo.",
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
def mapa(x, y, k, t=0.0, isla=False, metros=True, pulse=True):
    """Mapa: mar arriba, costa de Marruecos abajo; el peñón (bandera española) unido por una lengua de arena con la
    frontera roja de 85 m. Con isla=True la arena no está (antes de 1930)."""
    o = [f'<g transform="translate({x:.0f},{y:.0f}) scale({k:.2f})" stroke="#111" stroke-linejoin="round">',
         '<rect x="-440" y="-420" width="880" height="840" rx="30" fill="#4895ef" stroke-width="10"/>',
         f'<text x="0" y="-340" {FONT} font-size="54" fill="#fff" stroke="none">MAR MEDITERRÁNEO</text>']
    for i in range(5):  # olas
        wx, wy = -330 + i * 160, -250 + (i % 2) * 60
        o.append(f'<path d="M{wx} {wy} q20 -18 40 0 t40 0" fill="none" stroke="#fff" stroke-width="6" opacity=".7"/>')
    # costa africana
    o.append('<path d="M-440 170 Q-320 120 -200 160 Q-90 190 -40 150 L40 150 Q100 190 210 150 Q330 115 440 160 '
             'L440 390 Q440 420 410 420 L-410 420 Q-440 420 -440 390 Z" fill="#e9c46a" stroke-width="10"/>')
    o.append(f'<text x="0" y="330" {FONT} font-size="66" fill="#1b4332" stroke="none">MARRUECOS</text>')
    # lengua de arena (istmo)
    if not isla:
        o.append('<path d="M-40 150 L-34 40 L34 40 L40 150 Z" fill="#f4e1a6" stroke-width="8"/>')
    # peñón
    o.append('<path d="M-150 40 Q-170 -60 -90 -120 Q0 -170 90 -120 Q170 -60 150 40 Z" fill="#8d6e63" stroke-width="10"/>')
    s = 1 + (0.06 * math.sin(t * 6) if pulse else 0)
    o.append(f'<g transform="translate(0,-60) scale({s:.2f})">'
             '<rect x="-60" y="-40" width="120" height="30" fill="#c1121f" stroke="none"/>'
             '<rect x="-60" y="-10" width="120" height="30" fill="#ffd60a" stroke="none"/>'
             '<rect x="-60" y="20" width="120" height="30" fill="#c1121f" stroke="none"/>'
             '<rect x="-60" y="-40" width="120" height="90" fill="none" stroke="#111" stroke-width="6"/></g>')
    o.append(f'<text x="0" y="-180" {FONT} font-size="48" fill="#fff" stroke="#111" stroke-width="6" '
             'paint-order="stroke">ESPAÑA</text>')
    if not isla:
        o.append('<path d="M-48 105 L48 105" stroke="#e63946" stroke-width="12" stroke-dasharray="16 10"/>')
        if metros:
            sm = 1 + (0.08 * math.sin(t * 7) if pulse else 0)
            o.append(f'<g transform="translate(260,90) scale({sm:.2f})"><rect x="-120" y="-58" width="240" height="100" '
                     f'rx="22" fill="#e63946" stroke-width="7"/><text y="20" {FONT} font-size="64" fill="#fff" '
                     'stroke="none">85 m</text></g>'
                     '<path d="M140 95 L60 105" stroke="#e63946" stroke-width="8"/>')
    o.append('</g>')
    return "".join(o)


def mini_espana(x, y, k):
    """Situación: silueta muy simple de la Península y la costa de África con un punto rojo en el peñón."""
    return (f'<g transform="translate({x:.0f},{y:.0f}) scale({k:.2f})" stroke="#111" stroke-linejoin="round">'
            '<rect x="-230" y="-200" width="460" height="400" rx="24" fill="#4895ef" stroke-width="8"/>'
            '<path d="M-180 -150 L120 -160 Q190 -120 170 -40 L110 40 Q40 70 -40 60 L-160 50 Q-200 -40 -180 -150 Z" '
            'fill="#ffd60a" stroke-width="7"/>'
            f'<text x="-10" y="-40" {FONT} font-size="40" fill="#c1121f" stroke="none">ESPAÑA</text>'
            '<path d="M-230 130 Q-100 100 0 120 Q120 140 230 110 L230 200 L-230 200 Z" fill="#e9c46a" stroke-width="7"/>'
            '<circle cx="-30" cy="112" r="16" fill="#e63946" stroke-width="5"/></g>')


def hook_image(t):
    return mapa(540, 1405, 0.88, t) + card(540, 1852, 1, "¡LA MÁS CORTA DEL MUNDO!", "#ffd60a", "#111", 50, 900)


# ---------------------------------------------------------------- escenas
def s0(t, a, W, D):  # gancho: "85 METROS" (fondo) + mapa grande desde el fotograma 0
    return hook_image(t)


def s1(t, a, W, D):  # dónde está: Peñón de Vélez de la Gomera
    out = mapa(540, 1330, 0.95, t, metros=False)
    tm = wa(W, ["Marruecos"], D * 0.7)
    if t >= tm:
        out += mini_espana(830, 900, 0.55 * ease((t - tm) / 0.3))
    out += card(540, 1840, ease(min(1, t / 0.3)), "VÉLEZ DE LA GOMERA", "#fff", "#111", 54, 720)
    return out


def s2(t, a, W, D):  # era una isla; la arena lo une
    ta = wa(W, ["arena"], D * 0.6)
    out = mapa(540, 1330, 0.95, t, isla=t < ta, metros=False)
    lab = "ANTES: ISLA" if t < ta else "1930: ¡UNIDO A ÁFRICA!"
    out += card(540, 1840, 1, lab, "#fff" if t < ta else "#e63946", "#111" if t < ta else "#fff", 54, 760)
    return out


def s3(t, a, W, D):  # la frontera más corta del mundo
    out = mapa(540, 1330, 0.95, t)
    tf = wa(W, ["frontera"], D * 0.4)
    if t >= tf:
        out += card(540, 1840, ease((t - tf) / 0.3), "FRONTERA: 85 METROS", "#e63946", "#fff", 56, 760)
    return out


def s4(t, a, W, D):  # CTA + barra del museo; bucle: termina en la imagen del gancho
    tc = wa(W, ["Faltan", "faltan"], 0.0)
    out = confetti_fall(t, 35, 30) + hook_image(t)
    if t < D - 0.35:
        out += museum_bar(t, tc, y=1180)
    return out


SCENES = [
    dict(bg=bg_soft("#c1121f", "#ffd60a", 1), fn=s0, big="85 METROS", h="Esta frontera española mide solo 85 metros"),
    dict(bg=bg_soft("#023e8a", "#90e0ef", 2), fn=s1, h="Peñón de Vélez de la Gomera", sub="España, pegada a Marruecos"),
    dict(bg=bg_soft("#6f4518", "#ddb892", 3), fn=s2, h="Era una isla", sub="hasta 1930"),
    dict(bg=bg_soft("#9d0208", "#f48c06", 4), fn=s3, h="La más corta", sub="del mundo"),
    dict(bg=bg_soft("#c1121f", "#ffd60a", 5), fn=s4, big="85 METROS", h="Esta frontera española mide solo 85 metros"),
]

META = dict(
    title="Esta frontera española mide solo 85 metros",
    thumb="85 METROS DE FRONTERA",
    description="El Peñón de Vélez de la Gomera es un trocito de España frente a la costa de Marruecos. Era una isla "
                "hasta 1930, cuando la arena lo unió al continente africano. Desde entonces tiene una frontera "
                "terrestre de unos 85 metros con Marruecos: la más corta del mundo.\n\n"
                "Comenta un dato y sales en EL MUSEO DEL DATO LOCO con tu @. ¡Faltan 2 para abrir la primera sala!\n"
                "#shorts #españa #marruecos #frontera #curiosidades #datoscuriosos #geografia",
    tags=["Peñón de Vélez de la Gomera", "frontera más corta del mundo", "España Marruecos", "plazas de soberanía",
          "geografía", "mapas", "dato loco", "datos curiosos", "sabías que", "shorts"],
    made_for_kids=False,
    pinned="¿Lo sabías? 🇪🇸 Esta noche, Dato loco #36. Faltan 2 para abrir la primera sala: comenta un dato",
    related="Dato loco #33: Este pueblo español está dentro de Francia (0033-pueblo-espanol-dentro-francia)",
)

facts = [
    ("El Peñón de Vélez de la Gomera es territorio español (plaza de soberanía) en la costa de Marruecos y su frontera "
     "terrestre con Marruecos mide unos 85 m (Wikipedia en inglés: 80 m); se cita como la frontera terrestre más corta "
     "del mundo",
     "Wikipedia 'Peñón de Vélez de la Gomera'; Vandal (El Español) 'España tiene la frontera terrestre más corta del "
     "mundo... 85 metros'; elDiario.es 'La frontera más pequeña del mundo es de España y no llega a 90 metros' — "
     "consultadas el 28/12/2026",
     "verificado (longitud 80-85 m según fuente)"),
    ("Era una isla hasta 1930, cuando quedó unido al continente por un istmo de arena (causa: gran temporal según "
     "Wikipedia; terremoto según fuentes españolas)",
     "Wikipedia 'Peñón de Vélez de la Gomera'; El Faro de Melilla; Billiken — 28/12/2026",
     "verificado el año; la causa varía (el guion no la menciona)"),
]
