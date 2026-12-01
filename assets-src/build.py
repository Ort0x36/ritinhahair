"""Gera ../index.html, favicon.svg, robots.txt e sitemap.xml a partir de index.src.html.
Uso: python3 assets-src/build.py   (rodar dentro de ritinha-dublin/site)
O _ferramentas/publicar.py troca SITE sozinho pelo domínio real da Vercel.
Logo: assets-src/logo.py (RR, pílula e selo em curvas, fiel às capas dos destaques do Instagram)."""
import math, pathlib, sys
HERE = pathlib.Path(__file__).resolve().parent; SITE_DIR = HERE.parent
sys.path.insert(0, str(HERE))
from logo import rr, pilula, selo, PRETO, PEROLA, TAUPE, BLUSH, CACAU  # noqa: E402

SITE = "https://ritinhahair.vercel.app/"
OG_VER = 1
PREVIEW = True   # noindex enquanto for prévia

MARCA = pilula(PEROLA, TAUPE)  # abertura: pílula com contorno duplo + RR (3 filhos animam em sequência)


def ondas(w, h, n, amp, per, cor, larg=1.6, fase=0.0, liso=False):
    """n fios horizontais ondulados (ou lisos) num viewBox w x h, esticável."""
    out = []
    for i in range(n):
        y0 = h * (i + 1) / (n + 1)
        if liso:
            d = f"M0 {y0:.1f}H{w}"
        else:
            pts = []
            for k in range(0, int(w) + 1, 6):
                y = y0 + amp * math.sin((k / per) * 2 * math.pi + i * 1.3 + fase) + amp * .35 * math.sin(k / per * 5.1 + i)
                pts.append(f"{k} {y:.1f}")
            d = "M" + " L".join(pts)
        out.append(f'<path d="{d}" style="fill:none;stroke:{cor[i % len(cor)]};stroke-width:{larg}" vector-effect="non-scaling-stroke"/>')
    return out


def svg_ondas(w, h, n, amp, per, cor, liso=False, larg=1.6):
    return (f'<svg viewBox="0 0 {w} {h}" preserveAspectRatio="none" aria-hidden="true">'
            + "".join(ondas(w, h, n, amp, per, cor, larg, liso=liso)) + "</svg>")


CORES_FIO = ["#6B4542", "#A3898A", "#4A2826", "#C9B3B2"]
CORES_MECHA = ["#8E5E4C", "#C9B3B2", "#6B4542", "#A3898A"]


def mecha_hero():
    """Mecha vertical do topo em duas camadas (ondulada e lisa). O JS revela a lisa acima da chapinha
    só com transform (wrapper que desce + miolo que sobe), sem clip-path."""
    W, Hh, n = 160, 600, 11
    lisos, ond = [], []
    for i in range(n):
        x0 = 20 + i * 12
        lisos.append(f'<path d="M{x0} 0V{Hh}" style="stroke:{CORES_MECHA[i % 4]}"/>')
        pts = []
        for y in range(0, Hh + 1, 8):
            x = x0 + (6 + y / 60) * math.sin(y / 46 + i * .9) + (i - n / 2) * y / 220
            pts.append(f"{x:.1f} {y}")
        ond.append(f'<path d="M{" L".join(pts)}" style="stroke:{CORES_MECHA[i % 4]}"/>')
    sv = f'<svg class="fios" viewBox="0 0 {W} {Hh}" preserveAspectRatio="none" aria-hidden="true">'
    luz = ('<defs><linearGradient id="mh-luz" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#FFF1F1" stop-opacity="0"/>'
           '<stop offset=".5" stop-color="#FFF1F1" stop-opacity=".55"/><stop offset="1" stop-color="#FFF1F1" stop-opacity="0"/></linearGradient></defs>')
    onda = sv + '<g style="fill:none;stroke-width:3">' + "".join(ond) + '</g></svg>'
    liso = (sv + luz + '<g style="fill:none;stroke-width:3.4">' + "".join(lisos)
            + '<rect x="14" y="120" width="140" height="70" style="fill:url(#mh-luz)"/></g></svg>')
    return (f'<div class="mh-c mh-onda"><div class="mh-i">{onda}</div></div>'
            f'<div class="mh-c mh-liso"><div class="mh-i">{liso}</div></div>')


M101_COR = ["#5E3A2E", "#8A5A45", "#4A2826", "#A8745C", "#6B4542"]


