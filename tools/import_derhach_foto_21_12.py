# Фото Дергачових і Грищенків (надіслала родина Олені, передав Максим 21.12.2026) + нові картки
# Семена Матвійовича й Марії Володимирівни Дергачових (батьки Валентина Семеновича).
# Оригінали — без перекодування (байт у байт, як отримано); мініатюри 420 px.
# Кольоризовані версії (Gemini) — окремим кроком, якщо обличчя не змінені: файли /home/claude/work/photos/gemini/<n>.jpg
import json, os, shutil
from PIL import Image
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
O = '/home/claude/work/photos/orig/'; G = '/home/claude/work/photos/gemini/'
MAN = R + 'seed/import/manifest.json'
m = json.load(open(MAN)); have = {i.get('key') for i in m}; new = []
def add(it):
    if it['key'] not in have: new.append(it); have.add(it['key'])

FAM = ['derhach']
SRC = 'за словами родини (повідомлення Олені, передав Максим 21.12.2026)'
add({'key': 'dph-p-semen_der', 'kind': 'person', 'id': 'semen_der', 'data': {
    'n': 'Семен', 'pt': 'Матвійович', 's': 'Дергачов', 'sex': 'm', 'fam': FAM,
    'note': 'Прадід [[p:olena|Олени]] по батькові — батько [[p:valentyn_d|Валентина Семеновича Дергачова]]. Ім\'я й по батькові — ' + SRC +
            ': «Это твой прадед Дергачев Семён Матвеевич и прабабушка Мария Владимировна». По батькові Валентина — «Семенович» (свідоцтво про шлюб 1979 р.) — збігається. '
            'Років життя й місць поки немає. На родинних фото — з військовими нагородами (на одному — у формі з погонами), тож за віком міг воювати в Другій світовій — перевірити в «Пам\'яті народу».'}})
add({'key': 'dph-p-mariia_der', 'kind': 'person', 'id': 'mariia_vol_der', 'spouseOf': 'semen_der', 'data': {
    'n': 'Марія', 'pt': 'Володимирівна', 's': 'Дергачова', 'sex': 'f', 'fam': FAM,
    'note': 'Прабабуся [[p:olena|Олени]] по батькові — дружина [[p:semen_der|Семена Матвійовича Дергачова]]. ' + SRC +
            '. Є припущення, що вона мати [[p:valentyn_d|Валентина Семеновича]], на підставі того, що родина називає її прабабусею [[p:olena|Олени]]; дівоче прізвище й роки невідомі.'}})
add({'key': 'dph-pp-valentyn', 'kind': 'personpatch', 'person': 'valentyn_d', 'set': {'f': 'semen_der', 'mo': 'mariia_vol_der'},
     'append': 'Батьки — [[p:semen_der|Семен Матвійович]] і [[p:mariia_vol_der|Марія Володимирівна]] Дергачови, ' + SRC + '; по батькові «Семенович» у свідоцтві про шлюб 1979 р. це підтверджує для батька.'})

