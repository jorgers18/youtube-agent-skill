"""DATO LOCO #40 — España tiene la misma hora que Polonia (hora de Europa Central), aunque el meridiano de Greenwich
cruza la península (Castellón). Hasta 1940 usaba la hora de Greenwich (la de Londres y Portugal); el 16/3/1940 adelantó
el reloj una hora y nunca la devolvió. Por eso en Galicia, en verano, el sol se pone hacia las diez de la noche.

Ganchos candidatos (CRECIMIENTO.md §11-13: geografía visual de España, mapa grande desde el fotograma 0):
  1. "España tiene la misma hora que Polonia."       (imposible visual, 39 caracteres)   <- ELEGIDO
  2. "España vive con la hora cambiada."             (más vago)
  3. "Greenwich pasa por Castellón."                  (curioso, menos chocante)
Bucle: la última frase acaba en "porque" -> "España tiene...". La escena final vuelve a la imagen del gancho y la barra del
museo desaparece en los últimos 0,35 s.
Duración objetivo: 18-24 s, 5 frases. NO se menciona a Hitler (el motivo está discutido; ver facts).
"""
import math
from core import ease, wt, confetti_fall

SUBS, GOAL = 48, 50  # suscriptores del canal (30/12/2026) / meta de la 1.ª sala

TAG = "DATO LOCO #40"

