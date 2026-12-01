"""Gera ../og-image.jpg (1200x630), a prévia do link no WhatsApp. Uso: python3 assets-src/make_og.py
Selo da marca, nome grande, o que é, a foto real da Rita com as chapinhas e dois selos verdadeiros."""
import pathlib, sys
from playwright.sync_api import sync_playwright
HERE = pathlib.Path(__file__).resolve().parent; IMG = (HERE.parent / "img").as_uri()
sys.path.insert(0, str(HERE))
from logo import selo, PEROLA, PRETO, TAUPE  # noqa: E402
SELO = selo(PEROLA, fundo=PRETO, linha=TAUPE)
HTML = f"""<!DOCTYPE html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Gabarito:wght@700;800&family=Parkinsans:wght@400;600&display=swap" rel="stylesheet">
<style>*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1200px;height:630px;overflow:hidden;background:#0E0B0B;color:#EDE4E5;font-family:Parkinsans,sans-serif;position:relative}}
.t{{position:absolute;left:70px;top:62px;width:640px}}
.s{{width:120px;height:120px}}
h1{{font:800 86px/0.95 Gabarito;letter-spacing:-.03em;margin-top:26px}}
h1 span{{color:#F0C3C0}}
p{{font-size:29px;line-height:1.35;color:#C9B3B2;margin-top:22px;max-width:600px}}
.b{{display:flex;gap:12px;margin-top:28px}}
.b span{{border:2px solid #3A2D2D;border-radius:999px;padding:10px 20px;font-size:22px;font-weight:600}}
.b b{{color:#F0C3C0;font-family:Gabarito}}
.ft{{position:absolute;right:70px;top:36px;width:390px;height:558px;border-radius:999px;border:3px solid #A3898A;padding:12px}}
.ft::before{{content:"";position:absolute;inset:6px;border-radius:999px;border:1.5px solid #A3898A}}
.ft div{{width:100%;height:100%;border-radius:999px;overflow:hidden}}
.ft img{{width:100%;height:100%;object-fit:cover;object-position:50% 20%}}
.fios{{position:absolute;right:0;top:0;bottom:0;width:40px;background:repeating-linear-gradient(90deg,#6B4542 0 3px,transparent 3px 8px)}}
</style></head><body>
<div class="t"><div class="s">{SELO}</div>
<h1>Ritinha <span>Mãos de Chapinha</span></h1>
<p>Brazilian straightening, hair botox and colour on Dame Street, Dublin 2.</p>
<div class="b"><span><b>5.0</b> · 118 reviews on Fresha</span><span><b>20+</b> years with hair</span></div></div>
<div class="ft"><div><img src="{IMG}/rita-chapinhas.jpg"></div></div>
<div class="fios"></div>
</body></html>"""
tmp = HERE / "og-image.html"; tmp.write_text(HTML, encoding="utf-8")
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1200, "height": 630})
    pg.goto(tmp.as_uri()); pg.wait_for_load_state("networkidle"); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(500)
    pg.screenshot(path=str(HERE.parent / "og-image.jpg"), type="jpeg", quality=86); b.close()
tmp.unlink()
kb = (HERE.parent / "og-image.jpg").stat().st_size // 1024
print("og-image.jpg", kb, "KB", "(ATENÇÃO: acima de 300 KB)" if kb > 300 else "")
