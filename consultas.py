
from estacionamento import vagas


def consultar_vagas():
    print("\n--- VAGAS DO ESTACIONAMENTO ---")

    for i in range(10):
        if vagas[i] is None:
            print("Vaga", i + 1, "- LIVRE")
        else:
            print("Vaga", i + 1, "- OCUPADA:", vagas[i])


def consultar_localizacao():
    placa = input("Digite a placa: ").upper()

    for i in range(10):
        if vagas[i] == placa:
            print("Veículo localizado na vaga", i + 1)
            return

    print("Veículo não encontrado!")
