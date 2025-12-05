from crud_clientes import *

def menu_principal():
    while True:
        print("=== SISTEMA LOJA DE ROUPAS ===")
        print("1 - Listar clientes")
        print("2 - Cadastrar clientes")
        print("3 - Atualizar clientes")
        print("4 - Excluir clientes")
        print("0 - Sair")
        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            listar_clientes()
        elif opcao == "2":
            cadastrar_cliente()
        elif opcao == "3":
            atualizar_cliente()
        elif opcao == "4":
            excluir_cliente()
        elif opcao == "0":
            print("Saindo do sistema...")
            break
        else:
            print("Opção inválida. Tente novamente.\n")

if __name__ == "__main__":
    print("Iniciando sistema...\n")
    menu_principal()
