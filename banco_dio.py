saldo = 0
extrato = []
limite_saques = 3
saques_realizados = 0

while True:
    print("\n=== MENU ===")
    print("1 - Depositar")
    print("2 - Sacar")
    print("3 - Extrato")
    print("4 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == '1':
        valor = float(input("Digite o valor do depósito: "))
        if valor <= 0:
            print("Erro: Valor inválido! Não pode ser negativo ou zero.")
        else:
            saldo += valor
            extrato.append(f"Depósito: R$ {valor:.2f}")
            print(f"Depósito de R$ {valor:.2f} realizado com sucesso!")

    elif opcao == '2':
        if saques_realizados >= limite_saques:
            print("Erro: Limite diário de saques atingido (3 por dia).")
            continue

        valor = float(input("Digite o valor do saque: "))
        if valor <= 0:
            print("Erro: Valor inválido! Não pode ser negativo ou zero.")
        elif valor > saldo:
            print("Erro: Saldo insuficiente.")
        else:
            saldo -= valor
            extrato.append(f"Saque: R$ {valor:.2f}")
            saques_realizados += 1
            print(f"Saque de R$ {valor:.2f} realizado com sucesso!")

    elif opcao == '3':
        print("\n=== EXTRATO ===")
        if not extrato:
            print("Nenhuma movimentação realizada.")
        else:
            for item in extrato:
                print(item)
        print(f"Saldo atual: R$ {saldo:.2f}")

    elif opcao == '4':
        print("Obrigado por usar nosso sistema bancário. Até logo!")
        break

    else:
        print("Opção inválida. Tente novamente.")
