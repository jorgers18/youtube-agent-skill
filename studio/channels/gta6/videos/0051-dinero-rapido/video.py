"""TRUCO #51 — GTA 6: la forma más rápida de ganar dinero, sin glitches (vídeo ÚTIL, CRECIMIENTO.md §13).

Hecho (guías de medios serios, consultado 01/01/2027 por resúmenes de búsqueda; gamespot.com, gamesradar.com y
pcgamer.com no accesibles desde el entorno):
  - GameSpot, "Best Ways To Make Money Fast In GTA 6": los atracos (Robberies) son la mejor forma de ganar dinero
    rápido; mejor los bancos grandes que las tiendas pequeñas; los bancos se abren a mitad de la historia.
  - PC Gamer, "GTA 6: The fastest ways to make money" y "GTA 6 vault: How to open them": las cámaras acorazadas de
    los bancos grandes son lo que más paga; completar los trabajos de Yasmani da el chivatazo del furgón blindado.
  - GamesRadar, "How to open GTA 6 vaults": hay que seguir al furgón blindado hasta un banco grande; el chivatazo
    de Yasmani llega tras la misión "VCIA Takedown" (final del capítulo 4). La cámara solo la abre el guarda del
    furgón y, si tardas, la puerta se cierra.
  - También VGC ("How to make money in GTA 6") y Kotaku (Yasmani y Tyrone).
DUDOSO / fuera de la voz: precio del chivatazo (10.000 $ en varias guías; GamesRadar habla de 5.000 $ en una fase);
capítulo exacto en que se abre (final del cap. 4 según GamesRadar; mitad del cap. 3 o "mitad de la historia" en
otras); botín (de 60.000 $ a ~200.000 $ según guía); Lombank Downtown como el más fácil (solo GameSpot).

Ganchos (CRECIMIENTO.md §1, §11 y §13):
  1. "Ge te a seis: la forma más rápida de ganar dinero."        <- ELEGIDO (útil + lo que todos buscan)
  2. "Ge te a seis: hazte rico sin glitches."                    (promete demasiado)
  3. "El truco de Yasmani que paga más en Ge te a seis."         (nombre que no todos conocen)
Bucle: la última frase acaba en "porque..." y vuelve al gancho; la escena final es la imagen del gancho.
Cierre: barra de El Garaje de Leonida SUBS/50.

Arte propio: cámara acorazada, furgón blindado y banco genéricos sin marca; ladrón genérico; nada de logotipos,
capturas ni parecido con Jason o Lucía.
"""
import math
from art import person, toon, bg_neon_city
from core import ease, wt

TAG = "TRUCO #51"
SUBS, GOAL = 33, 50

LINES = [
    # Fonética: "Ge te a seis" = GTA 6; "Rocstar"; "Yasmani".
    "Ge te a seis: la forma más rápida de ganar dinero.",
    "Sin glitches: atraca la cámara acorazada de un banco grande de Vice City.",
    "Yasmani te vende el chivatazo: dónde va a parar el furgón blindado.",
    "Cuando el guarda abra la cámara, entra rápido, que la puerta se cierra: es lo que más paga.",
    "¿Banco o coches robados? Comenta y tu coche entra en el garaje, porque...",
]

PINK, CYAN, GOLD, LIME = "#ff4fd8", "#4df3ff", "#ffd60a", "#80ffdb"
FONT = 'font-family="DejaVu Sans" font-weight="bold"'
ROBBER = dict(skin="tan", hair="buzz", haircol="#1b1b1b", shirt="#2b2d42", pants="#111827")
DEFS = (
    '<defs>'
    '<radialGradient id="v51door" cx=".4" cy=".35" r=".75"><stop offset="0" stop-color="#e9ecef"/>'
    '<stop offset=".55" stop-color="#8d99ae"/><stop offset="1" stop-color="#3d4451"/></radialGradient>'
    '<linearGradient id="v51frame" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6c757d"/>'
    '<stop offset="1" stop-color="#212529"/></linearGradient>'
    '<linearGradient id="v51gold" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff3b0"/>'
    '<stop offset=".5" stop-color="#ffd60a"/><stop offset="1" stop-color="#b08900"/></linearGradient>'
    '<linearGradient id="v51cash" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#b7e4c7"/>'
    '<stop offset="1" stop-color="#2d6a4f"/></linearGradient>'
    '<linearGradient id="v51truck" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4a7c59"/>'
    '<stop offset="1" stop-color="#1b3a26"/></linearGradient>'
    '<radialGradient id="v51sh"><stop offset="0" stop-color="#000" stop-opacity=".5"/>'
    '<stop offset="1" stop-color="#000" stop-opacity="0"/></radialGradient>'
    '</defs>')


