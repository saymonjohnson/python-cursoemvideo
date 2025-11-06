dados = []

for pessoas in range(1,6):
    peso = float(input(f'Digite o peso da {pessoas}° pessoa: '))
    dados.append(peso)

dados_ordenados= sorted(dados)

print(f'O menor peso lido foi de {dados_ordenados[0]}kg')
print(f'O maior peso lido foi de {(dados_ordenados)[-1]}kg')