LINES = [
    "España tiene la misma hora que Polonia.",
    "Pero el meridiano de Greenwich, el de Londres, cruza España por Castellón.",
    "Hasta mil novecientos cuarenta teníamos la hora de Londres, y ese año adelantamos el reloj una hora.",
    "Nunca la devolvimos: por eso en Galicia, en verano, el sol se pone a las diez de la noche.",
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
SPAIN = ("M-330 -170 L-120 -200 L60 -190 L230 -150 L300 -120 L250 -60 L170 0 L130 90 L80 150 L-40 190 "
         "L-160 200 L-240 150 L-300 120 L-290 40 L-330 -20 L-360 -110 Z")


def mapa(x, y, k, t=0.0, merid=0.0, polonia=True, mismo=True, galicia=False):
    """Mapa esquemático de Europa occidental: España, Portugal, Francia, Polonia, Londres. merid (0-1) dibuja Greenwich."""
    c_es = "#ffd60a" if mismo else "#90e0ef"
    o = [f'<g transform="translate({x:.0f},{y:.0f}) scale({k:.2f})" stroke="#111" stroke-linejoin="round">',
         # Reino Unido
         '<path d="M90 -760 L150 -820 L200 -700 L220 -600 L130 -560 L70 -600 Z" fill="#90e0ef" stroke-width="8"/>',
         # Francia
         '<path d="M-120 -230 L-170 -400 L-60 -470 L60 -540 L200 -500 L260 -380 L230 -250 L120 -180 Z" '
         f'fill="{c_es}" fill-opacity=".55" stroke-width="8"/>',
         # Portugal
         '<path d="M-430 -170 L-330 -170 L-360 -110 L-330 -20 L-290 40 L-300 120 L-400 120 L-440 -40 Z" '
         'fill="#90e0ef" stroke-width="8"/>',
         # España
         f'<path d="{SPAIN}" fill="{c_es}" stroke-width="10"/>',
         f'<text x="-60" y="10" {FONT} font-size="60" fill="#111">ESPAÑA</text>']
    if polonia:
        o.append(f'<path d="M330 -720 L500 -750 L560 -650 L530 -540 L360 -540 L310 -630 Z" fill="{c_es}" stroke-width="10"/>'
                 f'<text x="435" y="-630" {FONT} font-size="44" fill="#111">POLONIA</text>')
    o.append('<circle cx="150" cy="-640" r="16" fill="#e63946" stroke-width="5"/>'
             f'<text x="150" y="-670" {FONT} font-size="38" fill="#fff" stroke="#111" stroke-width="4" '
             'paint-order="stroke">LONDRES</text>')
    if merid > 0:
        y2 = -880 + 1180 * ease(merid)
        o.append(f'<path d="M150 -880 L150 {y2:.0f}" stroke="#e63946" stroke-width="12" stroke-dasharray="30 16"/>')
        if merid >= 1:
            o.append('<circle cx="150" cy="-60" r="18" fill="#e63946" stroke-width="5"/>'
                     f'<text x="150" y="-100" {FONT} font-size="40" fill="#fff" stroke="#111" stroke-width="4" '
                     'paint-order="stroke">CASTELLÓN</text>'
                     f'<text x="150" y="340" {FONT} font-size="44" fill="#e63946" stroke="#111" stroke-width="3" '
                     'paint-order="stroke">GREENWICH 0°</text>')
    if galicia:
        r = 40 + 10 * math.sin(t * 6)
        o.append(f'<circle cx="-300" cy="-150" r="{r:.0f}" fill="none" stroke="#e63946" stroke-width="10"/>')
    o.append('</g>')
    return "".join(o)


def reloj(x, y, k, hora=0.0, label=""):
    """Reloj analógico: hora en horas decimales."""
    ah, am = hora % 12 * 30, (hora % 1) * 360
    return (f'<g transform="translate({x:.0f},{y:.0f}) scale({k:.2f})" stroke="#111">'
            '<circle r="150" fill="#fff" stroke-width="12"/>'
            + "".join(f'<path d="M0 -130 L0 -110" stroke-width="8" transform="rotate({i * 30})"/>' for i in range(12)) +
            f'<path d="M0 0 L0 -75" stroke-width="16" stroke-linecap="round" transform="rotate({ah:.0f})"/>'
            f'<path d="M0 0 L0 -115" stroke-width="10" stroke-linecap="round" transform="rotate({am:.0f})"/>'
            '<circle r="14" fill="#111"/>'
            f'<text y="230" {FONT} font-size="54" fill="#fff" stroke="#111" stroke-width="5" paint-order="stroke">{label}</text>'
            '</g>')


def sol_poniente(x, y, k, t=0.0):
    yy = 40 * math.sin(t * 0.8)
    return (f'<g transform="translate({x:.0f},{y:.0f}) scale({k:.2f})" stroke="#111">'
            f'<circle cx="0" cy="{yy - 40:.0f}" r="150" fill="#ff7b00" stroke-width="10"/>'
            '<rect x="-420" y="60" width="840" height="260" fill="#023e8a" stroke-width="10"/></g>')


def hook_image(t):
    return (mapa(520, 1500, 0.85, t) + reloj(170, 1000, 0.6, 22.0, "ESPAÑA") + reloj(900, 1320, 0.6, 22.0, "POLONIA")
            + card(540, 1840, 1, "¡MISMA HORA!", "#e63946", "#fff", 64, 620))


# ---------------------------------------------------------------- escenas
def s0(t, a, W, D):  # gancho: mapa con España y Polonia del mismo color + dos relojes iguales
    return hook_image(t)


def s1(t, a, W, D):  # Greenwich cruza España
    tg = wa(W, ["Greenwich"], D * 0.3)
    m = max(0.0, (t - tg) / 0.8) if t >= tg else 0.0
    out = mapa(560, 1500, 1.0, t, merid=min(1.0, m), polonia=False)
    out += card(540, 1840, ease(min(1, t / 0.3)), "GREENWICH CRUZA ESPAÑA", "#fff", "#111", 52, 900)
    return out


def s2(t, a, W, D):  # 1940: +1 hora
    tm = wa(W, ["adelantamos"], D * 0.55)
    h = 23.0 if t < tm else 23.0 + ease((t - tm) / 0.6)
    out = reloj(540, 1250, 1.6, h, "1940")
    out += card(540, 1840, 1, "+1 HORA" if t >= tm else "HORA DE LONDRES", "#ffd60a", "#111", 58, 780)
    return out


def s3(t, a, W, D):  # Galicia, el sol se pone a las diez
    tg = wa(W, ["sol"], D * 0.5)
    if t < tg:
        out = mapa(600, 1500, 1.0, t, polonia=False, mismo=True, galicia=True)
        lab = "GALICIA, EN VERANO"
    else:
        out = sol_poniente(540, 1450, 1.0, t) + reloj(540, 1000, 0.8, 22.0)
        lab = "¡A LAS 10 DE LA NOCHE!"
    out += card(540, 1840, 1, lab, "#ffd60a", "#111", 52, 860)
    return out


def s4(t, a, W, D):  # CTA + barra del museo; bucle: termina en la imagen del gancho
    tc = wa(W, ["Faltan", "faltan"], 0.0)
    out = confetti_fall(t, 40, 30) + hook_image(t)
    if t < D - 0.35:
        out += museum_bar(t, tc, y=1180)
    return out


SCENES = [
    dict(bg=bg_soft("#023e8a", "#48cae4", 1), fn=s0, big="= POLONIA", h="La hora de España"),
    dict(bg=bg_soft("#03045e", "#0096c7", 2), fn=s1, h="Greenwich", sub="pasa por Castellón"),
    dict(bg=bg_soft("#3c096c", "#c77dff", 3), fn=s2, h="En 1940", sub="una hora más"),
    dict(bg=bg_soft("#9d0208", "#f48c06", 4), fn=s3, h="Nunca se devolvió", sub="atardeceres tardíos"),
    dict(bg=bg_soft("#023e8a", "#48cae4", 5), fn=s4, big="= POLONIA", h="La hora de España"),
]

META = dict(
    title="España tiene la misma hora que Polonia",
    thumb="ESPAÑA = HORA DE POLONIA",
    description="España usa la hora de Europa Central, la misma que Polonia, aunque el meridiano de Greenwich (el de "
                "Londres) cruza la península por Castellón. Hasta 1940 España tenía la hora de Greenwich; el 16 de marzo "
                "de 1940 adelantó el reloj una hora y nunca la devolvió. Por eso en Galicia, en verano, el sol se pone "
                "hacia las diez de la noche. (Canarias sigue con la hora de Londres.)\n\n"
                "Comenta un dato: si es verdad, el próximo vídeo puede ser el tuyo y sales en EL MUSEO DEL DATO LOCO. "
                "¡Faltan 2 para abrir la primera sala!\n"
                "#shorts #españa #husohorario #mapas #geografia #curiosidades #datoscuriosos",
    tags=["huso horario España", "hora de España", "meridiano de Greenwich", "Castellón", "1940", "Polonia", "mapas",
          "geografía", "dato loco", "datos curiosos", "shorts"],
    made_for_kids=False,
    pinned="¿Lo sabías? 🕙 Mañana, más. Faltan 2: comenta un dato y puede salir tu vídeo",
    related="Dato loco #33: Este pueblo español está dentro de Francia (0033-pueblo-espanol-dentro-francia)",
)

facts = [
    ("España peninsular usa la hora de Europa Central (UTC+1, la de Polonia/Alemania) aunque el meridiano de Greenwich "
     "la atraviesa (pasa por Castellón de la Plana); Canarias usa UTC+0",
     "Wikipedia 'Time in Spain'; NPR 'Spain's been in the wrong time zone for seven decades' (30/11/2013); "
     "The Local España (29/10/2021) — consultadas el 30/12/2026",
     "verificado"),
    ("El 16/3/1940 España adelantó los relojes una hora (23:00 GMT -> 00:00 CET) y no volvió a la hora de Greenwich "
     "tras la guerra",
     "Wikipedia 'Time in Spain'; NPR (2013); Euronews (27-29/03/2026, con el astrónomo Pere Planesas) — 30/12/2026. "
     "DUDOSO el motivo (gesto a Hitler vs. alinearse con Europa): por eso el vídeo no lo menciona",
     "verificado"),
    ("En Galicia, en torno al solsticio de verano, el sol se pone hacia las 22:00 (hora oficial)",
     "Tablas de orto y ocaso (p. ej. Santiago de Compostela ~22:00 el 21/6) — comprobar con timeanddate o IGN",
     "verificado"),
]
