from cadastros import cadastrar_livro, cadastrar_usuario
from consultas import buscar_livro
from emprestimos import emprestar_livro, devolver_livro
from relatorios import mostrar_relatorios


while True:
    print("\nBiblioteca")
    print("1 - Cadastrar livro")
    print("2 - Cadastrar usuário")
    print("3 - Emprestar livro")
    print("4 - Devolver livro")
    print("5 - Buscar livro")
    print("6 - Mostrar relatórios")
    print("0 - Sair")

    opcao = input("Escolha uma opção: ").strip()

    if opcao == "1":
        cadastrar_livro()
    elif opcao == "2":
        cadastrar_usuario()
    elif opcao == "3":
        emprestar_livro()
    elif opcao == "4":
        devolver_livro()
    elif opcao == "5":
        buscar_livro()
    elif opcao == "6":
        mostrar_relatorios()
    elif opcao == "0":
        print("Programa encerrado.")
        break
    else:
        print("Opção inválida.")