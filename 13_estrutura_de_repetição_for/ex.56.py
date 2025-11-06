somaidade = 0
mediaidade = 0
maioridadehomem = 0
maioridade = 0
nomevelho = ''
totmulher20 = 0
sexo = ''

for pessoas in range (1, 5):
    print(f'----- {pessoas}º PESSOA -----')
    nome = input(str('Nome: ')).strip()
    idade = int(input('Idade: '))
    sexo = input(str('Sexo [M/F]: ')).strip()
    somaidade += idade
    if pessoas == 1 and sexo in 'MmFf':
        maioridade = idade
        nomevelho = nome
    if sexo in 'MmFf' and idade > maioridade:
        maioridade = idade
        nomevelho = nome
        if sexo in 'Ff':
            sexodapessoa = 'mulher'
        else:
            sexodapessoa = 'homem'

    if sexo in 'Ff' and idade < 20:
        totmulher20 += 1


mediaidade = somaidade / 4
print(f'A média de idade do grupo é {mediaidade} anos')
print(f'A pessoa mais velha é {sexodapessoa}, tem {maioridade} anos e se chama {nomevelho}')
print(f'Ao todo são {totmulher20} mulheres com menos de 20 anos')
