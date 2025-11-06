from datetime import date
anoatual = date.today().year
nasc = int(input('Digite o seu ano de nascimento: '))
idade = anoatual - nasc

if 7 <= idade <= 8:
    print(f'O atleta tem {idade} anos.\n'
          f'Classificação: Pré-Mirim')

elif idade == 9 or idade == 10:
    print(f'O atleta tem {idade} anos.\n'
          f'Classificação: Mirim')

elif 11 <= idade <= 12:
    print(f'O atleta tem {idade} anos.\n'
          f'Classificação: Petiz')

elif idade == 13 or idade == 14:
    print(f'O atleta tem {idade} anos.\n'
          f'Classificação: Infantil')

elif 15 <= idade <= 16:
    print(f'O atleta tem {idade} anos.\n'
          f'Classificação: Juvenil')

elif 17 <= idade <= 19:
    print(f'O atleta tem {idade} anos.\n'
          f'Classificação: Júnior')

elif idade >= 20:
    print(f'O atleta tem {idade} anos.\n'
          f'Classificação: Sênior')

elif idade >= 25:
    print(f'O atleta tem {idade} anos.\n'
          f'Classificação: Master')

else: print('Infelizmente não há categoria para esta idade!')