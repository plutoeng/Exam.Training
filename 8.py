from itertools import product

s = product('АСТЕК',repeat=8)
k = 1
a = []
for i in s:
    k += 1
    stro = ''
    stro += ''.join(list(i))
    if stro == 'АТТЕСТАТ':
        a.append(k)
    if len(a) != 0:
        if 'ТЕСАК' in stro and ('ТТ' not in stro or 'ЕЕ' not in stro or 'СС' not in stro or 'АА' not in stro or 'КК' not in stro):
            a.append(k)
print(max(a)-min(a))