def mecha_101():
    """Assinatura do ofício (seção Progressiva 101): a mecha presa no topo, em três camadas do mesmo
    tamanho (ondulada, produto, lisa). Viewbox 200x480; raiz em y=18, pontas lisas em y=470."""
    n = 13
    onda, creme, liso, luz = [], [], [], []
    for i in range(n):
        xt = 74 + i * 4.3
        xb = 34 + i * 11
        larg = 4.6 if i % 2 else 5.4
        cor = M101_COR[i % len(M101_COR)]
        # liso: curva suave, longa
        liso.append(f'<path d="M{xt:.1f} 18C{xt:.1f} 150 {xb:.1f} 300 {xb:.1f} 470" style="stroke:{cor};stroke-width:{larg}"/>')
        # ondulado: encolhe (pontas em 418), abre mais, onda que cresce e frizz nas pontas
        pts = []
        xbo = 18 + i * 13.7
        for k in range(0, 41):
            u = k / 40
            y = 18 + u * 400
            base = xt + (xbo - xt) * (u ** 1.25)
            amp = 2 + 15 * u
            x = base + amp * math.sin(u * 7.2 + i * .85) + (2.6 * u * u) * math.sin(u * 61 + i * 2.3)
            pts.append(f"{x:.1f} {y:.1f}")
        d = "M" + " L".join(pts)
        onda.append(f'<path d="{d}" style="stroke:{cor};stroke-width:{larg}"/>')
        creme.append(f'<path d="{d}" style="stroke:#FFF1E6;stroke-width:2.2"/>')
    for i in (2, 5, 8, 11):
        xt = 74 + i * 4.3; xb = 34 + i * 11
        luz.append(f'<path d="M{xt + 1.2:.1f} 70C{xt + 1.2:.1f} 150 {xb:.1f} 250 {xb:.1f} 300" style="stroke:#F7DCD2;stroke-width:1.6;opacity:.75"/>')
    sv = '<svg viewBox="0 0 200 480" aria-hidden="true">'
    g = '<g style="fill:none;stroke-linecap:round;stroke-linejoin:round">'
    return {
        "M101_ONDA": sv + g + "".join(onda) + "</g></svg>",
        "M101_CREME": sv + g + "".join(creme) + "</g></svg>",
        "M101_LISO": sv + g + "".join(liso) + "".join(luz) + "</g></svg>",
    }


PINCEL = ('<svg viewBox="0 0 120 40" aria-hidden="true">'
          '<rect x="2" y="15" width="62" height="10" rx="5" style="fill:#1A1414;stroke:#C9B3B2;stroke-width:1.4"/>'
          '<path d="M62 11h14l4 4v10l-4 4H62z" style="fill:#C9B3B2"/>'
          '<path d="M80 9h30a6 6 0 0 1 6 6v10a6 6 0 0 1-6 6H80z" style="fill:#F4E4DA;stroke:#4A2826;stroke-width:1.4"/>'
          '<path d="M88 12v16M95 12v16M102 12v16M109 12v16" style="stroke:#B99A90;stroke-width:1.2"/></svg>')
GOTA_AGUA = ('<svg viewBox="0 0 20 28" aria-hidden="true"><path d="M10 1C6 9 2 13 2 18a8 8 0 0 0 16 0c0-5-4-9-8-17z" '
             'style="fill:#BFE3F2;stroke:#5A8FA6;stroke-width:1.4"/><path d="M6.5 18.5a3.5 3.5 0 0 0 3.5 3.5" style="fill:none;stroke:#fff;stroke-width:1.6;stroke-linecap:round"/></svg>')


FERRO = ('<svg viewBox="0 0 28 64" aria-hidden="true">'
         '<rect x="8" y="1" width="12" height="27" rx="6" style="fill:#1A1414;stroke:#C9B3B2;stroke-width:1.2"/>'
         '<rect x="11.5" y="7" width="5" height="3.4" rx="1.6" style="fill:#F0C3C0"/>'
         '<rect x="4.5" y="29" width="8.5" height="34" rx="2.6" style="fill:#1A1414;stroke:#C9B3B2;stroke-width:1"/>'
         '<rect x="15" y="29" width="8.5" height="34" rx="2.6" style="fill:#1A1414;stroke:#C9B3B2;stroke-width:1"/>'
         '<rect x="10.4" y="31" width="2.6" height="30" style="fill:#F0C3C0"/>'
         '<rect x="15" y="31" width="2.6" height="30" style="fill:#F0C3C0"/>'
         '<circle cx="14" cy="28.5" r="3.4" style="fill:#C9B3B2"/></svg>')


def ic(corpo):
    return f'<svg viewBox="0 0 44 44" aria-hidden="true" style="fill:none;stroke:#4A2826;stroke-width:2.2;stroke-linecap:round;stroke-linejoin:round">{corpo}</svg>'


