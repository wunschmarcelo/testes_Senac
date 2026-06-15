# main.py

from .produto import Produto

produto = Produto()

while True:

    print("SISTEMA DE ESTOQUE\n")
    print("1 - CADASTRAR")
    print("2 - LISTAR")
    print("3 - EXCLUIR")
    print("4 - ALTERAR")
    print("5 - SAIR")
    op = input("Digite a sua opção: ")

    if op == '1':
        nome = input("Digite o nome do produto: ")
        quantidade = input("Digite a quantidade: ")
        produto.cadastrar(nome, quantidade)
        print("Produto cadastrado com sucesso!")

    elif op == '2':
        print("Produtos cadastrados:")
        for p in produto.listar():
            print(p)

    elif op=='3':
        lista = produto.listar()
        print("\n--- PRODUTOS CADASTRADOS ---")

        for p in lista:
            print(f"ID: {p[0]} | Nome: {p[1]} | Quantidade: {p[2]}")
            id_produto = int(input("\nDigite o ID do produto: "))
            novo_nome = input("Novo nome: ")
            nova_quantidade = int(input("Nova quantidade: "))
            produto.atualizar(
                id_produto,
                novo_nome,
                nova_quantidade
            )

            print("Produto alterado com sucesso!")
    elif op == '4':

            lista = produto.listar()
            print("\n--- PRODUTOS CADASTRADOS ---")
            for p in lista:
                print(f"ID: {p[0]} | Nome: {p[1]} | Quantidade: {p[2]}")
            id_produto = int(input("\nDigite o ID do produto que deseja excluir: "))
            produto.excluir(id_produto)
            print("Produto excluído com sucesso!")

    elif op == '5':
        print("Sistema encerrado.")
        break
    