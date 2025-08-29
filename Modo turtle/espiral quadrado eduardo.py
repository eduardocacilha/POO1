import turtle
import math

c = turtle.Turtle()
c.speed(0)

for tamanho in range(30,3000,1): # range(5) = range(0,5,1) = range (a1,an,r)
    
    c.forward(tamanho)
    c.left(90)
    
    
turtle.done()