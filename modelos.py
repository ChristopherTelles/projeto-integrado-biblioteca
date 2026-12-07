class Livro:
    def __init__(self, titulo, autor, ano, copias_disponiveis):
        self.titulo = titulo
        self.autor = autor
        self.ano = ano
        self.copias_disponiveis = copias_disponiveis


class Usuario:
    def __init__(self, nome, identificacao, contato):
        self.nome = nome
        self.identificacao = identificacao
        self.contato = contato