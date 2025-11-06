import math
grau = float(input('Me fale o ângulo: '))
sen = math.sin(math.radians(grau))
cos = math.cos(math.radians(grau))
tg = math.tan(math.radians(grau))

print(f'Os valores do seno, cosseno e tangente desse ângulo são respectivamente: {sen:.2f}, {cos:.2f} e {tg:.2f}')