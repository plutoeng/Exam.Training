print('x | y | z | w')
for x in range(2):
    for y in range(2):
        for z in range(2):
            for w in range(2):
                if (x and y and (not z)) or ((not w) and y and z):
                    print(x,y,z,w,sep = ' | ')