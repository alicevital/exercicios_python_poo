'''Verifique o valor inicial do atributo ativo para a instância
restaurante_praca e exiba uma mensagem informando se o restaurante está ativo ou inativo.'''

class Restaurante:
    nome = ''
    categoria = ''
    ativo = True

restaurante_praca = Restaurante()
restaurante_praca.nome = 'Restaurante Praça'
restaurante_praca.categoria = 'Italiana'

ativo_ou_inativo = restaurante_praca.ativo

if ativo_ou_inativo == True:
    print(f"O restaurante {restaurante_praca.nome} está ativo!")
else:
    print(f"O restaurante {restaurante_praca.nome} está inativo!")