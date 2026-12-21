# Фото Дергачових і Грищенків (21.12.2026, прохання Максима): оригінали обрізано по краю самого знімка (без рамки, килима, стола),
# кольоризоване групове фото (5) прибрано — Gemini неправильно зробив обличчя. Обрізка — лише crop, без поворотів і фільтрів (PIL, quality 95).
# Аватарки Франі й Леоніда були на оригіналі фото 1 — переносимо на обрізаний (кадр обличчя перераховано); Семен і Марія — на кольорових 2 і 3 (не змінюються).
import json, os
from PIL import Image
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
MAN = R + 'seed/import/manifest.json'
# рамка обрізки в пікселях оригіналу 960×1280 (як отримано)
B = {'franya-leonid': (0, 200, 960, 1280), 'semen-nahorody': (150, 95, 905, 1218), 'semen-mariia': (0, 300, 960, 1083),
     'semen-palto': (200, 342, 730, 1168), 'simia-derhachovykh': (28, 503, 938, 1235), 'derhachovy-molodi': (233, 488, 657, 1150)}
PERS = {'franya-leonid': ['franya', 'leonid_hr', 'mariia_ser'], 'semen-nahorody': ['semen_der'], 'semen-mariia': ['semen_der', 'mariia_vol_der'],
        'semen-palto': ['semen_der'], 'simia-derhachovykh': ['semen_der', 'mariia_vol_der', 'ruslan_d'], 'derhachovy-molodi': ['semen_der', 'mariia_vol_der']}
# кадр обличчя на обрізаному фото 1 (960×1080): x, y — лівий верхній кут квадрата (частки ширини/висоти), s — сторона (частка ширини), r — висота/ширина
PC = {'franya': {'x': 0.0, 'y': 0.0756, 's': 0.5, 'r': 1.125}, 'leonid_hr': {'x': 0.5, 'y': 0.0519, 's': 0.5, 'r': 1.125}}
m = json.load(open(MAN)); have = {i.get('key') for i in m}; by_key = {i.get('key'): i for i in m}; new = []
def add(it):
    if it['key'] not in have: new.append(it); have.add(it['key'])
for k, box in B.items():
    fn, tn = f'dph-{k}-o2.jpg', f'dph-{k}-o2-t.jpg'
    if not os.path.exists(R + 'seed/import/' + fn):
        c = Image.open(R + f'seed/import/dph-{k}.jpg').convert('RGB').crop(box)
        c.save(R + 'seed/import/' + fn, quality=95, subsampling=0)
        t = c.copy(); t.thumbnail((420, 420)); t.save(R + 'seed/import/' + tn, quality=82)
    for p in PERS[k]:
        old = by_key.get(f'dph-{k}-{p}'[:60], {})
        cap = 'Обрізано по краю знімка (без рамки й тла), 21.12.2026. ' + str(old.get('caption', ''))
        it = {'key': f'dph-{k}-o2-{p}'[:60], 'kind': 'photo', 'person': p, 'file': fn, 'thumb': tn, 'caption': cap[:500]}
        if k == 'franya-leonid' and p in PC: it['portrait'] = True; it['pc'] = PC[p]
        add(it)
        add({'key': f'dph-del-{k}-{p}'[:60], 'kind': 'photodel', 'person': p, 'of': f'dph-{k}-{p}'[:60]})  # показаний необрізаний — прибрати
# кольоризоване групове фото — прибрати (обличчя зроблені неправильно)
for p in PERS['simia-derhachovykh']:
    add({'key': f'dph-del-simia-c-{p}', 'kind': 'photodel', 'person': p, 'of': f'dph-simia-derhachovykh-c-{p}'[:60]})
IR = 'Жили в Іршанську (Житомирщина) — за словами Максима (21.12.2026), майже напевно.'
for p in ['semen_der', 'mariia_vol_der']:
    add({'key': f'dph-irsh-{p}', 'kind': 'personpatch', 'person': p, 'append': IR})
m.extend(new)
json.dump(m, open(MAN, 'w'), ensure_ascii=False, indent=1)
print('додано', len(new))
