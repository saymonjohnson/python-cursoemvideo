from enum import nonmember
import time

linha = ('=-')
opcao = nonmember

primeiro =  int(input('Primeiro valor: '))
segundo = int(input('Segundo valor: '))


while opcao :
    print('[ 1 ] somar')
    print('[ 2 ] multiplicar')
    print('[ 3 ] maior')
    print('[ 4 ] novos números')
    print('[ 5 ] sair do programa')
    opcao = int(input('>>>>> Qual é a sua opção? '))
    if opcao == 1:
        print(f'A soma entre {primeiro} + {segundo} é {primeiro+segundo}')
        print(linha * 40)
        time.sleep(1.5)
    elif opcao == 2:
        print(f'A multiplicação entre {primeiro} * {segundo} é {primeiro*segundo}')
        print(linha * 40)
        time.sleep(1.5)
    elif opcao == 3:
        print(f'Entre {primeiro} e {segundo} o maior valor é {max(primeiro, segundo)}')
        print(linha * 40)
        time.sleep(1.5)
    elif opcao == 4:
        primeiro = int(input('Primeiro valor: '))
        segundo = int(input('Segundo valor: '))
        print(linha * 40)
        time.sleep(1.5)
    elif opcao == 5:
        print('Programa finalizando...')
        print(linha * 40)
        time.sleep(1.5)
        break
    else:
        print('Opção inválida. Tente novamente uma opção válida.')
        print(linha * 40)
        time.sleep(1)