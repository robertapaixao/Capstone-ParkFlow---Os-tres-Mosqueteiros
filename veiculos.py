
from estacionamento import vagas
from movimentacoes import registrar_movimentacao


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
        if vagas[i] is None:
            vagas[i] = placa
            registrar_movimentacao("Entrada", placa, i + 1)
            print("Veículo estacionado na vaga", i + 1)
            return

    print("Estacionamento lotado!")


def saida():
    placa = input("Digite a placa do veículo: ").upper()

    for i in range(10):
        if vagas[i] == placa:
            vagas[i] = None
            registrar_movimentacao("Saída", placa, i + 1)
            print("Saída registrada com sucesso!")
            print("Vaga", i + 1, "liberada!")
            return

    print("Veículo não está estacionado!")
