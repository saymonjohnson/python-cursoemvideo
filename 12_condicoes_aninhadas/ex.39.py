AnoDeNascimento = int(input('Digite o seu ano de nascimento: '))
idade = 2025 - AnoDeNascimento
AnosParaAlistamento = 18 - idade
AnoDeAlistamento = AnoDeNascimento + 18

if AnoDeNascimento > 2007:
    print(f'Quem nasceu em {AnoDeNascimento} tem {idade} anos em 2025.')
    print(f'Ainda faltam {AnosParaAlistamento} anos para o alistamento.')
    print(f'Seu alistamento será em {AnoDeAlistamento}.')

elif AnoDeNascimento < 2007:
    print(f'Quem nasceu em {AnoDeNascimento} tem {idade} anos em 2025.')
    print(f'Você já deveria ter se alistado há {abs(AnosParaAlistamento)} anos.')
    print(f'Seu alistamento foi em {AnoDeAlistamento}.')

else: print(f'Quem nasceu em {AnoDeNascimento} tem {idade} anos em 2025.\n' 
            f'Você tem que se alistar IMEDIATAMENTE!')
