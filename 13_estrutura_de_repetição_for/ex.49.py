n = int(input('Qual é o número que você quer fazer uma tabuada? '))

print('A tabuada desse número:')
for c in range(1, 11):
    print(f'{n} x {c} = {n*c}')
