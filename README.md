# Site da Ritinha Mãos de Chapinha (prévia)

Site estático, uma página, em inglês com botão PT (detecta o idioma do celular; `?lang=pt` força).

## Gerar
```
cd ritinha-dublin/site
python3 assets-src/fotos.py     # fotos de docs/ para img/ (só quando mudar fotos)
python3 assets-src/build.py     # index.html, favicon, robots, sitemap
python3 assets-src/make_og.py   # og-image.jpg (1200x630)
```

## Onde mexer
- `assets-src/index.src.html`: HTML, CSS e JS. `WHATSAPP_NUMBER = ""` fica no começo do `<script>` (prévia). Quando a Ritinha autorizar: `"353833111412"` (confirmar que é o WhatsApp dela).
- `assets-src/logo.py`: monograma RR, pílula com contorno duplo e selo redondo, em curvas (fonte Cormorant convertida, arquivos em `fontes-logo/`).
- `assets-src/build.py`: SVGs da chapinha, das mechas e dos ícones; `SITE`, `OG_VER`, `PREVIEW`.
- Horário: `HORAS` no JS (Fresha: ter a sex 10:00 às 19:00, sáb 08:00 às 17:00). Testar com `?t=11:00&d=1` (d: 0 = segunda).
- Preços do diagnóstico e dos serviços: objeto `SERV` no JS e seção `#servicos` (Fresha, 30/11/2026).

## Fotos (só na prévia; pedir autorização)
- `rita-chapinhas.jpg`: post do Instagram de 17/09/2026.
- Fresha da Ritinha (galeria e portfólio): `antes-volume`, `depois-volume` (mesma cliente), `profissional`, `g-cobre-riso`, `g-preto-ondas`, `g-cobre-costas`, `g-iluminado` (foto de avaliação), `rita-espelho`, `rita-cliente`, `rita-ruiva`, `estudio`.
- Quadros dos reels dela: `antes-cobre` e `depois-cobre` (15/10/2026), `produto` (28/05/2026), `chapinha-lizze` (30/06/2026), `g-vermelho` (09/06/2026), `g-chanel` (28/05/2026), `g-preto-longo` (22/01/2026), `g-castanho` (collab com @anabeasalgado, 19/11/2025).
- `dono-80.jpg` e `dono-160.jpg` (rosto nos botões de WhatsApp): recorte da `rita-chapinhas.jpg`.
- Nenhuma foto com criança.
