from db import criar_conexao, fechar_conexao
from mysql.connector import Error

def listar_clientes():
    conexao = criar_conexao()
    if not conexao:
        print("Não foi possível conectar ao banco.")
        return

    try:
        cursor = conexao.cursor()
        cursor.execute("SELECT id_cliente, nome, cpf, email, telefone FROM Cliente;")
        registros = cursor.fetchall()

        if not registros:
            print("\nNenhum cliente cadastrado.\n")
        else:
            print("\n--- Lista de Clientes ---")
            for id_cliente, nome, cpf, email, telefone in registros:
                print(f"ID: {id_cliente} | Nome: {nome} | CPF: {cpf} | Email: {email} | Telefone: {telefone}")
            print("-------------------------\n")

    except Error as e:
        print("Erro ao consultar clientes:", e)
    finally:
        cursor.close()
        fechar_conexao(conexao)

def cadastrar_cliente():
    conexao = criar_conexao()
    if not conexao:
        print("Não foi possível conectar ao banco.")
        return
    
    # Entrada de dados do usuário
    print("\n--- Cadastrar Novo Cliente ---")
    nome = input("Nome: ")
    cpf = input("CPF: ")
    email = input("Email: ")
    telefone = input("Telefone: ")
    data_nascimento = input("Data de Nascimento (YYYY-MM-DD): ")

    try:
        cursor = conexao.cursor()
        sql = """
            INSERT INTO Cliente (nome, cpf, email, telefone, data_nascimento)
            VALUES (%s, %s, %s, %s, %s);
        """
        valores = (nome, cpf, email, telefone, data_nascimento)
        cursor.execute(sql, valores)
        conexao.commit()

        print("Cliente cadastrado com sucesso!\n")

    except Error as e:
        print("Erro ao cadastrar cliente:", e)
    finally:
        cursor.close()
        fechar_conexao(conexao)


def atualizar_cliente():
    conexao = criar_conexao()
    if not conexao:
        print("Não foi possível conectar ao banco.")
        return

    try:
        cursor = conexao.cursor()

        # Primeiro, mostrar os clientes existentes
        cursor.execute("SELECT id_cliente, nome FROM Cliente;")
        registros = cursor.fetchall()

        if not registros:
            print("\nNenhum cliente cadastrado para atualizar.\n")
            return

        print("\n--- Clientes cadastrados ---")
        for id_cliente, nome in registros:
            print(f"ID: {id_cliente} | Nome: {nome}")
        print("----------------------------")

        # Escolher qual cliente será atualizado
        id_escolhido = input("Digite o ID do cliente que deseja atualizar: ")

        # Opcional: verificar se esse ID existe
        cursor.execute("SELECT id_cliente, nome, cpf, email, telefone, data_nascimento FROM Cliente WHERE id_cliente = %s", (id_escolhido,))
        cliente = cursor.fetchone()

        if not cliente:
            print("\nCliente não encontrado.\n")
            return

        print("\nDados atuais do cliente:")
        print(f"ID: {cliente[0]}")
        print(f"Nome: {cliente[1]}")
        print(f"CPF: {cliente[2]}")
        print(f"Email: {cliente[3]}")
        print(f"Telefone: {cliente[4]}")
        print(f"Data de nascimento: {cliente[5]}")

        print("\n--- Informe os novos dados (deixe em branco para manter o atual) ---")
        novo_nome = input(f"Novo nome [{cliente[1]}]: ") or cliente[1]
        novo_cpf = input(f"Novo CPF [{cliente[2]}]: ") or cliente[2]
        novo_email = input(f"Novo email [{cliente[3]}]: ") or cliente[3]
        novo_telefone = input(f"Novo telefone [{cliente[4]}]: ") or cliente[4]
        nova_data_nasc = input(f"Nova data de nascimento [{cliente[5]}] (AAAA-MM-DD): ") or cliente[5]

        sql_update = """
            UPDATE Cliente
            SET nome = %s,
                cpf = %s,
                email = %s,
                telefone = %s,
                data_nascimento = %s
            WHERE id_cliente = %s
        """

        valores = (novo_nome, novo_cpf, novo_email, novo_telefone, nova_data_nasc, id_escolhido)
        cursor.execute(sql_update, valores)
        conexao.commit()

        print("\nCliente atualizado com sucesso!\n")

    except Error as e:
        print("Erro ao atualizar cliente:", e)
    finally:
        cursor.close()
        fechar_conexao(conexao)


def excluir_cliente():
    conexao = criar_conexao()
    if not conexao:
        print("Não foi possível conectar ao banco.")
        return

    try:
        cursor = conexao.cursor()

        # Mostrar todos os clientes
        cursor.execute("SELECT id_cliente, nome FROM Cliente;")
        registros = cursor.fetchall()

        if not registros:
            print("\nNenhum cliente cadastrado para excluir.\n")
            return

        print("\n--- Clientes cadastrados ---")
        for id_cliente, nome in registros:
            print(f"ID: {id_cliente} | Nome: {nome}")
        print("----------------------------")

        # Escolher o ID do cliente
        id_escolhido = input("Digite o ID do cliente que deseja excluir: ")

        # Checar se o cliente existe
        cursor.execute("SELECT id_cliente, nome FROM Cliente WHERE id_cliente = %s", (id_escolhido,))
        cliente = cursor.fetchone()

        if not cliente:
            print("\nCliente não encontrado.\n")
            return

        # Confirmar exclusão
        confirmacao = input(f"Tem certeza que deseja excluir o cliente '{cliente[1]}'? (s/n): ").lower()
        if confirmacao != "s":
            print("\nOperação cancelada.\n")
            return

        # Executar DELETE
        cursor.execute("DELETE FROM Cliente WHERE id_cliente = %s", (id_escolhido,))
        conexao.commit()

        print("\nCliente excluído com sucesso!\n")

    except Error as e:
        print("Erro ao excluir cliente:", e)
    finally:
        cursor.close()
        fechar_conexao(conexao)




