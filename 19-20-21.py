def f(s,m):
    if s >= 60: return m%2==0
    if m==0:return 0
    h = [f(s+1,m-1),f(s+2,m-1),f(s*3,m-1)]
    return any(h) if m%2!=0 else all(h)

print('19',[s for s in range(1,60) if f(s,1)])
print('19',[s for s in range(1,60) if not(f(s,1)) and f(s,2)])
print('19',[s for s in range(1,60) if not(f(s,2)) and f(s,4)])