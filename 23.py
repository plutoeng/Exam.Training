def f(x,end):
    if x < end or x == 28: return 0
    elif x == end: return 1
    return f(x-3,end) + f(x//3,end) + f(x//2,end)

print(f(46,20) * f(20,3))