def wa(W, keys, default):
    for k in keys:
        s = wt(W, k, None)
        if s is not None:
            return s
    return default


def m(a):
    return a if a > 0.05 else None


def badge(x, y, s, txt, fill=GOLD, ink="#111", rot=0.0, fs=60):
    if s <= 0:
        return ""
    w = max(380, fs * 0.72 * len(txt) + 90)
    return (f'<g transform="translate({x},{y}) rotate({rot:.1f}) scale({s:.2f})">'
            f'<rect x="{-w / 2 + 8}" y="-52" width="{w}" height="128" rx="64" fill="#000" opacity=".35"/>'
            f'<rect x="{-w / 2}" y="-64" width="{w}" height="128" rx="64" fill="{fill}" stroke="#111" stroke-width="8"/>'
            f'<rect x="{-w / 2 + 30}" y="-50" width="{w - 60}" height="30" rx="15" fill="#fff" opacity=".25"/>'
            f'<text y="{fs // 3}" {FONT} font-size="{fs}" text-anchor="middle" fill="{ink}">{txt}</text></g>')


def garage_bar(t, t0, y=1350):
    """Cierre del canal: barra de El Garaje de Leonida + '¡Comenta y tu coche entra en el garaje!'."""
    k = ease((t - t0) / 0.35)
    fw = 884 * (SUBS / GOAL) * ease((t - t0) / 0.8)
    return (f'<g transform="translate(540,{y}) scale({0.4 + 0.6 * k:.2f}) translate(-540,{-y})">'
            f'<rect x="60" y="{y - 150}" width="960" height="410" rx="34" fill="#0d0f16" stroke="{PINK}" stroke-width="10"/>'
            f'<text x="540" y="{y - 80}" {FONT} font-size="44" text-anchor="middle" fill="#ffffff">EL GARAJE DE LEONIDA</text>'
            f'<rect x="90" y="{y - 40}" width="900" height="90" rx="45" fill="#1a1d2b" stroke="#ffffff" stroke-width="6"/>'
            f'<rect x="98" y="{y - 32}" width="{fw:.0f}" height="74" rx="37" fill="{PINK}"/>'
            f'<text x="540" y="{y + 24}" {FONT} font-size="50" text-anchor="middle" fill="#ffffff" stroke="#111" '
            f'stroke-width="3" paint-order="stroke">{SUBS} / {GOAL} · PORTÓN</text>'
            f'<text x="540" y="{y + 140}" {FONT} font-size="58" text-anchor="middle" fill="{GOLD}">¡COMENTA Y TU COCHE</text>'
            f'<text x="540" y="{y + 216}" {FONT} font-size="58" text-anchor="middle" fill="{GOLD}">ENTRA EN EL GARAJE!</text></g>')


