"""Render STRUCTURAL_RESULTS.md as the main paper PDF.

Requires the Python 'markdown' package and Google Chrome or Chromium.
Usage: python3 build_paper.py [input.md] [output.pdf] [--marked]
With --marked, text between <!--ADD--> / <!--ADDBLOCK--> markers is highlighted.
"""
import re,shutil,subprocess,sys,tempfile
from pathlib import Path
import markdown

args=[a for a in sys.argv[1:] if not a.startswith('--')]
src=Path(args[0] if args else 'STRUCTURAL_RESULTS.md')
out=Path(args[1] if len(args)>1 else 'shifted_kaprekar_structural_results.pdf').resolve()
marked='--marked' in sys.argv
text=src.read_text()
if marked:
    text=text.replace('<!--ADDBLOCK-->','<div class="addblock" markdown="1">').replace('<!--/ADDBLOCK-->','</div>')
    text=text.replace('<!--ADD-->','<span class="add">').replace('<!--/ADD-->','</span>')
html=markdown.markdown(text,extensions=['tables','md_in_html','fenced_code'])
title=re.search(r'^# (.*)$',src.read_text(),re.M).group(1)
css='''
@page{size:Letter;margin:0.8in 0.85in 0.85in 0.85in;
 @bottom-center{content:counter(page);font-size:8pt;color:#666}}
body{font-family:"DejaVu Serif",serif;font-size:10pt;line-height:1.42;color:#18252e}
h1{font-size:18pt;line-height:1.2;margin:0 0 6pt}
h2{font-size:12.5pt;color:#126b70;margin:16pt 0 5pt;break-after:avoid}
h3{font-size:11pt;margin:12pt 0 4pt;break-after:avoid}
pre,code{font-family:"DejaVu Sans Mono",monospace;font-size:8.6pt}
pre{background:#f5f8f8;padding:5pt 8pt;border-left:2pt solid #c9dcdc;white-space:pre-wrap;break-inside:avoid}
table{border-collapse:collapse;margin:6pt 0 10pt;font-size:8.4pt;break-inside:auto}
th,td{border-bottom:0.5pt solid #b9c9cc;padding:2.5pt 6pt;text-align:left;vertical-align:top}
th{background:#edf5f5}
td{font-family:"DejaVu Sans Mono",monospace;font-size:7.8pt;word-break:break-all}
ol li,ul li{margin-bottom:2pt}
a{color:#126b70;text-decoration:none}
.add{background:#fff3b0}
.addblock{background:#fff8d6;border-left:3pt solid #e0b000;padding:2pt 8pt;margin:6pt 0}
.addblock::before{content:"ADDED IN REVISION - please review";display:block;font:bold 7pt "DejaVu Sans",sans-serif;color:#9a7700;margin-top:3pt}
'''
doc=f'<!doctype html><html><head><meta charset="utf-8"><title>{title}</title><meta name="author" content="Nicholas Perry"><style>{css}</style></head><body>{html}</body></html>'
chrome=next((shutil.which(c) for c in ['google-chrome','chromium','chromium-browser'] if shutil.which(c)),None)
if not chrome: raise SystemExit('Chrome/Chromium not found')
with tempfile.TemporaryDirectory() as d:
    h=Path(d)/'paper.html';h.write_text(doc)
    subprocess.run([chrome,'--headless','--no-sandbox','--disable-gpu','--no-pdf-header-footer',
                    f'--print-to-pdf={out}',h.as_uri()],check=True,capture_output=True)
print(out)
