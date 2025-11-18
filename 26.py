#1000 50
a = [int(i) for i in open('26_707.txt')]
print(max(a),min(a))
while len(a) > 950:
    a.remove(max(a))

while len(a) > 900:
    a.remove(min(a))

print(max(a),sum(a)/len(a),len(a))