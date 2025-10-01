'''Verifique se a categoria da instância restaurante_pizza é 'Fast Food'.'''

class Restaurante:
    nome = ''
    categoria = ''
    ativo = True

restaurante_praca = Restaurante()
restaurante_praca.nome = 'Bistrô'
restaurante_praca.categoria = 'Italiana'

restaurante_pizza = Restaurante()
restaurante_pizza.nome = 'Pizza Place'
restaurante_pizza.categoria = 'Fast Food'

if restaurante_pizza.categoria == 'Fast Food':
    print("O restaurante pizza é fast food!")
else:
    print("O restaurante pizza não é fast food!")