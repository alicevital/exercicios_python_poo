# biblioteca.py
from livro import Livro

livro_biblioteca = Livro("Python em Ação", "Ana Programadora", 2021)
print(f"Antes de emprestar: Livro disponível? {livro_biblioteca.disponivel}")
livro_biblioteca.emprestar()
print(f"Depois de emprestar: Livro disponível? {livro_biblioteca.disponivel}")

# Lista de livros para verificar disponibilidade
livros = [
    Livro("Aprendendo Python", "John Doe", 2022),
    Livro("Data Science Fundamentals", "Jane Smith", 2020),
    livro_biblioteca  # Incluindo o livro emprestado
]

ano_especifico = 2021
livros_disponiveis_ano = Livro.verificar_disponibilidade(ano_especifico, livros)
print(f"Livros disponíveis em {ano_especifico}: {livros_disponiveis_ano}")