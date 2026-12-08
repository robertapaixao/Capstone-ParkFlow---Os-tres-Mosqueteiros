
vagas = [None] * 10
movimentacoes = []


def consultar_vagas():
    print("\n--- VAGAS DO ESTACIONAMENTO ---")

    for i in range(10):
        if vagas[i] == None:
            print("Vaga", i + 1, "- LIVRE")
        else:
            print("Vaga", i + 1, "- OCUPADA:", vagas[i])


def entrada():
    placa = input("Digite a placa do veículo: ").upper()

    if placa == "":
        print("Placa inválida!")
        return

    for i in range(10):
        if vagas[i] == placa:
            print("Veículo já está estacionado!")
            return

    for i in range(10):
        if vagas[i] == None:
            vagas[i] = placa
            movimentacoes.append("Entrada: " + placa + " - Vaga " + str(i + 1))
            print("Veículo estacionado na vaga", i + 1)
            return

    print("Estacionamento lotado!")


def consultar_localizacao():
    placa = input("Digite a placa: ").upper()

    for i in range(10):
        if vagas[i] == placa:
            print("Veículo localizado na vaga", i + 1)
            return

    print("Veículo não encontrado!")


def saida():
    placa = input("Digite a placa do veículo: ").upper()

    for i in range(10):
        if vagas[i] == placa:
            vagas[i] = None
            movimentacoes.append("Saída: " + placa + " - Vaga " + str(i + 1))
            print("Saída registrada com sucesso!")
            print("Vaga", i + 1, "liberada!")
            return

    print("Veículo não está estacionado!")


def historico():
    print("\n--- HISTÓRICO DE MOVIMENTAÇÕES ---")

    if len(movimentacoes) == 0:
        print("Nenhuma movimentação registrada.")
    else:
        for movimento in movimentacoes:
            print(movimento)


def menu():
    while True:
        print("\n===== PARKFLOW =====")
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


menu()
