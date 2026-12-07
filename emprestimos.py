from cadastros import livros, usuarios


emprestimos = []


def emprestar_livro():
    print("\nEmpréstimo de livro")

    if not usuarios or not livros:
        print("Cadastre pelo menos um usuário e um livro primeiro.")
        return

    identificacao = input("Número de identificação do usuário: ").strip()

    for usuario in usuarios:
        if usuario.identificacao == identificacao:
            break
    else:
        print("Usuário não encontrado.")
        return

    print("\nLivros cadastrados")
    for numero, livro in enumerate(livros, start=1):
        print(f"{numero} - {livro.titulo} ({livro.copias_disponiveis} disponíveis)")

    try:
        numero = int(input("Escolha o número do livro: "))
    except ValueError:
        print("Digite um número inteiro.")
        return

    if numero < 1 or numero > len(livros):
        print("Livro não encontrado.")
        return

    livro = livros[numero - 1]

    if livro.copias_disponiveis == 0:
        print("Não há cópias disponíveis para empréstimo.")
        return

    livro.copias_disponiveis -= 1

    # Guarda quem pegou o livro para usar na devolução.
    emprestimos.append((usuario, livro))
    print(f"Empréstimo confirmado: {livro.titulo} para {usuario.nome}.")
    print(f"Cópias disponíveis: {livro.copias_disponiveis}")


def devolver_livro():
    print("\nDevolução de livro")
    identificacao = input("Número de identificação do usuário: ").strip()

    emprestimos_do_usuario = []
    for usuario, livro in emprestimos:
        if usuario.identificacao == identificacao:
            emprestimos_do_usuario.append((usuario, livro))

    if not emprestimos_do_usuario:
        print("Nenhum empréstimo encontrado para esse usuário.")
        return

    print("\nLivros emprestados")
    for numero, (usuario, livro) in enumerate(emprestimos_do_usuario, start=1):
        print(f"{numero} - {livro.titulo}")

    try:
        numero = int(input("Escolha o número do livro para devolver: "))
    except ValueError:
        print("Digite um número inteiro.")
        return

    if numero < 1 or numero > len(emprestimos_do_usuario):
        print("Livro não encontrado na lista de empréstimos.")
        return

    emprestimo = emprestimos_do_usuario[numero - 1]
    usuario, livro = emprestimo

    # Encerra o empréstimo e devolve uma cópia ao estoque.
    emprestimos.remove(emprestimo)
    livro.copias_disponiveis += 1

    print(f"Devolução confirmada: {livro.titulo}.")
    print(f"Cópias disponíveis: {livro.copias_disponiveis}")