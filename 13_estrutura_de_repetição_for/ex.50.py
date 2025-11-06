s = 0

for c in range(1, 6+1):
    n = int(input(f'Digite o {c} número inteiro: '))
    if n % 2 == 0: # identificar se um número é par em Python, use o operador de módulo
        s += n
print(f'A soma dos números digitados pares é: {s}')


