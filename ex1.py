def cadastrar_cliente(nome, email):

    if not nome:
        raise ValueError("Nome obrigatório")
    else:
        print('Nome válido!')

    if "@" not in email:
        raise ValueError("Email inválido")
    else:
        print("E-mail válido!")

    return True

cadastrar_cliente('', 'joao@gmail.com')