from modelos import Livro, Usuario


livros = []
usuarios = []


def cadastrar_livro():
    print("\nCadastro de livro")
    titulo = input("Título: ").strip()
    autor = input("Autor: ").strip()

    if not titulo or not autor:
        print("Preencha o título e o autor.")
        return

    try:
        ano = int(input("Ano de publicação: "))
        copias = int(input("Quantidade de cópias: "))
    except ValueError:
        print("Digite números inteiros no ano e na quantidade de cópias.")
        return

    if ano <= 0 or copias < 0:
        print("Digite um ano maior que zero e uma quantidade de zero ou mais cópias.")
        return

    livro = Livro(titulo, autor, ano, copias)
    livros.append(livro)
    print(f"Livro cadastrado: {livro.titulo}")


def cadastrar_usuario():
    print("\nCadastro de usuário")
    nome = input("Nome: ").strip()
    identificacao = input("Número de identificação: ").strip()
    contato = input("Contato: ").strip()

    if not nome or not identificacao or not contato:
        print("Preencha todos os campos.")
        return

    for usuario in usuarios:
        if usuario.identificacao == identificacao:
            print("Já existe um usuário com esse número de identificação.")
            return

    usuario = Usuario(nome, identificacao, contato)
    usuarios.append(usuario)
    print(f"Usuário cadastrado: {usuario.nome}")