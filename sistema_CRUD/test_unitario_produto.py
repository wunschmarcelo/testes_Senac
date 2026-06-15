# test_unitario_produto.py

from unittest.mock import patch, MagicMock
from sistema_CRUD.produto import Produto

@patch('sistema_CRUD.produto.conectar')
def test_unitario_cadastrar(mock_conectar):
    # Configuração dos mocks (dublês) do MySQL
    mock_conn = MagicMock()
    mock_cursor = MagicMock()
    mock_conectar.return_value = mock_conn
    mock_conn.cursor.return_value = mock_cursor

    produto = Produto()
    
    # Ação
    produto.cadastrar("Monitor", 10)

    # Verificação (Garante que a query correta foi enviada)
    mock_cursor.execute.assert_called_once_with(
        "INSERT INTO produto(nome, quantidade) VALUES(%s,%s)",
        ("Monitor", 10)
    )
    mock_conn.commit.assert_called_once()
    mock_conn.close.assert_called_once()


@patch('sistema_CRUD.produto.conectar')
def test_unitario_listar(mock_conectar):
    # Configuração dos mocks para simular retorno de dados
    mock_conn = MagicMock()
    mock_cursor = MagicMock()
    mock_conectar.return_value = mock_conn
    mock_conn.cursor.return_value = mock_cursor
    
    # Simulando o que o fetchall do MySQL retornaria
    mock_cursor.fetchall.return_value = [(1, "Monitor", 10), (2, "Teclado", 5)]

    produto = Produto()
    resultado = produto.listar()

    # Verificação
    assert isinstance(resultado, list)
    assert len(resultado) == 2
    assert resultado[0][1] == "Monitor"
    mock_cursor.execute.assert_called_once_with("SELECT * FROM produto")
    mock_conn.close.assert_called_once()


@patch('sistema_CRUD.produto.conectar')
def test_unitario_atualizar(mock_conectar):
    mock_conn = MagicMock()
    mock_cursor = MagicMock()
    mock_conectar.return_value = mock_conn
    mock_conn.cursor.return_value = mock_cursor

    produto = Produto()
    produto.atualizar(1, "Monitor Novo", 15)

    # Verificação do UPDATE
    sql_esperado = "\n        UPDATE produto\n        SET nome=%s, quantidade=%s\n        WHERE id=%s\n        "
    mock_cursor.execute.assert_called_once_with(sql_esperado, ("Monitor Novo", 15, 1))
    mock_conn.commit.assert_called_once()


@patch('sistema_CRUD.produto.conectar')
def test_unitario_excluir(mock_conectar):
    mock_conn = MagicMock()
    mock_cursor = MagicMock()
    mock_conectar.return_value = mock_conn
    mock_conn.cursor.return_value = mock_cursor

    produto = Produto()
    produto.excluir(1)

    # Verificação do DELETE
    mock_cursor.execute.assert_called_once_with(
        "DELETE FROM produto WHERE id=%s",
        (1,)
    )
    mock_conn.commit.assert_called_once()