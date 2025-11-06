dis = float(input('Qual a distância da viagem em km? '))
if dis <= 200:
    print(f'Sua viagem curta ficou no valor de R${dis*0.50:.2f} .')
else:
    print(f'Sua viagem longa ficou no valor de R${dis*0.45:.2f} .')