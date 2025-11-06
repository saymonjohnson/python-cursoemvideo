a = float(input('Primeiro segmento: '))
b = float(input('Segundo segmento: '))
c = float(input('Terceiro segmento: '))

if a == b == c:
    print('Os segmentos acima PODEM FORMAR um triângulo EQUILÁTERO')

elif a == b or a == c or b == c:
    print('Os segmentos acima PODEM FORMAR um triângulo ISÓSCELES')

elif a + b > c and a + c > b and b + c > a:
    print('Os segmentos acima PODEM FORMAR um triângulo ESCALENO')

else: print('Os valores dados não podem formar um triângulo!')