def fios_ic(fn, n=5, x0=10, passo=6, y0=8, y1=38):
    out = []
    for i in range(n):
        pts = [fn(x0 + i * passo, y, i) for y in range(y0, y1 + 1, 2)]
        out.append('<path d="M' + " L".join(f"{x:.1f} {y}" for x, y in pts) + '"/>')
    return "".join(out)


IC = {
 "IC_FRIZZ": ic(fios_ic(lambda x, y, i: (x + (1.6 if (y // 2 + i) % 3 == 0 else -1.2) * (y - 8) / 30 + (i - 2) * (y - 8) / 22, y))),
 "IC_ONDA": ic(fios_ic(lambda x, y, i: (x + 3 * math.sin((y - 8) / 30 * 2 * math.pi * 1.2), y), n=4, x0=11, passo=7)),
 "IC_CACHO": ic(fios_ic(lambda x, y, i: (x + 4 * math.sin((y - 8) / 30 * 2 * math.pi * 2.6 + i), y), n=4, x0=10, passo=8)),
 "IC_CRESPO": ic(fios_ic(lambda x, y, i: (x + 2.6 * (1 if (y // 2) % 2 else -1) + (i - 1.5) * (y - 8) / 9, y), n=4, x0=11, passo=7)),
 "IC_VIRGEM": ic('<path d="M22 6C14 16 11 22 11 28a11 11 0 0 0 22 0c0-6-3-12-11-22z"/><path d="M17 29a5 5 0 0 0 5 5"/>'),
 "IC_LISO": ic(fios_ic(lambda x, y, i: (x, y))),
 "IC_COR": ic('<circle cx="22" cy="22" r="15"/><circle cx="16" cy="17" r="3" style="fill:#B0172E;stroke:none"/><circle cx="26" cy="15" r="3" style="fill:#B4572A;stroke:none"/><circle cx="29" cy="25" r="3" style="fill:#4A2E26;stroke:none"/><circle cx="19" cy="28" r="3.4" style="fill:#F0C3C0;stroke:#4A2826;stroke-width:1.4"/>'),
 "IC_LUZES": ic(fios_ic(lambda x, y, i: (x, y), y1=26) + '<path d="M10 28v10M16 28v10M22 28v10M28 28v10M34 28v10" style="stroke:#D9B48A;stroke-width:3"/>'),
 "IC_C1": ic('<circle cx="22" cy="14" r="7"/><path d="M15 12c-2 6-2 10 0 14M29 12c2 6 2 10 0 14"/><path d="M10 40c2-7 7-10 12-10s10 3 12 10"/>'),
 "IC_C2": ic('<circle cx="22" cy="13" r="7"/><path d="M15 11c-3 8-3 16-1 22M29 11c3 8 3 16 1 22"/><path d="M10 41c2-7 7-10 12-10s10 3 12 10"/>'),
 "IC_C3": ic('<circle cx="22" cy="11" r="6.5"/><path d="M15.5 9c-3 10-4 22-2 32M28.5 9c3 10 4 22 2 32"/><path d="M12 42c2-8 6-11 10-11s8 3 10 11"/>'),
 "IC_C4": ic('<circle cx="22" cy="9" r="5.5"/><path d="M16.5 7c-3 12-4 26-3 36M27.5 7c3 12 4 26 3 36M19 14c-1 10-1 20 0 29M25 14c1 10 1 20 0 29"/>'),
 "IC_ESPELHO": ic('<path d="M10 40V20a12 12 0 0 1 24 0v20z"/><path d="M15 38V21a7 7 0 0 1 7-7"/><path d="M27 18l-6 8M29 24l-4 5" style="stroke:#F0A9A6"/>'),
 "IC_VOLUME": ic('<path d="M14 8c-6 10-6 22 0 30M30 8c6 10 6 22 0 30"/><path d="M8 23h8l-3-3M8 23l5 3M36 23h-8l3-3M36 23l-5 3"/>'),
 "IC_FOLHA": ic('<path d="M10 34C10 18 20 9 36 8c0 16-9 26-24 26z"/><path d="M10 34L26 18"/>'),
 "IC_DUVIDA": ic('<path d="M8 10h28v20H20l-8 6v-6H8z"/><path d="M18.5 16.5a3.5 3.5 0 1 1 5 3.2c-1 .5-1.5 1.2-1.5 2.3"/><circle cx="22" cy="26" r=".6" style="fill:#4A2826"/>'),
}

I = {
 "MARCA": MARCA,
 "SELO_NOITE": selo(PEROLA, fundo=PRETO, linha=TAUPE),
 "SELO_BLUSH": selo(CACAU, fundo=BLUSH),
 "SELO_CACAU": selo(CACAU),
 "FERRO": FERRO,
 "FERRO_ALCA": FERRO,
 "FERRO_H": ('<svg viewBox="0 0 150 40" aria-hidden="true">'
             '<path d="M104 8H10a6 6 0 0 0 0 12h94z" style="fill:#1A1414;stroke:#C9B3B2;stroke-width:1.4"/>'
             '<path d="M104 22H10a6 6 0 0 0 0 12h94z" style="fill:#1A1414;stroke:#C9B3B2;stroke-width:1.4"/>'
             '<rect x="8" y="17" width="92" height="3" style="fill:#F0C3C0"/><rect x="8" y="22" width="92" height="3" style="fill:#F0C3C0"/>'
             '<rect x="102" y="11" width="44" height="20" rx="10" style="fill:#1A1414;stroke:#C9B3B2;stroke-width:1.4"/>'
             '<circle cx="106" cy="21" r="5" style="fill:#C9B3B2"/><rect x="124" y="18" width="12" height="6" rx="3" style="fill:#F0C3C0"/></svg>'),
 "ONDAS_INTRO": svg_ondas(330, 22, 5, 2.6, 36, ["#6B4542", "#A3898A", "#4A2826"], larg=1.4),
 "ONDAS_FIO": svg_ondas(1200, 46, 6, 4.5, 90, CORES_FIO),
 "LISOS_FIO": svg_ondas(1200, 46, 6, 0, 1, CORES_FIO, liso=True),
 "ONDAS_PROG": svg_ondas(300, 14, 4, 2.2, 22, ["#C9B3B2", "#A3898A"], larg=1.4),
 "MECHA_HERO": mecha_hero(),
 "GOTA": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M12 3C8 8 6 11 6 14.5a6 6 0 0 0 12 0C18 11 16 8 12 3z"/><path d="M9.5 15a2.5 2.5 0 0 0 2.5 2.5"/></svg>',
 "SETA_E": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" aria-hidden="true"><path d="M15 5l-7 7 7 7"/></svg>',
 "SETA_D": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" aria-hidden="true"><path d="M9 5l7 7-7 7"/></svg>',
 "WA": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15L2 22l5.2-1.4A10 10 0 1 0 12 2zm5.2 14c-.2.6-1.3 1.2-1.8 1.2-.5.1-1 .2-3.3-.7-2.8-1.1-4.5-4-4.7-4.2-.1-.2-1.1-1.5-1.1-2.8s.7-2 1-2.3c.2-.3.5-.3.7-.3h.5c.2 0 .4 0 .6.5l.8 2c.1.2.1.3 0 .5l-.4.6c-.1.1-.3.3-.1.6.7 1.1 1.5 1.8 2.6 2.4.3.1.5.1.6-.1l.8-1c.2-.2.4-.2.6-.1l1.9.9c.3.1.4.2.5.3.1.3.1.8-.1 1.4z"/></svg>',
 "PIN": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a7 7 0 0 0-7 7c0 5 7 13 7 13s7-8 7-13a7 7 0 0 0-7-7zm0 9.5A2.5 2.5 0 1 1 12 6.5a2.5 2.5 0 0 1 0 5z"/></svg>',
 "PINCEL": PINCEL,
 "GOTA_AGUA": GOTA_AGUA,
 "CAL": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" aria-hidden="true"><rect x="3" y="5" width="18" height="16" rx="3"/><path d="M3 10h18M8 3v4M16 3v4"/></svg>',
 "IG": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/></svg>',
}
I.update(IC)
I.update(mecha_101())
t = (HERE / "index.src.html").read_text(encoding="utf-8")
t = t.replace("{{SITE}}", SITE).replace("{{OG_VER}}", str(OG_VER)).replace("{{ROBOTS}}", '<meta name="robots" content="noindex">' if PREVIEW else "")
for k, v in I.items():
    t = t.replace("{{%s}}" % k, v)
assert "{{" not in t, "marcador sem valor: " + t[t.index("{{"):t.index("{{") + 30]
(SITE_DIR / "index.html").write_text(t, encoding="utf-8")
fav = rr(PEROLA, PRETO)
(SITE_DIR / "favicon.svg").write_text(fav.replace('<svg ', '<svg xmlns="http://www.w3.org/2000/svg" ', 1).replace(' aria-hidden="true"', ''), encoding="utf-8")
(SITE_DIR / "robots.txt").write_text(("User-agent: *\nDisallow: /\n" if PREVIEW else "User-agent: *\nAllow: /\n") + f"Sitemap: {SITE}sitemap.xml\n", encoding="utf-8")
(SITE_DIR / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>{SITE}</loc></url></urlset>\n', encoding="utf-8")
print("index.html", (SITE_DIR / "index.html").stat().st_size // 1024, "KB")
