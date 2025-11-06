vel = float(input('Qual a velocidade que o senhor estava? '))
mul = (vel - 80) * 7
if vel > 80.0:
    print(f'O senhor ultrapassou a velocidade permitida da via, então será multado em R${mul:.2f} .')
else:
    print('Ok, pode prosseguir caminho.')
