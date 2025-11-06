import math
x = float(input('Me fale o valor do cateto oposto '))
y = float(input('Me fale o valor do cateto adjacente '))
hip = math.hypot(x, y)
print(f'Dado esses valores, o valor da hipotenusa desse triângulo retângulo é: {hip:.2f}')