def vault(x, y, s, t, open_k=0.0):
    """Puerta de cámara acorazada redonda, genérica. open_k 0..1 la abre (se estrecha hacia un lado)."""
    spin = 30 * math.sin(t * 1.5)
    o = f'<ellipse cx="{x}" cy="{y + 430 * s}" rx="{420 * s:.0f}" ry="{45 * s:.0f}" fill="url(#v51sh)"/>'
    frame = ('<circle r="430" fill="url(#v51frame)"/><circle r="395" fill="#111"/>'
             + ''.join(f'<circle cx="{410 * math.cos(i * math.pi / 8):.0f}" cy="{410 * math.sin(i * math.pi / 8):.0f}" '
                       f'r="10" fill="#adb5bd"/>' for i in range(16)))
    inside = ''
    if open_k > 0:
        inside = ('<circle r="390" fill="#2b1d0e"/>'
                  + ''.join(f'<rect x="{-260 + c * 130}" y="{60 - r * 70}" width="110" height="58" rx="8" '
                            f'fill="url(#v51cash)" stroke="#1b4332" stroke-width="4"/>' for r in range(4) for c in range(4))
                  + ''.join(f'<rect x="{-250 + c * 170}" y="190" width="150" height="60" rx="6" fill="url(#v51gold)" '
                            f'stroke="#7a5c00" stroke-width="4"/>' for c in range(3)))
    door = ('<circle r="385" fill="url(#v51door)"/><circle r="300" fill="none" stroke="#5c677d" stroke-width="14"/>'
            + ''.join(f'<circle cx="{330 * math.cos(i * math.pi / 6):.0f}" cy="{330 * math.sin(i * math.pi / 6):.0f}" '
                      f'r="16" fill="#495057"/>' for i in range(12))
            + f'<g transform="rotate({spin:.1f})"><circle r="120" fill="#adb5bd" stroke="#343a40" stroke-width="10"/>'
            + ''.join(f'<rect x="-14" y="-260" width="28" height="160" rx="12" fill="#343a40" transform="rotate({a})"/>'
                      for a in (0, 120, 240))
            + '<circle r="40" fill="#343a40"/></g>'
            '<path d="M-250 -230 Q-120 -330 60 -320" stroke="#fff" stroke-width="22" fill="none" opacity=".45" '
            'stroke-linecap="round"/>')
    sx = max(0.08, 1 - open_k * 0.92)
    o += (f'<g transform="translate({x},{y}) scale({s:.2f})">' + toon(frame + inside)
          + f'<g transform="translate({-380 * (1 - sx):.0f},0) scale({sx:.2f},1)">' + toon(door) + '</g></g>')
    return o


def truck(x, y, s, t, flip=False):
    """Furgón blindado genérico (sin marca)."""
    wr = (t * 400) % 360
    body = ('<rect x="-330" y="-260" width="470" height="300" rx="26" fill="url(#v51truck)"/>'
            '<path d="M140 -200 L270 -200 Q330 -190 340 -100 L340 40 L140 40 Z" fill="url(#v51truck)"/>'
            '<path d="M160 -180 L260 -180 Q300 -170 312 -110 L160 -110 Z" fill="#a8dadc"/>'
            '<rect x="-300" y="-230" width="410" height="30" fill="#fff" opacity=".18"/>'
            f'<rect x="-270" y="-150" width="280" height="80" rx="14" fill="{GOLD}" stroke="#111" stroke-width="6"/>'
            f'<text x="-130" y="-95" {FONT} font-size="54" text-anchor="middle" fill="#111">$ $ $</text>'
            + ''.join(f'<circle cx="{-310 + i * 60}" cy="20" r="7" fill="#0b2015"/>' for i in range(8))
            + '<rect x="-330" y="30" width="670" height="26" rx="8" fill="#343a40"/>'
            '<rect x="316" y="-60" width="26" height="30" rx="6" fill="#fff3b0"/>')
    wheels = ''.join(f'<g transform="translate({wx},60) rotate({wr:.0f})"><circle r="62" fill="#212529"/>'
                     f'<circle r="28" fill="#adb5bd"/><rect x="-5" y="-55" width="10" height="110" fill="#495057"/></g>'
                     for wx in (-200, 220))
    sc = -s if flip else s
    return (f'<ellipse cx="{x}" cy="{y + 125 * s}" rx="{360 * s:.0f}" ry="{30 * s:.0f}" fill="url(#v51sh)"/>'
            f'<g transform="translate({x},{y}) scale({sc:.2f},{s:.2f})">' + toon(body + wheels) + '</g>')


def phone(x, y, s, t):
    """Móvil con el mensaje del chivatazo (texto inventado)."""
    k = ease(t / 0.5)
    return (f'<g transform="translate({x},{y}) rotate({-6 + 3 * math.sin(t * 2):.1f}) scale({s:.2f})">'
            + toon('<rect x="-170" y="-320" width="340" height="640" rx="44" fill="#212529"/>'
                   '<rect x="-145" y="-280" width="290" height="560" rx="20" fill="#e9ecef"/>'
                   '<rect x="-40" y="-305" width="80" height="12" rx="6" fill="#495057"/>')
            + f'<g opacity="{k:.2f}"><rect x="-130" y="-200" width="250" height="150" rx="24" fill="{LIME}"/>'
            f'<text x="-5" y="-140" {FONT} font-size="34" text-anchor="middle" fill="#111">FURGÓN</text>'
            f'<text x="-5" y="-92" {FONT} font-size="34" text-anchor="middle" fill="#111">A LAS 3:00</text></g>'
            f'<circle cx="0" cy="80" r="{70 + 8 * math.sin(t * 6):.0f}" fill="#d00000" opacity=".85"/>'
            f'<text y="100" {FONT} font-size="60" text-anchor="middle" fill="#fff">!</text></g>')


