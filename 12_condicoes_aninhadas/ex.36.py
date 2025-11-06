casa = float(input('Qual valor da casa nova? R$'))
salario = float(input('Qual valor do seu salário? R$'))
anos = float(input('Quanto tempo irá demorar para pagar a casa em anos? '))
prestaçao = casa / (anos * 12)

if prestaçao <= salario * 0.3:
    print(f'Cada prestação mensal será no valor de R$ {prestaçao:.2f} .')
    print('Empréstimo concedido com sucesso.!')
else:
    print(f'Para pagar uma casa de R${casa} em {anos} anos, a prestação será de R${prestaçao:.2f}')
    print('Lamento, o empréstimo foi negado devido ao seu rendimento mensal!')
