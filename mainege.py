
s = [int(i) for i in open('26.txt')]

print(sum(s))
s = sorted(s)
a = []
for i in range(len(s)):
    while sum(a) <=99900:
        a.append(s[i])
print(len(a),max(a),sum(a))
    
