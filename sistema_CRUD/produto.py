# produto.py

from .conexao import conectar

class Produto:

    def cadastrar(self, nome, quantidade):

        conn = conectar()
        cursor = conn.cursor()
        
        sql = "INSERT INTO produto(nome, quantidade) VALUES(%s,%s)"
        valores = (nome, quantidade)

        cursor.execute(sql, valores)

        conn.commit()
        conn.close()

    def listar(self):

        conn = conectar()
        cursor = conn.cursor()

        cursor.execute("SELECT * FROM produto")

        dados = cursor.fetchall()

        conn.close()

        return dados

    def atualizar(self, id, nome, quantidade):

        conn = conectar()
        cursor = conn.cursor()

        sql = """
        UPDATE produto
        SET nome=%s, quantidade=%s
        WHERE id=%s
        """

        cursor.execute(sql, (nome, quantidade, id))

        conn.commit()
        conn.close()

    def excluir(self, id):

        conn = conectar()
        cursor = conn.cursor()

        cursor.execute(
            "DELETE FROM produto WHERE id=%s",
            (id,)
        )

        conn.commit()
        conn.close()