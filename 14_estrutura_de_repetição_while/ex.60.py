'''from math import factorial
n = int(input('Digite um número para calcular seu  Fatorial: '))
f = factorial(n)
print(f'O fatorial de {n} é {f}') '''  # Maneira direta de calcular usando biblioteca


n = int(input('Digite um número para calcular seu  Fatorial: '))
c = n
f = 1

print(f'Calculando {n}! = ',end='')
while c > 0:
    print(f'{c}',end=' ')
    print('x ' if c > 1 else ' = ', end='')
    f = f * c # f *= c
    c= c - 1  # c -= 1
print(f)