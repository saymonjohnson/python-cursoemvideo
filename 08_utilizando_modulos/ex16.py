

#real = float(input('Digite qualquer número real '))
#print(f'O número digitado foi {real} e sua parte inteira é {real:.0f}')

# o correto:
from math import trunc
real = float(input('Digite qualquer número real: '))
print(f'O valor digitado foi {real} e a sua porção inteira é {trunc(real)}')
