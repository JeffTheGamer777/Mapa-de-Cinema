
cinema = {"sessoes": {}, "ingressos": []}


sessoes = {
    "14:00": {"filme": "Bee Movie", "preco": 20, "assentos": [["L" for _ in range(5)] for _ in range(5)]},
    "18:00": {"filme": "Vingadores", "preco": 25, "assentos": [["L" for _ in range(5)] for _ in range(5)]},
    "21:00": {"filme": "Sharknado", "preco": 30, "assentos": [["L" for _ in range(5)] for _ in range(5)]}
}

def mapa(sessao):
    print("\nMAPA DE ASSENTOS (L = Livre / O = Ocupado)")
    for linha in sessoes[sessao]["assentos"]:
        print(" ".join(linha))

def vender_ingresso():
    print("\nSessões disponíveis:")
    for horario, dados in sessoes.items():
        print(horario, "-", dados["filme"])

    horario = input("Escolha a sessão: ")
    if horario not in sessoes:
        print("Sessão inválida!")
        return

    mapa(horario)

    linha = int(input("Linha (1 a 5): ")) - 1
    coluna = int(input("Assento (1 a 5): ")) - 1

    assentos = sessoes[horario]["assentos"]

    if not (0 <= linha < 5 and 0 <= coluna < 5):
        print("Assento inválido!")
        return

    if assentos[linha][coluna] == "O":
        print("Assento já ocupado!")
        return

    tipo = input("Inteira ou meia-entrada? ").lower()

    if tipo == "meia":
        preco = sessoes[horario]["preco"] / 2
    elif tipo == "inteira":
        preco = sessoes[horario]["preco"]
    else:
        print("Tipo de ingresso inválido!")
        return

    assentos[linha][coluna] = "O"
    print(f"Ingresso vendido! Valor: R$ {preco:.2f}")

def relatorio():
    print("\nRELATÓRIO DE OCUPAÇÃO")
    for horario, dados in sessoes.items():
        total = sum(linha.count("O") for linha in dados["assentos"])
        capacidade = 25
        percentual = total / capacidade * 100

        print(f"\nSessão: {horario}")
        print(f"Filme: {dados['filme']}")
        print(f"Assentos ocupados: {total}")
        print(f"Assentos livres: {capacidade - total}")
        print(f"Ocupação: {percentual:.1f}%")

while True:
    print("\n===== SISTEMA DE CINEMA =====")
    print("1 - Visualizar assentos")
    print("2 - Vender ingresso")
    print("3 - Relatório de ocupação")
    print("4 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        horario = input("Informe o horário da sessão: ")
        if horario in sessoes:
            mapa(horario)
        else:
            print("Sessão não encontrada!")

    elif opcao == "2":
        vender_ingresso()

    elif opcao == "3":
        relatorio()

    elif opcao == "4":
        print("Sistema encerrado!")
        break

    else:
        print("Opção inválida!")

