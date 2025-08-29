import turtle

c = turtle.Turtle()
c.speed(1)  # velocidade da tartaruga, pode ser 1 a 10 ou 0 (mais rápido)

Lados = int(input("Número de Lados: "))
Comprimento = int(input("Tamanho dos Lados: "))

angulo = 360 / Lados

for i in range(Lados):
    c.forward(Comprimento)
    c.left(angulo)

turtle.done()