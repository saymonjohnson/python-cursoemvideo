sal = float(input('Quanto você recebe de salário em R$? '))
if sal > 1250:
    print(f'A partir de hoje seu salário será de \033[4;42mR${sal*1.10:.2f}\033[m com o reajuste.')
else:
    print(f'A partir de hoje seu salário será de \033[4;42mR${sal*1.15:.2f}\033[m com o reajuste.')