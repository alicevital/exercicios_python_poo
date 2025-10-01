'''Altere o valor do atributo nome para 'Bistrô'.'''
class Restaurante:
    nome = ''
    categoria = ''
    ativo = True

restaurante_praca = Restaurante()
restaurante_praca.nome = 'Bistrô'
restaurante_praca.categoria = 'Italiana'

ativo_ou_inativo = restaurante_praca.ativo

if ativo_ou_inativo == True:
    print(f"O restaurante {restaurante_praca.nome} está ativo!")
else:
    print(f"O restaurante {restaurante_praca.nome} está inativo!")