from cadastros import livros


def buscar_livro():
    print("\nBusca de livros")
    termo = input("Digite o título, o autor ou o ano: ").strip().lower()

    if not termo:
        print("Digite algo para buscar.")
        return

    encontrou = False

    for livro in livros:
        # Título e autor aceitam busca parcial. O ano deve ser exato.
        if (
            termo in livro.titulo.lower()
            or termo in livro.autor.lower()
            or termo == str(livro.ano)
        ):
            print(
                f"{livro.titulo} | {livro.autor} | {livro.ano} | "
                f"Cópias disponíveis: {livro.copias_disponiveis}"
            )
            encontrou = True

    if not encontrou:
        print("Nenhum livro encontrado.")