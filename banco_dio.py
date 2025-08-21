def depositar(saldo, extrato, valor):
    
    if valor <= 0:
        print("Erro: Valor inválido! Não pode ser negativo ou zero.")
        return saldo, extrato
    
    saldo += valor
    extrato.append(f"Depósito: R$ {valor:.2f}")
    print(f"Depósito de R$ {valor:.2f} realizado com sucesso!")
    return saldo, extrato


def sacar(saldo, extrato, valor, saques_realizados, limite_saques=3, limite_valor=500):
    
    if saques_realizados >= limite_saques:
        print(f"Erro: Limite diário de saques atingido ({limite_saques} por dia).")
        return saldo, extrato, saques_realizados
    
    if valor <= 0:
        print("Erro: Valor inválido! Não pode ser negativo ou zero.")
        return saldo, extrato, saques_realizados
    
    if valor > limite_valor:
        print(f"Erro: Valor excede o limite máximo de R$ {limite_valor:.2f} por saque.")
        return saldo, extrato, saques_realizados
    
    if valor > saldo:
        print("Erro: Saldo insuficiente.")
        return saldo, extrato, saques_realizados
    
    saldo -= valor
    extrato.append(f"Saque: R$ {valor:.2f}")
    saques_realizados += 1
    print(f"Saque de R$ {valor:.2f} realizado com sucesso!")
    return saldo, extrato, saques_realizados


def exibir_extrato(saldo, extrato):
    
    print("\n" + "="*30)
    print("           EXTRATO")
    print("="*30)
    
    if not extrato:
        print("Nenhuma movimentação realizada.")
    else:
        for item in extrato:
            print(item)
    
    print("-"*30)
    print(f"Saldo atual: R$ {saldo:.2f}")
    print("="*30)


def obter_valor(mensagem):
   
    while True:
        try:
            valor = float(input(mensagem))
            return valor
        except ValueError:
            print("Erro: Digite um valor numérico válido!")


def exibir_menu():
    """
    Exibe o menu principal do sistema.
    """
    print("\n" + "="*30)
    print("        MENU PRINCIPAL")
    print("="*30)
    print("1 - Depositar")
    print("2 - Sacar")
    print("3 - Extrato")
    print("4 - Sair")
    print("="*30)


def executar_sistema():
    
    saldo = 0
    extrato = []
    limite_saques = 3
    limite_valor_saque = 500
    saques_realizados = 0
    
    print("Bem-vindo ao Sistema Bancário!")
    
    while True:
        exibir_menu()
        opcao = input("Escolha uma opção: ").strip()
        
        if opcao == '1':
            valor = obter_valor("Digite o valor do depósito: R$ ")
            saldo, extrato = depositar(saldo, extrato, valor)
            
        elif opcao == '2':
            valor = obter_valor("Digite o valor do saque: R$ ")
            saldo, extrato, saques_realizados = sacar(
                saldo, extrato, valor, saques_realizados, 
                limite_saques, limite_valor_saque
            )
            
        elif opcao == '3':
            exibir_extrato(saldo, extrato)
            
        elif opcao == '4':
            print("\nObrigado por usar nosso Sistema Bancário!")
            print("Até logo! 👋")
            break
            
        else:
            print("Opção inválida. Por favor, escolha uma opção válida (1-4).")

