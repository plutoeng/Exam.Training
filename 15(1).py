def f(x):
    p = 25 <= x <= 64
    q = 40 <= x<=115
    a = a1 <= x <= a2
    return (p) <= (((q) and (not(a)))<=(not(p)))

res = []
d = [y for x in (25,40,64,115) for y in (x,x+0.1,x-0.1)]
for a1 in d:
    for a2 in d:
        if a2 >= a1 and all(f(x) == 1 for x in d):
            res += [a2 - a1]

print(round(min(res)))

############################### m&n поразрядная конъюнкция

def f(x,A):
    return ((x & 52 != 0) and (x & 48 == 0)) <= (not (x & A == 0))

print(min([A for A in range(0,1000) if all(f(x,A) == 1 for x in range(0,2000))]))

##################################

def f(x,y,A):
    return (x <= 19) or (y < 2*x + A - 50) or (y > 17)

print(min([A for A in range(0,200) if all(f(x,y,A) == 1 for x in range(0,400) for y in range(0,400))]))

##################################

for x in range(-10000,10000):
    P = x in [2,4,6,8,10,12,1,4,16,18,20]
    Q = x in [3,6,9,12,15,18,21,24,27,30]
    A = 1 #если нужно найти наибольшее А (наименьшее - А = 0)
    f_usl = 1 #если истинно
    f = (A <= P) and ((not Q) <= (not A))
    if f == f_usl:#если просят наибольшее А(если наименьшее f != f_usl)
        print(x) #если вопрос: сколько элементов, то пишем число ответов (в данном случае 3)


############################ ГДЕ ДЕЛ И Т.Д.
def deli(n,m):
    return n%m==0

def sumbol(s,d):
    return s+d>0

def f(x,a):
    return (x+a>=160) or (deli(x,7) <= (not(sumbol(x,-17))))

res = []
for a in range(-1000,10000):
    if all(f(x,a) for x in range(-1203,1291)):
        res.append(a)
print(min(res))