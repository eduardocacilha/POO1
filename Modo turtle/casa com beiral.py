import turtle
import math

c = turtle.Turtle()
c.speed(0)

x = 100

for i in range(2): # porta
    c.forward(2*x)
    c.left(90)
    c.forward(x)
    c.left(90)
    
c.forward(x/3) # porta
c.left(90)
c.forward(2*x/3)
c.right(90)
c.forward(x/3)
c.right(90)
c.forward(2*x/3)
c.left(90)

c.up() # janela
c.forward(x/4)
c.left(90)
c.forward(x/2)
c.down()
for i in range(4):
    c.forward(x/4)
    c.right(90)
    
c.right(90) # segunda janela
c.up()
c.forward(x/2)
c.down()
for i in range(4):
    c.forward(x/4)
    c.left(90)
    
c.left(90) #telhado
c.up()
c.forward(x/2)
c.right(90)
c.down()
c.forward(x/3 + x/4 + 30)

c.left(142.27)  # ângulo corrigido
lado_telhado = math.sqrt(((2*x + 60)/2)**2 + x**2)
c.forward(lado_telhado)
c.left(75.46)  # 180 - 2*(37.73)
c.forward(lado_telhado)
c.right(37.73)
c.right(180)
c.forward(30)

turtle.done()
    
    
    
    



