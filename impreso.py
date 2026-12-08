"""Genera el cartel de precios imprimible (A4): python impreso.py
Versiones: papel (como su hoja de siempre), clara y oscura. Salida en impresos/."""
import subprocess
from pathlib import Path

ROOT = Path(__file__).parent
OUT = ROOT / 'impresos'
EDGE = r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe'
B = None  # precio en blanco: se escribe a mano

COL1 = [
 ('COLOR', [('Color raíz', 'desde 25 €'), ('Color completo', 'desde 30 €'), ('Humedad', '8 €')]),
 ('CORTES', [('Corte niño', '10 €'), ('Corte caballero', '13 €'), ('Corte señora', '15 €'), ('Corte flequillo', '5 €'), ('Rapado', '10 €')]),
 ('MECHAS', [('Mecha corto', '45 €'), ('Mecha medio', '65 €'), ('Mecha largo', '85 €'), ('Mecha extra largo', '110 €'),
             ('Bicolor corto', '48 €'), ('Bicolor medio', '70 €'), ('Bicolor largo', '90 €'), ('Bicolor extra largo', '110 €'),
             ('Pack mechas (12 mechas)', '40 €')]),
 ('ESTÉTICA', [('Manicura normal', '12 €'), ('Manicura semipermanente', '20 €'), ('Pedicura', 'desde 25 €'),
               ('Pedicura semipermanente', '28 €'), ('Media pedicura', '25 €'), ('Cejas', '9 €')]),
]
COL2 = [
 ('PEINADOS', [('Peinado corto', '12 €'), ('Peinado medio corto', '17 €'), ('Peinado medio', '18 €'), ('Peinado medio largo', '22 €'),
               ('Peinado cabello XL', '28 €'), ('Peinado difusor', 'desde 12 €'), ('Peinado novia + prueba', '95 €'),
               ('Peinado comunión', '35 €'), ('Trenza', '6 €'), ('Trenza boxeadora', '20 €'),
               ('Recogidos', ('desde', B)), ('Semirrecogidos', ('', B))]),
 ('MATIZ, BALAYAGE Y MODELADO', [('Matiz', 'desde 25 €'), ('Balayage deco', 'desde 75 €'), ('Balayage tinte', 'desde 70 €'),
                                 ('Modelado corto', '45 €'), ('Modelado medio', '55 €'), ('Modelado largo', '65 €')]),
 ('KERATINA', [('Keratina', '3,50 € / gr')]),
 ('TRATAMIENTOS', [('Tratamientos Arkhē', 'desde 22 €'), ('Caviar orgánico', 'desde 35 €'),
                   ('Tratamiento Tahe orgánico', ('', B)), ('Ampollas de hidratación', '6 €')]),
]
CONTACT = 'Av. Inmaculada Concepción, 42 · El Sauzal · 642 63 69 70 · Pago con tarjeta, NFC y Bizum'


def price(p):
    if isinstance(p, tuple):
        return f'{p[0]} <span class="blank"></span> €'.strip()
    return p


def col(sections, leader=True):
    out = ''
    for title, rows in sections:
        li = ''.join(f'<li><span>{n}</span>{"<i></i>" if leader else ""}<b>{price(p)}</b></li>' for n, p in rows)
        out += f'<h2>{title}</h2><ul>{li}</ul>'
    return out


FONTS = '''
@font-face{font-family:"Cormorant";src:url(../dist/assets/fonts/cormorant.woff2) format("woff2");font-weight:300 700}
@font-face{font-family:"Cormorant";src:url(../dist/assets/fonts/cormorant-italic.woff2) format("woff2");font-weight:300 700;font-style:italic}
@font-face{font-family:"DM Sans";src:url(../dist/assets/fonts/dmsans.woff2) format("woff2");font-weight:100 1000}
@page{size:A4;margin:0}
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:210mm;height:297mm}
'''

