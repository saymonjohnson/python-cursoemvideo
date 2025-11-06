print('\033[7;29mOlá mundo\033[m')
a  = 3
b = 6
print(f'Os valores são \033[35;41m {a} \033[m e \033[35;42m {b} \033[m!!!')

cores = {'limpa':'\033[m', 'azul':'\033[34m', 'amarelo':'\033[33m'}
print(f"Olá mundo {cores['amarelo']}{a}{cores['limpa']}")