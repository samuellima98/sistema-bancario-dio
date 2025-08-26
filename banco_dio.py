class ContaBancaria:
    def __init__(self, limite_saques=3, limite_valor_saque=500):
        self.__saldo = 0
        self.__extrato = []
        self.__limite_saques = limite_saques
        self.__limite_valor_saque = limite_valor_saque
        self.__saques_realizados = 0
    
    @property
    def saldo(self):
        return self.__saldo
    
    @property
    def extrato(self):
        return self.__extrato.copy()
    
    @property
    def saques_realizados(self):
        return self.__saques_realizados
    
    def depositar(self, valor):
       
        if valor <= 0:
            print("Erro: Valor inválido! Não pode ser negativo ou zero.")
            return False
        
        self.__saldo += valor
        self.__extrato.append(f"Depósito: R$ {valor:.2f}")
        print(f"Depósito de R$ {valor:.2f} realizado com sucesso!")
        return True
    
    def sacar(self, valor):
      
        if self.__saques_realizados >= self.__limite_saques:
            print(f"Erro: Limite diário de saques atingido ({self.__limite_saques} por dia).")
            return False
        
        if valor <= 0:
            print("Erro: Valor inválido! Não pode ser negativo ou zero.")
            return False
        
        if valor > self.__limite_valor_saque:
            print(f"Erro: Valor excede o limite máximo de R$ {self.__limite_valor_saque:.2f} por saque.")
            return False
        
        if valor > self.__saldo:
            print("Erro: Saldo insuficiente.")
            return False
        
        self.__saldo -= valor
        self.__extrato.append(f"Saque: R$ {valor:.2f}")
        self.__saques_realizados += 1
        print(f"Saque de R$ {valor:.2f} realizado com sucesso!")
        return True
    
    def exibir_extrato(self):
        
        print("\n" + "="*30)
        print("           EXTRATO")
        print("="*30)
        
        if not self.__extrato:
            print("Nenhuma movimentação realizada.")
        else:
            for item in self.__extrato:
                print(item)
        
        print("-"*30)
        print(f"Saldo atual: R$ {self.__saldo:.2f}")
        print("="*30)
    
    def resetar_saques_diarios(self):
        
        self.__saques_realizados = 0
        print("Limite diário de saques resetado.")


class SistemaBancario:
    def __init__(self):
        self.conta = ContaBancaria()
    
    @staticmethod
    def obter_valor(mensagem):
        
        while True:
            try:
                valor = float(input(mensagem))
                return valor
            except ValueError:
                print("Erro: Digite um valor numérico válido!")
    
    @staticmethod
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
        print("4 - Resetar saques diários")
        print("5 - Sair")
        print("="*30)
    
    def executar(self):
        
        print("Bem-vindo ao Sistema Bancário!")
        
        while True:
            self.exibir_menu()
            opcao = input("Escolha uma opção: ").strip()
            
            if opcao == '1':
                valor = self.obter_valor("Digite o valor do depósito: R$ ")
                self.conta.depositar(valor)
            
            elif opcao == '2':
                valor = self.obter_valor("Digite o valor do saque: R$ ")
                self.conta.sacar(valor)
            
            elif opcao == '3':
                self.conta.exibir_extrato()
            
            elif opcao == '4':
                self.conta.resetar_saques_diarios()
            
            elif opcao == '5':
                print("\nObrigado por usar nosso Sistema Bancário!")
                print("Até logo!")
                break
            
            else:
                print("Opção inválida. Por favor, escolha uma opção válida (1-5).")

