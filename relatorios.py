from cadastros import livros, usuarios
from emprestimos import emprestimos


def mostrar_relatorios():
    print("\n--- Livros disponíveis ---")
    tem_livro_disponivel = False

    for livro in livros:
        if livro.copias_disponiveis > 0:
            print(f"{livro.titulo} | Cópias disponíveis: {livro.copias_disponiveis}")
            tem_livro_disponivel = True

    if not tem_livro_disponivel:
        print("Nenhum livro disponível.")

    print("\n--- Empréstimos ativos ---")

    for usuario, livro in emprestimos:
        print(f"{livro.titulo} | Usuário: {usuario.nome} ({usuario.identificacao})")

    if not emprestimos:
        print("Nenhum empréstimo ativo.")

    print("\n--- Usuários cadastrados ---")

    for usuario in usuarios:
        print(f"{usuario.identificacao} | {usuario.nome} | {usuario.contato}")

    if not usuarios:
        print("Nenhum usuário cadastrado.")