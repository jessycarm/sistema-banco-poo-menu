class Conta:
    def __init__(self, titular, saldo): 
        self.titular = titular
        self.__saldo = saldo

    def depositar(self, valor):
        if valor > 0:
            self.__saldo += valor
            print(f"Depósito de R$ {valor} foi efetuado com sucesso!")
        
        else:
            print("Valor inválido")
    
    def sacar(self, valor):
        if valor <= self.__saldo:
            self.__saldo -= valor
            print(f"Saque de R$ {valor} efetuado com sucesso!")
        
        else:
            print("Saldo insuficiênte.")

    
    def mostrar_saldo(self):
        return self.__saldo







# Atributos: titular, __saldo (privado).
# 
# Métodos:
# 
# depositar(valor)
# 
# sacar(valor)
# 
# mostrar_saldo()