
from consultas import consultar_vagas, consultar_localizacao
from veiculos import entrada, saida
from movimentacoes import historico


def menu():
    while True:
        print("\n===== PARKFLOW =====")
        print("--- KATCHAUUUU ---")
        print("1 - Consultar vagas")
        print("2 - Entrada de veículo")
        print("3 - Consultar localização")
        print("4 - Saída de veículo")
        print("5 - Histórico de movimentações")
        print("0 - Sair")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            consultar_vagas()

        elif opcao == "2":
            entrada()

        elif opcao == "3":
            consultar_localizacao()

        elif opcao == "4":
            saida()

        elif opcao == "5":
            historico()

        elif opcao == "0":
            print("Encerrando o ParkFlow...")
            break

        else:
            print("Opção inválida!")


if __name__ == "__main__":
    menu()
