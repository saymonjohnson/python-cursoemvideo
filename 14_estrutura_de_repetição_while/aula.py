
''' for c in range(1, 10):   # repetição usando for #
    print(c)
print('FIM') '''


''' c = 1
while c < 10:               # repetição usando while #
    print(c)
    c += 1
print('FIM') '''

'''
for c in range (1, 5):
    n = int(input('Digite um valor: '))
print('FIM') '''

'''n = 1
while n != 0:
    n = int(input('Digite um valor: '))
print('Fim') '''

''' r = 'S'
while r == 'S':
    n = int(input('Digite um valor: '))
    r = str(input('Quer prosseguir? [S/N] ')).upper()
print('FIM') '''


''' r = 'S'
c = 0
soma_idade = 0

idade = 0
while r == 'S':
    idade = int(input('Digite a idade da pessoa: '))
    r = str(input('Pretende colocar a idade de mais uma pessoa? [S/N] ')).upper()
    soma_idade = idade + soma_idade
    c = c + 1
print(f'O número de pessoas que contabilizamos foi {c}, e a média de idade foi {soma_idade/c}')
print(f'idade: {soma_idade}') '''


n = 1
par = impar = 0
while n !=0:
    n = int(input('Digite um valor: '))
    if n != 0:
        if n % 2 == 0:
            par += 1
        else: impar += 1
print(f'Você digitou {par} números pares e {impar} números ímpares!')