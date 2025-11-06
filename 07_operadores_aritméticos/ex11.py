a = float(input('Fale a altura da sua parede em metros: '))
l = float(input('Fale a largura da sua parede em metros: '))
area = a * l
tinta = area / 2
print('A área da sua parede é de {:.2f} metros ao quadrado e é necessário {:.1f} litros de tinta para pintar sua parede'.format(area, tinta))
