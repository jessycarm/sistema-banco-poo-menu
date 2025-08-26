from conta import Conta
from poupanca import ContaPoupanca

class Cliente:
    
    def __init__(self, nome, conta):
        self.nome = nome
        self.conta = conta

    def ver_saldo(self):
        print(f"Seu saldo é de R$ {self.conta.mostrar_saldo()}")

    def depositar(self, valor):
        self.conta.depositar(valor)
        self.ver_saldo()

    def sacar(self, valor):
        self.conta.sacar(valor)
        self.ver_saldo()