# ───────────── versiones clara y oscura (verde y dorado) ─────────────
CSS = FONTS + '''
body{font-family:"Cormorant",Georgia,serif;-webkit-print-color-adjust:exact;print-color-adjust:exact;background:var(--bg)}
.sheet{position:relative;width:210mm;height:297mm;padding:9mm 13mm 8mm;display:flex;flex-direction:column}
.sheet::before{content:"";position:absolute;inset:6mm;border:.35mm solid var(--gold);pointer-events:none}
.sheet::after{content:"";position:absolute;inset:7.6mm;border:.2mm solid var(--gold);pointer-events:none}
header{text-align:center;padding-top:3mm}
header img{width:25mm;height:25mm;display:block;margin:0 auto 1mm}
header .t{font:600 7.4pt "DM Sans",sans-serif;letter-spacing:.32em;text-transform:uppercase;color:var(--gold)}
header h1{font:italic 500 25pt/1.1 "Cormorant",serif;color:var(--title);margin-top:2mm}
.cols{display:grid;grid-template-columns:1fr 1fr;gap:0 14mm;margin-top:5mm;flex:1;padding:0 4mm}
h2{font:italic 600 15.5pt/1 "Cormorant",serif;letter-spacing:.04em;color:var(--gold);margin:5mm 0 1.8mm;text-transform:uppercase}
h2:first-child{margin-top:0}
ul{list-style:none}
li{display:flex;align-items:baseline;gap:2mm;font-size:13.4pt;line-height:1.55;font-weight:500;color:var(--text)}
li i{flex:1;border-bottom:.25mm dotted var(--dots);translate:0 -1mm;min-width:3mm}
li b{font-weight:700;color:var(--price);white-space:nowrap}
.blank{display:inline-block;width:15mm;border-bottom:.3mm solid var(--price);height:1em;vertical-align:baseline}
footer{text-align:center;padding:0 6mm 2mm;color:var(--text)}
footer .n{font:italic 500 11pt "Cormorant",serif;color:var(--gold)}
footer .p{font:500 7.6pt "DM Sans",sans-serif;letter-spacing:.06em;margin-top:1.6mm;opacity:.9}
'''
THEMES = {
 'oscura': ('--bg:#0e3b23;--gold:#e6cd8f;--title:#f3e6c0;--text:#f4ecda;--price:#e6cd8f;--dots:rgba(230,205,143,.5)', 'lista-precios-AURA-oscura'),
 'clara': ('--bg:#fffaf0;--gold:#9a7a35;--title:#0d4326;--text:#2a1a0e;--price:#0d4326;--dots:rgba(138,108,46,.6)', 'lista-precios-AURA-clara'),
}


def html(vars_):
    return (f'<!doctype html><html lang="es"><head><meta charset="utf-8"><title>Lista de precios · AURA</title><style>:root{{{vars_}}}{CSS}</style></head><body>'
            f'<div class="sheet"><header><img src="logo.png" alt=""><div class="t">Organic Salon &amp; Estética Unisex</div><h1>Lista de precios</h1></header>'
            f'<div class="cols"><div>{col(COL1)}</div><div>{col(COL2)}</div></div>'
            f'<footer><div class="n">*Al criterio del estilista</div><div class="p">{CONTACT}</div></footer></div></body></html>')


# ───────────── versión «como su papel» (blanco, franja menta, flores de loto) ─────────────
LOTUS = ('<path d="M12 21c-4.2-2-6.4-6-6.4-10.4 3.2 1 5.4 3.2 6.4 6.4 1-3.2 3.2-5.4 6.4-6.4 0 4.4-2.2 8.4-6.4 10.4Z"/>'
         '<path d="M12 17c-1.2-4.4 0-8.6 0-12 1.2 3.4 1.2 7.6 0 12Z"/><path d="M12 21c-5 0-8-1.8-9-4 3 0 5.6.4 9 4Z"/><path d="M12 21c5 0 8-1.8 9-4-3 0-5.6.4-9 4Z"/>')


