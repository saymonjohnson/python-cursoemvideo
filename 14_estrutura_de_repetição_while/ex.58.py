from enum import nonmember
from random import randrange

a = randrange(0, 11)
palpites = 0

print('Sou seu computador...\n'
'Acabei de pensar em um número entre 0 e 10.\n'
'Será que você consegue adivinhar qual foi?')

#print(f'Máquina {a}')  usei para testar os loops #


'''
acertou = False
 while not acertou:
    e = int(input('Qual é seu palpite? '))
    palpites += 1

    if a<e:
        print('Menos... Tente mais uma vez.')
    elif a>e:
        print('Mais... Tente mais uma vez.')
    else:
        acertou = True '''

e = nonmember
while a != e:
    e = int(input('Qual é seu palpite? '))
    palpites += 1
    if a < e:
        print('Menos... Tente mais uma vez.')
    elif a > e:
        print('Mais... Tente mais uma vez.')
    else: continue

if palpites == 1:
    print(f'Acertou com {palpites} tentativa.')
else:
    print(f'Acertou com {palpites} tentativas.')
