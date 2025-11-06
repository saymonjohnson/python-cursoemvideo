nota1 = float(input('Digite sua primeira nota: '))
nota2 = float(input('Digite sua primeira nota: '))
media = (nota1 + nota2) / 2

print(f'Tirando {nota1} e {nota2}, a média do aluno é {media:.2f}')

if media >= 6:
    print('O aluno está APROVADO!')

elif 3 < media < 6:  # pode usar também: elif media >= 3 and media < 6: #
    print('O aluno está de RECUPERAÇÃO')

else: print('O aluno foi REPROVADO!!!')