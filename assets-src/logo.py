"""Logo da Ritinha Mãos de Chapinha redesenhado em vetor, fiel ao original do Instagram
(capas dos destaques): monograma RR em serifa fina de alto contraste, dentro de uma pílula
com contorno duplo, e o selo redondo com "RITINHA · MÃOS DE CHAPINHA ·" em volta.
As letras viram curvas (fontTools) a partir de Cormorant, a serifa mais parecida com a do logo,
então o SVG não depende de fonte instalada. Coordenadas com 1 casa decimal.

Uso: from logo import rr, pilula, selo   (cada um devolve um <svg> pronto)
"""
import math, pathlib, re
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

F = pathlib.Path(__file__).resolve().parent / "fontes-logo"
PRETO = "#0E0B0B"; PEROLA = "#EDE4E5"; TAUPE = "#A3898A"; BLUSH = "#F0C3C0"; ROSA = "#FAD9DC"; CACAU = "#4A2826"


def _r1(d):
    return re.sub(r"-?\d+\.\d+", lambda m: f"{float(m.group()):.1f}".rstrip("0").rstrip("."), d)


def _glifo(fonte, ch, escala, x, y, ang=0.0, cx=0.0, cy=0.0):
    """Caminho SVG da letra `ch`, com a linha de base em (x, y), girado `ang` graus em volta de (cx, cy)."""
    f = TTFont(F / fonte); gs = f.getGlyphSet(); nome = f.getBestCmap()[ord(ch)]
    pen = SVGPathPen(gs)
    a = math.radians(ang); c, s = math.cos(a), math.sin(a)
    # escala com y invertido, depois rotação em torno de (cx, cy)
    tx = cx + (x - cx) * c - (y - cy) * s; ty = cy + (x - cx) * s + (y - cy) * c
    gs[nome].draw(TransformPen(pen, (escala * c, escala * s, escala * s, -escala * c, tx, ty)))
    return _r1(pen.getCommands()), gs[nome].width * escala


def _rr_paths(cx, base, alt):
    """Dois R sobrepostos: o segundo começa onde termina a barriga do primeiro, e a perna do primeiro passa por baixo dele."""
    f = TTFont(F / "Cormorant-400.ttf"); cap = f["OS/2"].sCapHeight or 630
    esc = alt / cap
    _, w = _glifo("Cormorant-400.ttf", "R", esc, 0, 0)
    passo = w * 0.56
    total = w + passo
    x0 = cx - total / 2
    d1, _ = _glifo("Cormorant-400.ttf", "R", esc, x0, base)
    d2, _ = _glifo("Cormorant-400.ttf", "R", esc, x0 + passo, base)
    return d1 + d2


def rr(cor=PEROLA, fundo=None, tam=None):
    """Só o monograma (favicon, carimbos pequenos)."""
    vb = "0 0 100 100"
    bg = f'<rect width="100" height="100" rx="22" style="fill:{fundo}"/>' if fundo else ""
    return (f'<svg viewBox="{vb}" aria-hidden="true"{" width=%d height=%d" % (tam, tam) if tam else ""}>{bg}'
            f'<path d="{_rr_paths(50, 66, 34)}" style="fill:{cor}"/></svg>')


def pilula(cor=PEROLA, linha=TAUPE, fundo=None):
    """Pílula com contorno duplo e o RR no centro (capa 'Cabelos' do Instagram). viewBox 0 0 120 160."""
    bg = f'<rect width="120" height="160" style="fill:{fundo}"/>' if fundo else ""
    return ('<svg viewBox="0 0 120 160" aria-hidden="true">' + bg +
            f'<rect x="6" y="6" width="108" height="148" rx="54" style="fill:none;stroke:{linha};stroke-width:2.2"/>'
            f'<rect x="12.5" y="12.5" width="95" height="135" rx="47.5" style="fill:none;stroke:{linha};stroke-width:1.3"/>'
            f'<path d="{_rr_paths(60, 98, 38)}" style="fill:{cor}"/></svg>')


def _texto_circular(txt, cx, cy, r, alt, fonte="Cormorant-600.ttf", centro_em=None):
    """Letras em caixa alta em volta do círculo, como no selo original: a base fica para fora, o topo
    aponta para o centro e o texto corre da esquerda para a direita pela parte de baixo.
    `centro_em` é o trecho que fica centralizado embaixo (ex.: "RITINHA • MÃOS")."""
    f = TTFont(F / fonte); cap = f["OS/2"].sCapHeight or 630; esc = alt / cap
    gs = f.getGlyphSet(); cmap = f.getBestCmap()
    larg = [gs[cmap[ord(ch)]].width * esc if ch != " " else alt * 0.42 for ch in txt]
    circ = 2 * math.pi * r
    folga = (circ - sum(larg)) / len(txt)
    # graus ocupados por cada letra (com a folga)
    passos = [math.degrees((w + folga) / r) for w in larg]
    i0 = txt.index(centro_em) if centro_em else 0; i1 = i0 + (len(centro_em) if centro_em else len(txt))
    meio_trecho = sum(passos[:i0]) + sum(passos[i0:i1]) / 2
    ang = 90 + meio_trecho  # o meio do trecho cai em 90 graus (embaixo); o texto anda no sentido anti-horário
    out = []
    for ch, w, pa in zip(txt, larg, passos):
        meio = ang - math.degrees((w / 2) / r)
        if ch.strip():
            a = math.radians(meio)
            px, py = cx + r * math.cos(a), cy + r * math.sin(a)
            d, _ = _glifo(fonte, ch, esc, px - w / 2, py, meio - 90, px, py)
            out.append(d)
        ang -= pa
    return "".join(out)


def selo(cor=CACAU, fundo=None, linha=None):
    """Selo redondo: RR no centro e 'RITINHA · MÃOS DE CHAPINHA ·' em volta. viewBox 0 0 200 200."""
    linha = linha or cor
    bg = f'<circle cx="100" cy="100" r="99" style="fill:{fundo}"/>' if fundo else ""
    txt = _texto_circular("RITINHA • MÃOS DE CHAPINHA • ", 100, 100, 86, 11.5, centro_em="RITINHA • MÃOS")
    return ('<svg viewBox="0 0 200 200" aria-hidden="true">' + bg +
            f'<circle cx="100" cy="100" r="92" style="fill:none;stroke:{linha};stroke-width:1.6"/>'
            f'<path d="{txt}" style="fill:{cor}"/>'
            f'<path d="{_rr_paths(100, 116, 32)}" style="fill:{cor}"/></svg>')


if __name__ == "__main__":
    out = pathlib.Path(__file__).resolve().parent / "logo-preview.html"
    out.write_text("<body style='margin:0;display:flex;gap:20px;flex-wrap:wrap;background:#777;padding:20px'>"
                   f"<div style='width:300px;background:{PRETO}'>{pilula()}</div>"
                   f"<div style='width:300px;background:{PRETO}'>{selo(PEROLA, linha=TAUPE)}</div>"
                   f"<div style='width:300px;background:{BLUSH}'>{selo()}</div>"
                   f"<div style='width:300px;background:{ROSA}'>{selo()}</div>"
                   f"<div style='width:120px'>{rr(PEROLA, PRETO)}</div></body>", encoding="utf-8")
    print(out)
