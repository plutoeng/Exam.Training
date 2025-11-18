a = [int(i) for i in open('17_23949.txt')]

def f1(n):
    return str(n)[0] == str(n)[-1]

def f2(n):
    return len(str(n)) == 5 and str(n)[1] == '7'

cnt = 0
maxi = []
for i in range(len(a)-2):
    if (f1(a[i]) + f1(a[i+1]) + f1(a[i+2]) == 1) and (f2(a[i]) + f2(a[i+1]) + f2(a[i+2]) == 2):
        cnt += 1
        maxi.append(max(a[i],a[i+1],a[i+2]))
print(cnt,sum(maxi))


# #################################

a = [int(i) for i in open('17_21595.txt')]

kol = len([i for i in a if len(str(abs(i))) == 4 and abs(i)%10 == 3])
kol2 = kol**2

def maxi(a,b,c):
    ab = []
    ab.append(a)
    ab.append(b)
    ab.append(c)
    pr = []
    for i in ab:
        if i != min(ab):
            pr.append(i)
    return sum(pr)

abd = []
for i in range(len(a)-2):
    if maxi(a[i],a[i+1],a[i+2]) > kol2:
        abd.append(a[i]+a[i+1]+a[i+2])

print(len(abd),abs(max(abd)))