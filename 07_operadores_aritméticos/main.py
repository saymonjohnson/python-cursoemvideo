# Ordem aritmetico da operação -> () ,  **  ,  * / // %   ,   + -

cal = 5 + 3 * 2
cal2 = 3 * (5+4) ** 2
#print(cal)
#print(cal2)
#print(10+10)

#print(pow(4,2)) #potencia de 4 elevado a 2, se for cubica substitui o 2 por 3 e por aí vai
#print(81**(1/2)) # raiz quadrada de 81, se for cubica substitui o 2 por 3 e por aí vai


#print('EuAmoaSoso'*10)

#nome = input('Qual seu nome? ')
#print('Prazer em te conhecer {:15}!'.format(nome))
#print('Prazer em te conhecer {:>15}!'.format(nome))
#print('Prazer em te conhecer {:<15}!'.format(nome))
#print('Prazer em te conhecer {:^15}!'.format(nome))
#print('Prazer em te conhecer {:=^15}!'.format(nome))


n1 = int(input('Um valor: '))
n2 = int(input('Outro valor: '))
s = n1 + n2
sub = n1 - n2
m = n1 * n2
d = n1 / n2
di = n1 // n2
e = n1 ** n2
print('A soma é {}, a subtração é {}, o produto é {} e a divisão é {:.2f}'.format(s, sub, m, d), end=' ') # Esse end serve para quebrar a proxima linha e juntar com essa
print('A divisão inteira é {} \n e a exponenciação é {}'.format(di, e))  #e o \n é para ir para proxima linha
