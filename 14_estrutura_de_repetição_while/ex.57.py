print('Caso deseje parar o programa digite PARE na resposta.')
while True:
    sexo = str(input('Digite o sexo da pessoa: [M/F] ')).upper()
    if sexo == 'M' or sexo == 'F':
        print(f'Sexo {sexo} registrado com sucesso!')
    elif sexo == 'PARE': break
    else:
        print('Sexo inválido, favor registrar um sexo válido.')

'''
sexo = str(input('Informe seu sexo: [M/F] ')).strip().upper()
while sexo not in 'MmFf':
    sexo = str(input('Dados inválidos. Por favor, informe seu sexo: ')).strip().upper()
print(f'Sexo {sexo} registrado com sucesso.') ''' # O que foi feito pelo Guanabara.