def cash_rain(t, n=14):
    o = ""
    for i in range(n):
        x = (i * 83 + 40) % 1080
        y = ((t * 380 + i * 211) % 1500) + 200
        r = (t * 120 + i * 40) % 360
        o += (f'<g transform="translate({x},{y:.0f}) rotate({r:.0f})"><rect x="-44" y="-22" width="88" height="44" '
              f'rx="6" fill="url(#v51cash)" stroke="#1b4332" stroke-width="3"/>'
              f'<text y="12" {FONT} font-size="28" text-anchor="middle" fill="#1b4332">$</text></g>')
    return o


def bank(x, y, s):
    """Fachada de banco genérica (sin nombre real)."""
    return (f'<g transform="translate({x},{y}) scale({s:.2f})">'
            + toon('<rect x="-420" y="-380" width="840" height="380" fill="#e9ecef"/>'
                   '<path d="M-470 -380 L0 -560 L470 -380 Z" fill="#ced4da"/>'
                   + ''.join(f'<rect x="{-380 + i * 160}" y="-360" width="60" height="340" fill="#f8f9fa" '
                             f'stroke="#adb5bd" stroke-width="6"/>' for i in range(6))
                   + '<rect x="-470" y="-20" width="940" height="30" fill="#adb5bd"/>')
            + f'<text y="-420" {FONT} font-size="70" text-anchor="middle" fill="#495057">BANCO</text></g>')


def hook_image(t, a, talk=True):
    o = DEFS + cash_rain(t, 10)
    o += vault(540, 1040, 1.02 + 0.02 * math.sin(t * 3), t, open_k=0.55 + 0.1 * math.sin(t * 2))
    o += badge(540, 1560, 0.95 + 0.04 * math.sin(t * 5), "¡SIN GLITCHES!", fill=GOLD, fs=84, rot=-4)
    o += person(170, 1780, 0.42, face="shock", mouth=m(a) if talk else None, **ROBBER)
    return o


def s0(t, a, W, D):  # gancho: cámara acorazada abierta y billetes desde el fotograma 0
    return hook_image(t, a)


def s1(t, a, W, D):  # cámara acorazada de un banco grande de Vice City
    tb = wa(W, ["banco", "grande"], D * 0.6)
    o = DEFS + bank(540, 1250, 1.0)
    o += vault(540, 1000, 0.45 + 0.45 * ease((t - tb) / 0.5), t, open_k=0.0) if t >= tb else ""
    o += badge(540, 1440, ease(t / 0.35), "SIN GLITCHES", fill=LIME, fs=64, rot=-2)
    o += person(880, 1760, 0.42, face="smile", mouth=m(a), **ROBBER)
    return o


def s2(t, a, W, D):  # Yasmani vende el chivatazo del furgón blindado
    tf = wa(W, ["furgón", "blindado"], D * 0.6)
    o = DEFS + phone(300, 1000, 0.95, t)
    if t >= tf:
        k = ease((t - tf) / 0.5)
        o += truck(1400 - 620 * k, 1500, 0.78, t, flip=True)
    o += badge(540, 1760, ease(t / 0.35), "CHIVATAZO DE YASMANI", fill=PINK, ink="#fff", fs=54, rot=2)
    return o


def s3(t, a, W, D):  # el guarda abre; entra rápido; la puerta se cierra; lo que más paga
    tp = wa(W, ["paga", "más"], D * 0.75)
    k = min(1.0, t / 1.0) if t < tp else 1.0
    o = DEFS + vault(540, 1020, 0.98, t, open_k=ease(k) * (1 - 0.35 * ease((t - tp + 0.6) / 0.6)))
    if t < tp:
        o += badge(540, 1640, ease(t / 0.35), "¡QUE SE CIERRA!", fill="#fff", ink="#d00000", fs=64, rot=-3)
    else:
        o += cash_rain(t - tp, 16)
        o += badge(540, 1600, ease((t - tp) / 0.3), "LO QUE MÁS PAGA", fill=GOLD, fs=70, rot=3)
    return o


