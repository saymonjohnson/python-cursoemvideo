linha = ('=-=')
c = 1

print('GERADOR DE PA')
print(linha*20)       # posso usar também print('=-='*20)

fp = int(input('Primeiro termo: '))
r = int(input('Razão da PA: '))

while c < 9:
    print(f'{fp} ->',end=' ')
    fp = fp + r
    c += 1
print('FIM',end='')
