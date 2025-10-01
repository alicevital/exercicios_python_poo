'''Acesse o valor do atributo nome da instância restaurante_praca da classe Restaurante.'''
class Restaurante:
    nome = ''
    categoria = ''
    ativo = False

restaurante_praca = Restaurante()
restaurante_praca.nome = 'Restaurante Praça'
restaurante_praca.categoria = 'Italiana'

print(restaurante_praca.nome)

nome_do_restaurante = restaurante_praca.nome

print(nome_do_restaurante)