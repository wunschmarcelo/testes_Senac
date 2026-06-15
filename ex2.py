import pymysql

class ClienteDAO:

    def __init__(self):
        self.conexao = pymysql.connect(
            host="localhost",
            user="root",
            password="root",
            database="cadastro_clientes"
        )
        self.cursor = self.conexao.cursor()

    def cadastrar_cliente(self, nome, email):

        if not nome:
            raise ValueError("Nome obrigatório")

        if "@" not in email:
            raise ValueError("Email inválido")

        sql = """
        INSERT INTO clientes(nome, email)
        VALUES(%s, %s)
        """

        self.cursor.execute(sql, (nome, email))
        self.conexao.commit()
        print('Cliente cadastrado com sucesso!')

        return True
    