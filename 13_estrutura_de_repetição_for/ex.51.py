t = int(input('Qual é o primeiro termo dessa PA? '))
r = int(input('Qual é a razão dessa PA? '))

for c in range(0, 10):
    print(t, end=' - ')
    t += r
