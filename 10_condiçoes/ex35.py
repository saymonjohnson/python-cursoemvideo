r1 = float(input('Diga o valor da primeira reta: '))
r2 = float(input('Diga o valor da segunda reta: '))
r3 = float(input('Diga o valor da terceira reta: '))
lista = [r1, r2, r3]
list.sort(lista)
if lista[0] + lista[1] >= lista[2]:
    print('\033[32mCom esses valores é possivel formar um triângulo!')
else:
    print('\033[31mCom esses valores não é possível formar um triângulo!')
