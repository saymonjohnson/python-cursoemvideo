qkmp = float(input('Qual foi a quantidade de km percorridos com o seu carro alugado? '))
qda = float(input('Qual foi a quantidade de dias que o carro foi alugado? '))
pkm = qkmp * 0.15
pda = qda * 60
total = pkm + pda
print(f'Com base nas informações dadas, o valor cobrado pelos km percorridos será de R${pkm:.2f}, e de dias alugados será cobrado R${pda:.2f}. Totalizando um total de R${total:.2f} ')