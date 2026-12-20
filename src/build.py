import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from parts import PAGES
import p_home, p_pages
from typograf import typograf

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "prototypes")
os.makedirs(OUT, exist_ok=True)
css = open(os.path.join(ROOT, "src", "styles.css"), encoding="utf-8").read() + "\n" + open(os.path.join(ROOT, "src", "ui.css"), encoding="utf-8").read()
js = "<script>" + open(os.path.join(ROOT, "src", "ui.js"), encoding="utf-8").read() + "</script>"

def add_js(html):
    return html.replace("</body>", js + "</body>", 1)

builders = {"index": p_home.home, **p_pages.BUILDERS}
for key, title in PAGES:
    if key not in builders:
        continue
    html = add_js(typograf(builders[key]()).replace("/*CSS*/", css))
    open(os.path.join(OUT, f"{key}.html"), "w", encoding="utf-8").write(html)
    print("ok", key)

# оглавление
items = "".join(f'<a class="card" href="{k}.html"><span class="br">{i:02d}</span><span class="h4">{t}</span><span class="xs">{k}.html</span></a>' for i, (k, t) in enumerate(PAGES, 1))
toc = f'''<!DOCTYPE html><html lang="ru"><head><meta charset="utf-8"><title>Оглавление — Геосервис · прототип</title>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet"><style>{css}</style></head>
<body><div class="container" style="padding:80px 0 120px"><span class="label">Прототип · 1440 / 1200 · монохром</span>
<h1 class="h1 mt-24">ГеоСервис — страницы</h1><p class="t mt-24" style="max-width:640px">Пунктирные метки — вопросы на согласование и блоки, скрытые при запуске. Серые плашки — места под фото и графику.</p>
<div class="g4 idx mt-56">{items}</div></div></body></html>'''
open(os.path.join(OUT, "_contents.html"), "w", encoding="utf-8").write(add_js(typograf(toc)))
print("ok contents")