def orn(h_mm, color='#bcd8cc'):
    return (f'<svg class="orn" width="100%" height="{h_mm}mm" aria-hidden="true"><defs><pattern id="lp" width="15mm" height="{h_mm}mm" patternUnits="userSpaceOnUse">'
            f'<svg x="1mm" y="{(h_mm - 13) / 2}mm" width="13mm" height="13mm" viewBox="0 0 24 24" fill="none" stroke="{color}" stroke-width="1.1" stroke-linecap="round" stroke-linejoin="round">{LOTUS}</svg>'
            f'</pattern></defs><rect width="100%" height="100%" fill="url(#lp)"/></svg>')


CSS_PAPEL = FONTS + '''
html,body{background:#fff}
body{font-family:"DM Sans",sans-serif;color:#2b2b2b;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.sheet{position:relative;width:210mm;height:297mm;display:flex;flex-direction:column;overflow:hidden}
.orn{display:block;flex:none}
.band{background:#d3e8df;flex:none}
.band.top{height:27mm;display:grid;place-items:center}
.band.top h1{font:500 30pt/1 "Cormorant",serif;color:#4a5a54;letter-spacing:.01em}
.cols{display:grid;grid-template-columns:1fr 1fr;gap:0 16mm;padding:8mm 18mm 0;flex:1}
h2{font:700 10.4pt/1 "DM Sans",sans-serif;letter-spacing:.1em;text-transform:uppercase;color:#2b2b2b;padding-bottom:1.6mm;border-bottom:.3mm solid #4d4d4d;margin:5.4mm 0 2mm}
.cols>div>h2:first-child{margin-top:0}
ul{list-style:none}
li{display:flex;justify-content:space-between;gap:4mm;font-size:10.4pt;line-height:1.6;font-weight:400}
li b{font-weight:500;white-space:nowrap}
.blank{display:inline-block;width:14mm;border-bottom:.3mm solid #2b2b2b;height:1em}
.note{font:italic 500 11pt "Cormorant",serif;color:#4a5a54;text-align:center;padding:2mm 18mm 0}
.contact{text-align:center;font:400 7.6pt "DM Sans",sans-serif;letter-spacing:.05em;color:#4d4d4d;padding:1.2mm 18mm 0}
.emblem{display:grid;place-items:center;margin-top:2mm;height:17mm}
.emblem svg{width:17mm;height:17mm}
.band.bottom{height:30mm;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:1mm}
.aura{font:500 60pt/.9 "Cormorant",serif;letter-spacing:.03em;color:#7fae9c}
.sub{font:500 8.4pt "DM Sans",sans-serif;letter-spacing:.14em;color:#4a5a54}
'''


def html_papel():
    emblem = f'<svg viewBox="0 0 24 24" fill="none" stroke="#7fae9c" stroke-width=".8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{LOTUS}</svg>'
    return (f'<!doctype html><html lang="es"><head><meta charset="utf-8"><title>Lista de precios · AURA</title><style>{CSS_PAPEL}</style></head><body><div class="sheet">'
            f'{orn(14)}<div class="band top"><h1>Lista de precios</h1></div>'
            f'<div class="cols"><div>{col(COL1, False)}</div><div>{col(COL2, False)}</div></div>'
            f'<div class="note">*Al criterio del estilista</div><div class="contact">{CONTACT}</div>'
            f'<div class="emblem">{emblem}</div><div class="band bottom"><div class="aura">AURA</div><div class="sub">Organic Salon &amp; Estética Unisex</div></div>{orn(14)}</div></body></html>')


if __name__ == '__main__':
    OUT.mkdir(exist_ok=True)
    jobs = [('lista-precios-AURA-papel', html_papel())] + [(name, html(v)) for k, (v, name) in THEMES.items()]
    for name, content in jobs:
        h = OUT / f'{name}.html'
        h.write_text(content, encoding='utf8')
        subprocess.run([EDGE, '--headless', '--disable-gpu', '--no-pdf-header-footer', f'--print-to-pdf={OUT / (name + ".pdf")}', h.as_uri()], check=True, capture_output=True)
        subprocess.run([EDGE, '--headless', '--disable-gpu', '--hide-scrollbars', '--window-size=794,1123', f'--screenshot={OUT / (name + ".png")}', h.as_uri()], check=True, capture_output=True)
        print('ok', name)
