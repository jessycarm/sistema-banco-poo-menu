from conta import Conta

class ContaPoupanca(Conta):

    def render_juros(self):
        juros = self.mostrar_saldo() * 0.05
        self.depositar(juros)
        print(f"O rendimento foi: R$ {juros:.2f}\nvalor do saldo: R${self.mostrar_saldo():.2f}")



#Método adicional: render_juros() → saldo cresce 5%.