from sistema_CRUD.produto import Produto

produto = Produto()


def test_cadastrar_produto():

    nome = "Produto Teste"

    produto.cadastrar(nome, 10)

    lista = produto.listar()

    encontrado = False

    for item in lista:
        if item[1] == nome:
            encontrado = True

    assert encontrado


def test_listar_retorna_lista():

    resultado = produto.listar()

    assert isinstance(resultado, list)


def test_atualizar_produto():

    nome_original = "Produto Atualizar"

    produto.cadastrar(nome_original, 5)

    lista = produto.listar()

    id_produto = None

    for item in lista:
        if item[1] == nome_original:
            id_produto = item[0]

    produto.atualizar(
        id_produto,
        "Produto Atualizado",
        20
    )

    lista = produto.listar()

    atualizado = False

    for item in lista:
        if item[0] == id_produto and item[1] == "Produto Atualizado":
            atualizado = True

    assert atualizado


def test_excluir_produto():

    nome = "Produto Excluir"

    produto.cadastrar(nome, 1)

    lista = produto.listar()

    id_produto = None

    for item in lista:
        if item[1] == nome:
            id_produto = item[0]

    produto.excluir(id_produto)

    lista = produto.listar()

    existe = False

    for item in lista:
        if item[0] == id_produto:
            existe = True

    assert existe is False