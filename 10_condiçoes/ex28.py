import random
from random import randrange

num = randrange(6)
esc = int(input('Digite um número entre 0 e 5 e vamos ver se você tem sorte: '))
print(f'O número sorteado é {num}')
if esc == num:
    print('Você tem um ótimo faro, jogue na mega-sena')
else:
    print('Aparentemente você está sem sorte, tente novamente')