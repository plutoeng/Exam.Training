count = 0

for line in open('99.txt'):
    a = [int(i) for i in line.split()]
    p = [i for i in a if a.count(i) == 2]
    np = [i for i in a if a.count(i) == 1]
    a.sort()
    if len(p) == 4 and len(np) == 3:
        count += 1
print(count)


