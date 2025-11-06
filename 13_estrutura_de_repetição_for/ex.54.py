from datetime import date

atual = date.today().year
totalmaior = 0
totalmenor = 0

for pessoas in range (1, 8):
    nasc = int(input(f'Digite em que ano a {pessoas}° pessoa nasceu? '))
    idade = atual - nasc
    if idade >= 18:
        print('Essa pessoa é maior de idade.')
        totalmaior += 1
    else:
        print('Essa pessoa é menor de idade.')
        totalmenor += 1

print(f'Temos {totalmaior} pessoas maiores de idade e {totalmenor} menores de idade.')