def s4(t, a, W, D):  # pregunta + cierre del garaje; bucle: termina en la imagen del gancho
    tc = wa(W, ["Comenta", "comenta"], D * 0.3)
    o = hook_image(t, a, talk=True)
    if t < tc:
        o += badge(540, 1690, ease(t / 0.3), "¿BANCO O COCHES?", fill=PINK, ink="#fff", fs=60, rot=3 * math.sin(t * 2))
    elif t < D - 0.35:
        o += garage_bar(t, tc, y=1350)
    return o


VAULT_BG = ('<defs><linearGradient id="v51bg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1b263b"/>'
            '<stop offset="1" stop-color="#0d1321"/></linearGradient></defs><rect width="1080" height="1920" fill="url(#v51bg)"/>'
            '<rect y="1500" width="1080" height="420" fill="#2b2d42"/>'
            + ''.join(f'<rect x="{x}" y="1500" width="6" height="420" fill="#1b1d2e"/>' for x in range(0, 1080, 120)))
SCENES = [
    dict(bg=VAULT_BG, fn=s0, big="DINERO", h="Lo más rápido", sub="GTA 6 · sin glitches"),
    dict(bg=bg_neon_city(), fn=s1, h="Cámara acorazada", sub="de un banco grande de Vice City"),
    dict(bg=bg_neon_city(seed=2), fn=s2, h="El chivatazo de Yasmani", sub="dónde para el furgón blindado"),
    dict(bg=VAULT_BG, fn=s3, h="Entra cuando abra el guarda", sub="antes de que se cierre"),
    dict(bg=VAULT_BG, fn=s4, big="DINERO", h="Lo más rápido", sub="GTA 6 · sin glitches"),
]

META = dict(
    title="GTA 6: la forma más rápida de ganar dinero",
    thumb="#51 HAZTE RICO",
    description="¿Cómo ganar dinero rápido en GTA 6 sin glitches? Las guías de GameSpot, PC Gamer y GamesRadar "
                "coinciden: los atracos a bancos grandes, y sobre todo su cámara acorazada, son lo que más paga. "
                "Yasmani te vende el chivatazo de dónde va a parar el furgón blindado; cuando el guarda abre la "
                "cámara, entra rápido, porque la puerta se cierra. Se abre avanzada la historia. Sin glitches ni "
                "trampas. Arte propio, sin capturas ni logotipos.\n\n"
                "Y comenta: tu coche entra en El Garaje de Leonida, el garaje que construimos entre todos.\n"
                "#shorts #gta6 #gtavi #dinero #gta6trucos",
    tags=["GTA 6", "GTA VI", "dinero GTA 6", "GTA 6 dinero rápido", "ganar dinero GTA 6", "cámara acorazada",
          "Yasmani", "GTA 6 trucos", "GTA 6 guía", "El Garaje de Leonida"],
    made_for_kids=False,
    pinned="¿Cuánto dinero llevas ya en Leonida? Esta noche, el #52. Comenta: tu coche entra en el garaje",
    related="Truco #43: GTA 6: el coche más rápido, gratis (0043-coche-mas-rapido-gratis)",
)

facts = [
    ("Los atracos son la mejor forma de ganar dinero rápido en GTA 6; mejor los bancos grandes que las tiendas",
     "GameSpot ('Best Ways To Make Money Fast In GTA 6'); PC Gamer ('GTA 6: The fastest ways to make money'); "
     "también VGC", "consultado 2027-01-01 por resúmenes de búsqueda (webs no accesibles desde el entorno)"),
    ("La cámara acorazada se abre cuando el guarda del furgón blindado la abre; Yasmani da el chivatazo del furgón; "
     "si tardas, la puerta se cierra",
     "GamesRadar ('How to open GTA 6 vaults'); PC Gamer ('GTA 6 vault: How to open them'); GameSpot ('How To Open "
     "Bank Vaults In GTA 6')", "consultado 2027-01-01"),
    ("Fuera de la voz: precio del chivatazo (10.000 $ / 5.000 $), capítulo exacto, botín (60.000-200.000 $), "
     "Lombank Downtown", "guías varias, no coinciden", "no usado"),
]
