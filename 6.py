from turtle import *

lt(90)
screensize(2000,2000)
tracer(0)
l = 30

down()
for _ in range(1,3):
    fd(3*l)
    rt(90)
    fd(20*l)
    rt(90)

up()
bk(8*l)
rt(90)
fd(9*l)
lt(90)

down()
for _ in range(1,3):
    fd(16*l)
    rt(90)
    fd(8*l)
    rt(90)

up()
for x in range(-20,20):
    for y in range(-20,20):
        setpos(x*l,y*l)
        dot(4,'red')
done()