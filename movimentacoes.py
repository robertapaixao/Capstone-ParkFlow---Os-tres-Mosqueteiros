
movimentacoes = []


def registrar_movimentacao(tipo, placa, vaga):
    movimentacoes.append(
        tipo + ": " + placa + " - Vaga " + str(vaga)
    )


def historico():
    print("\n--- HISTÓRICO DE MOVIMENTAÇÕES ---")

    if len(movimentacoes) == 0:
        print("Nenhuma movimentação registrada.")
    else:
        for movimento in movimentacoes:
            print(movimento)
