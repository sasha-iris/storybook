"""Rebuild the Mammoet Discovery Boards page from the JSON files in this folder.

Run from the figjam folder:  python3 build/build.py
Writes mammoet_discovery_boards.html (published as the artifact) and
'Mammoet Discovery Boards.html' (standalone, images embedded).
"""
import base64, json, os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)

data = json.load(open(os.path.join(HERE, 'base_data.json'), encoding='utf-8'))
data['boards'] = [json.load(open(os.path.join(ROOT, 'boards', b['key'] + '.json'), encoding='utf-8')) for b in data['boards']]
for key, name in [('ind', 'industry.json'), ('pv2', 'personas_v2.json'), ('jr', 'journeys.json'), ('ia', 'ia.json')]:
    data[key] = json.load(open(os.path.join(ROOT, name), encoding='utf-8'))

tpl = open(os.path.join(HERE, 'board_template.html'), encoding='utf-8').read()
page = tpl.replace('__DATA__', json.dumps(data, ensure_ascii=False).replace('</', '<\\/'))
open(os.path.join(ROOT, 'mammoet_discovery_boards.html'), 'w', encoding='utf-8').write(page)

shots = json.load(open(os.path.join(ROOT, 'shots', 'index.json')))
for name, path in shots.items():
    full = os.path.join(ROOT, path)
    if path in page and os.path.exists(full):
        page = page.replace(path, 'data:image/jpeg;base64,' + base64.b64encode(open(full, 'rb').read()).decode())
open(os.path.join(ROOT, 'Mammoet Discovery Boards.html'), 'w', encoding='utf-8').write(
    '<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover"></head><body>' + page + '</body></html>')
print('built')
