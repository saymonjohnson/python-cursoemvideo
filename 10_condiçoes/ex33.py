num1 = float(input('Me fale um número: '))
num2 = float(input('Me fale outro número: '))
num3 = float(input('Eu juro que é o último número: '))
lista = [num1, num2, num3]
list.sort(lista)
#print(f'O maior número é {lista[2]} e o menor número é {lista[0]}')

cores = {'limpa':'\033[m', 'pretofundobranco':'\033[7;40m', 'roxofundoazul':'\033[35;46m', 'verdefundovermelho':'\033[32;41m'}
print(f'O menor numero é {cores['pretofundobranco']}{lista[0]}{cores['limpa']}, o número do meio é {cores['roxofundoazul']}{lista[1]}{cores['limpa']} e o maior número é {cores['verdefundovermelho']}{lista[2]}{cores['limpa']}')
