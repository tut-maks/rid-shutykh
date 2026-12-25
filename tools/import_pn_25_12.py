"""25.12.2026: Михайло Захарович (формулювання «Є припущення»), Остап Опанасович Гакало в «Історії роду»."""
import json
P='seed/import/manifest.json'
m=json.load(open(P))
have={i.get('key') for i in m}
def add(it):
    if it['key'] not in have: m.append(it); have.add(it['key'])
add({'key':'pn2512-mykhailo_zpr','kind':'personpatch','person':'mykhailo_zpr','replace':[[
 "«Пам'ять народу»: «Приходько Михаил Захарович», рядовий",
 "Є припущення, що це «Приходько Михаил Захарович» з «Пам'яті народу», на підставі імені, по батькові, року й села: рядовий"]]})
h=[i for i in m if i['kind']=='text' and i.get('id')=='history'][-1]
md=h['value']['md']
A="— брат Гиви (на підставі по батькові й того самого військкомату)."
assert md.count(A)==1
if 'Остап Опанасович' not in md:
    md=md.replace(A, A+" Є припущення: родич — Остап Опанасович Гакало (1883, Степанівка Тепликського р-ну), вантажник Мурманського торгового порту, розстріляний 18.06.1938 і реабілітований 1955 р. («Открытый список»), на підставі рідкісного прізвища й сусіднього села Степанівки.")
    add({'key':'text-history-pn2512','kind':'text','id':'history','value':{**h['value'],'md':md}})
json.dump(m,open(P,'w'),ensure_ascii=False,indent=1)
print('ok')
