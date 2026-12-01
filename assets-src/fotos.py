"""Prepara as fotos do site a partir de docs/ (Instagram, Fresha e quadros dos reels da própria Ritinha).
Uso: python3 assets-src/fotos.py   (dentro de site/)
Saída: img/*.jpg, JPG progressivo q84. Nenhuma foto com criança."""
import pathlib
from PIL import Image

HERE = pathlib.Path(__file__).resolve().parent
DOCS = HERE.parent.parent / "docs"; IMG = HERE.parent / "img"; IMG.mkdir(exist_ok=True)


def sai(im, nome, larg, caixa=None, prop=None, q=84):
    """caixa: recorte (x0,y0,x1,y1) em fração da imagem; prop: largura/altura final (recorte central)."""
    im = im.convert("RGB")
    if caixa:
        W, H = im.size; im = im.crop((int(caixa[0] * W), int(caixa[1] * H), int(caixa[2] * W), int(caixa[3] * H)))
    if prop:
        W, H = im.size
        if W / H > prop:
            nw = int(H * prop); x = (W - nw) // 2; im = im.crop((x, 0, x + nw, H))
        else:
            nh = int(W / prop); y = (H - nh) // 2; im = im.crop((0, y, W, y + nh))
    if im.width > larg:
        im = im.resize((larg, round(im.height * larg / im.width)), Image.LANCZOS)
    im.save(IMG / nome, quality=q, optimize=True, progressive=True)
    print(f"{nome:28s} {im.size}")


F = lambda n: Image.open(DOCS / "fresha" / f"{n}.jpg")
R = lambda n: Image.open(DOCS / "reels" / f"{n}.jpg")

# topo: Rita com o leque de chapinhas (post de 17/09/2026)
sai(Image.open(DOCS / "ig" / "01-hd.jpg"), "rita-chapinhas.jpg", 1000, caixa=(0.02, 0.0, 0.98, 1.0), prop=0.72)
# antes e depois 1: mesma cliente (Fresha, portfólio)
sai(F("f11"), "antes-volume.jpg", 900, caixa=(0.04, 0.0, 0.96, 1.0), prop=0.8)
sai(F("f09"), "depois-volume.jpg", 563, caixa=(0.326, 0.291, 0.829, 0.92), prop=0.8)
# antes e depois 2: cobre (reel de 15/10/2026 com @samysouza_)
sai(R("r05-2_001"), "antes-cobre.jpg", 720, caixa=(0, 0.0, 1, 0.9), prop=0.8)
sai(R("r05-2_022"), "depois-cobre.jpg", 720, caixa=(0, 0.06, 1, 1.0), prop=0.8)
# as 3 coisas: produto, profissional, chapinha
sai(R("r10-0_001"), "produto.jpg", 640, caixa=(0, 0.25, 1, 0.95), prop=0.8)
sai(F("f03"), "profissional.jpg", 700, caixa=(0.06, 0.0, 0.56, 1.0), prop=0.8)
sai(R("r08-1_020"), "chapinha-lizze.jpg", 640, caixa=(0, 0.15, 1, 0.85), prop=0.8)
# galeria
sai(F("f05"), "g-cobre-riso.jpg", 820, prop=0.8)
sai(R("r09-2_014"), "g-vermelho.jpg", 720, caixa=(0, 0.04, 1, 0.96), prop=0.75)
sai(F("f13"), "g-preto-ondas.jpg", 900, caixa=(0, 0.04, 1, 0.98), prop=0.75)
sai(R("r10-0_020"), "g-chanel.jpg", 720, caixa=(0, 0.25, 1, 1.0), prop=0.75)
sai(R("r02-0_013"), "g-preto-longo.jpg", 720, caixa=(0, 0.0, 1, 0.98), prop=0.75)
sai(F("f07"), "g-cobre-costas.jpg", 900, prop=0.75)
sai(F("f14"), "g-iluminado.jpg", 900, caixa=(0, 0.06, 1, 1.0), prop=0.75)
sai(R("r12-1_016"), "g-castanho.jpg", 720, caixa=(0.08, 0.0, 0.92, 0.76), prop=0.75)
# a Rita e as clientes
sai(F("f04"), "rita-espelho.jpg", 900, prop=0.8)
sai(F("f10"), "rita-cliente.jpg", 900, prop=0.8)
sai(F("f12"), "rita-ruiva.jpg", 900, prop=0.8)
# estúdio e Dame St
sai(F("f00"), "estudio.jpg", 1200)
