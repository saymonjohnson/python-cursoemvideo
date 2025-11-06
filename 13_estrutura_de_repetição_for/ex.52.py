n = int(input('Digite um número inteiro: '))

t = 0

for c in range(1, n + 1):
    if n % c == 0:
        print('\033[32m', end=' ')
        t += 1
    else:
        print('\033[31m', end=' ')
    print(c, end=' ')

print(f'\n \033[0mO número {n} foi divisível por {t} vezes.')