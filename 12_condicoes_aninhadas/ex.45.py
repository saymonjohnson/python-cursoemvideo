import time
import random

opcoes = ('Pedra', 'Papel', 'Tesoura')

print('Suas opções:\n'
      '[ 0 ] PEDRA\n'
      '[ 1 ] PAPEL\n'
      '[ 2 ] TESOURA\n')
try:
    pessoa = int(input('Qual é a sua jogada? '))
except ValueError:
    print('JOGADA INVÁLIDA')
    exit()  # encerra o programa

maquina = random.randint(0, 2)

if pessoa not in (0, 1, 2) or pessoa == (str):
    print('JOGADA INVALIDA')

else:
    print('JO')
    time.sleep(1.5)
    print('KEN')
    time.sleep(1.5)
    print('PO!!!')
    time.sleep(1.5)
    print('-=' * 15)


    print(f'Computador jogou {opcoes[maquina]}')
    print(f'Jogador jogou {opcoes[pessoa]}')
    print('-=' * 15)

if maquina == 0: #computador jogou Pedra
    if pessoa == 0:
        print('EMPATE')
    elif pessoa == 1:
        print('JOGADOR VENCE')
    elif pessoa == 2:
        print('COMPUTADOR VENCE')

elif maquina == 1: #computador jogou Papel
    if pessoa == 0:
        print('MAQUINA VENCE')
    elif pessoa == 1:
        print('EMPATE')
    elif pessoa == 2:
        print('JOGADOR VENCE')

elif maquina == 2: #computador jogou Tesoura
    if pessoa == 0:
        print('JOGADOR VENCE')
    elif pessoa == 1:
        print('COMPUTADOR VENCE')
    elif pessoa == 2:
        print('EMPATE')
