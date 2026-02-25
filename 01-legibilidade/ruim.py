def calc(x, lst, f):
    t = 0
    for i in lst:
        t += i['p'] * i['q']
    if f == 1:
        t = t - (t * 0.05)
    elif f == 2:
        t = t - (t * 0.10)
    elif f == 3:
        t = t - (t * 0.20)
    if x > 100:
        t = t - 15
    return t


itens = [{'p': 50, 'q': 2}, {'p': 30, 'q': 1}]
print(calc(150, itens, 2))
