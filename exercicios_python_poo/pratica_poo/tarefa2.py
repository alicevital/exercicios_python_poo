'''Atribua o valor 'Italiana' ao atributo categoria da instância restaurante_praca da classe Restaurante.'''
class Restaurante:
    nome = ''
    categoria = ''
    ativo = False

restaurante_praca = Restaurante()
restaurante_praca.nome = 'Restaurante Praça'
restaurante_praca.categoria = 'Italiana'

print(restaurante_praca.nome)
print(restaurante_praca.categoria)
print(restaurante_praca.ativo)