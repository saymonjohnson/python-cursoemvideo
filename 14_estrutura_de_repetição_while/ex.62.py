c = 1
total = 0
amais = 10

print('GERADOR DE PA')
print('=-='*20)

fp = int(input('Primeiro termo: '))
r = int(input('Razão da PA: '))

while amais != 0:
    total += amais
    while c < total:
        print(f'{fp} ->',end=' ')
        fp += r
        c += 1
    print('PAUSA')
    amais = int(input('Quantos termos você quer mostrar a mais? '))
print(f'Progressão finalizada com {total} termos mostrados.')
