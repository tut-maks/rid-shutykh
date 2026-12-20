# Аватарки (головне фото + кадр обличчя) для людей, у яких є фото, але не було портрета (21.12.2026).
# id фото — з живої бази (photos.id); pc: x, y — лівий верхній кут квадрата (частки ширини / висоти), s — сторона (частка ширини), r — висота/ширина зображення.
import json, os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
A = [
 ('franya', '863cca5b-3117-4826-85a0-8ee1ab97c74a', 0.00, 0.22, 0.50, 1280/960),   # оригінал (у кольоровій версії Gemini змінив пропорції облич)
 ('leonid_hr', 'a30805df-2cc3-4c9b-bde0-92728115eacb', 0.50, 0.20, 0.50, 1280/960),
 ('semen_der', '632e1c93-a400-4857-8b5c-2fd609b471e0', 0.20, 0.04, 0.60, 1152/864),  # кольоровий портрет з нагородами (обличчя збережене)
 ('mariia_vol_der', 'ebd7252a-984c-432b-bcd4-9fc8e1afdb1b', 0.10, 0.06, 0.36, 864/1152),  # кольорове фото Семена й Марії, ліворуч
 ('mykola_lev', 'ddb8d84c-f653-46a8-85a5-dee3956f4538', 0.43, 0.245, 0.24, 1014/740),  # молодший хлопчик попереду (підпис: «з молодшим братом Миколою»)
]
m = json.load(open(R + 'seed/import/manifest.json')); have = {i.get('key') for i in m}; n = 0
for pid, ph, x, y, s, r in A:
    k = 'av2112-' + pid
    if k in have: continue
    m.append({'key': k, 'kind': 'personpatch', 'person': pid, 'set': {'portrait': ph, 'pc': {'id': ph, 'x': x, 'y': y, 's': s, 'r': round(r, 4)}}}); n += 1
json.dump(m, open(R + 'seed/import/manifest.json', 'w'), ensure_ascii=False, indent=1)
print('додано', n)
