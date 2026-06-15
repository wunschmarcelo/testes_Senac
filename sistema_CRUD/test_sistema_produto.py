# test_sistema_produto.py

import pytest
from sistema_CRUD.produto import Produto

def test_fluxo_completo_crud():
    produto = Produto()

    # 1. C - CADASTRAR
    nome_teste = "Notebook Integracao"
    produto.cadastrar(nome_teste, 2)

    # 2. R - LISTAR (Para pegar o ID gerado pelo banco)
    lista = produto.listar()
    id_produto = next((item[0] for item in lista if item[1] == nome_teste), None)

    assert id_produto is not None, "O produto não foi cadastrado no banco de dados."

    # 3. U - ATUALIZAR
    produto.atualizar(id_produto, "Notebook Gamer", 5)

    lista_apos_update = produto.listar()
    assert any(item[0] == id_produto and item[1] == "Notebook Gamer" for item in lista_apos_update)

    # 4. D - EXCLUIR
    produto.excluir(id_produto)

    lista_apos_delete = produto.listar()
    assert not any(item[0] == id_produto for item in lista_apos_delete)