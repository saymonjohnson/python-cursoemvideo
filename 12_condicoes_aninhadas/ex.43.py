peso = float(input('Qual é seu peso? (Kg) '))
altura = float(input('Qual é a sua altura? (m) '))
IMC =  peso / (altura**2)
print(f'O IMC dessa pessoa é de {IMC:.1f}')

if IMC < 18.5:
    print('Você está abaixo do peso!')

elif 18.5 < IMC <= 25:
    print('Seu peso está normal. PARABÉNS!')

elif 25 < IMC < 30:
    print('Você está acima do peso!')

else: print('Você está OBESO, procure ajuda médica!')