Q = '«Это твой прадед Дергачев Семён Матвеевич и прабабушка Мария Владимировна. Внизу семья Дергачевых. На фото внизу слева твой папа Руслан.»'
PH = [  # (n, key, persons, caption)
 (1, 'franya-leonid', ['franya', 'leonid_hr', 'mariia_ser'],
  'Підпис родини: «Бабушка Франя и дед Леня, внизу бабушкина сестра Мария». Угорі — [[p:franya|Франка Ігнатівна]] і [[p:leonid_hr|Леонід Талімонович]] Грищенки; на нижньому фото — сестра Франі [[p:mariia_ser|Марія Ігнатівна]] (Тихонова). Фото з родинного архіву, надіслано 21.12.2026.'),
 (2, 'semen-nahorody', ['semen_der'],
  'Родинний архів Дергачових, надіслано 21.12.2026. Підпис родини до фото 2–5 (спільний): ' + Q + ' Є припущення, що тут — Семен Матвійович Дергачов (з нагородами), на підставі цього підпису.'),
 (3, 'semen-mariia', ['semen_der', 'mariia_vol_der'],
  'Родинний архів Дергачових, надіслано 21.12.2026. Підпис родини до фото 2–5 (спільний): ' + Q + ' Є припущення, що тут — Семен Матвійович і Марія Володимирівна Дергачови в літньому віці, на підставі цього підпису.'),
 (4, 'semen-palto', ['semen_der'],
  'Родинний архів Дергачових, надіслано 21.12.2026. Підпис родини до фото 2–5 (спільний): ' + Q + ' Є припущення, що тут — Семен Матвійович Дергачов (у шкіряному пальті й шапці), на підставі цього підпису.'),
 (5, 'simia-derhachovykh', ['semen_der', 'mariia_vol_der', 'ruslan_d'],
  'Родинне фото Дергачових, надіслано 21.12.2026. Підпис родини: ' + Q + ' За словами родини, внизу ліворуч — [[p:ruslan_d|Руслан Валентинович]]. Хто інші — поки не підписано.'),
 (6, 'derhachovy-molodi', ['semen_der', 'mariia_vol_der'],
  'Підпис родини: «Дергачевы в молодости». Чоловік у військовій формі з погонами й медалями, поруч жінка. Є припущення, що це Семен Матвійович і Марія Володимирівна Дергачови, на підставі підпису й того, що фото надіслано разом з їхніми. Надіслано 21.12.2026.'),
]
CW = {1: ' (Gemini обрізав лише верхній портрет; пропорції облич трохи інші — звіряйте з оригіналом)', 5: ' (обличчя дрібні — ШІ міг змінити дрібні деталі, напр. окуляри в чоловіка внизу праворуч; звіряйте з оригіналом)', 6: ' (на оригіналі обличчя бліді — ШІ підсилив риси; звіряйте з оригіналом)'}
for n, k, persons, cap in PH:
    fn = f'dph-{k}.jpg'; tn = f'dph-{k}-t.jpg'
    if not os.path.exists(R + 'seed/import/' + fn):
        shutil.copyfile(O + f'{n}.jpg', R + 'seed/import/' + fn)  # оригінал, як отримано
        t = Image.open(O + f'{n}.jpg').convert('RGB'); t.thumbnail((420, 420)); t.save(R + 'seed/import/' + tn, quality=82)
    for p in persons:
        add({'key': f'dph-{k}-{p}'[:60], 'kind': 'photo', 'person': p, 'file': fn, 'thumb': tn, 'caption': cap})
    g = G + f'{n}.jpg'  # прийнята кольоризована версія
    if os.path.exists(g):
        sfx = 'c2' if n == 6 else 'c'  # №6: перша версія Gemini відхилена (зробив Семена старим) — друга спроба
        gfn = f'dph-{k}-{sfx}.jpg'; gtn = f'dph-{k}-{sfx}-t.jpg'
        if not os.path.exists(R + 'seed/import/' + gfn):
            shutil.copyfile(g, R + 'seed/import/' + gfn)
            t = Image.open(g).convert('RGB'); t.thumbnail((420, 420)); t.save(R + 'seed/import/' + gtn, quality=82)
        for p in persons:
            add({'key': f'dph-{k}-{sfx}-{p}'[:60], 'kind': 'photo', 'person': p, 'file': gfn, 'thumb': gtn,
                 'caption': 'Кольоризовано ШІ (Gemini), 21.12.2026; оригінал — поруч' + (CW.get(n, '') ) + '. ' + cap})

# прибрати відхилену першу кольорову версію №6, якщо її вже імпортовано
for p in ['semen_der', 'mariia_vol_der']:
    add({'key': f'dph-del-molodi-c-{p}', 'kind': 'photodel', 'person': p, 'of': f'dph-derhachovy-molodi-c-{p}'})
m = [x for x in m if not str(x.get('key', '')).startswith('dph-derhachovy-molodi-c-')]
m.extend(new)
json.dump(m, open(MAN, 'w'), ensure_ascii=False, indent=1)
print('додано', len(new))
