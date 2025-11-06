print('============== LOJAS SAYMONELA ==============')
valor = float(input('Preço das compras: R$'))
opção = float(input('[ 1 ] à vista dinheiro/cheque\n'
                    '[ 2 ] à vista cartão\n'
                    '[ 3 ] 2x no cartão\n'
                    '[ 4 ] 3x ou mais no cartão\n'
                    'Qual é a opção? '))
juros10 = valor * 0.1

if opção == 1:
    print(f' Sua compra de R${valor:.2f} vai custar R${valor*0.9:.2f} no final.')

elif opção == 2:
    print(f' Sua compra de R${valor:.2f} vai custar R${valor:.2f} no final.')

elif opção == 3:
    print(f'Sua compra será parcelada em 2x de R${(valor+juros10)/10:.2f} COM JUROS.')
    print(f' Sua compra de R${valor:.2f} vai custar R${valor*1.1:.2f} no final.')

elif opção == 4:
    vezes = int(input('Quantas parcelas serão?' ))
    print(f'Sua compra será parcelada em {vezes}x de R${(valor*1.2/(vezes)):.2f} COM JUROS.')
    print(f' Sua compra de R${valor:.2f} vai custar R${valor*1.2:.2f} no final.')

else: print('Esta alternativa não é válida, tente novamente com outra opção válida.')
