from conta import Conta
from poupanca import ContaPoupanca
from cliente import Cliente

cliente1 = Cliente("Ana Maria", ContaPoupanca("Ana Maria", 0))

print(f"Bem-Vindo(a), {cliente1.nome}!")

#menu do bando
print("\n----------- Banco sem Fundo-----------\n")

while True:
    print("\n===== MENU =======\n")
    print("1 - Depositar")
    print("2 - Sacar")
    print("3 - Ver Saldo")
    print("4 - Render Juros")
    print("0 - Sair")
    print("=================\n")

    opcao = int(input("Informe a opção: "))

    if opcao == 0:
        print(f"Obrigado(a) pelo seu acesso, {cliente1.nome}. Até breve!")
        break
    
    elif opcao == 1:
        valor = float(input("Quando deseja depositar: "))
        cliente1.conta.depositar(valor)

    elif opcao == 2:
        valor = float(input("Quando deseja sacar: "))
        cliente1.conta.sacar(valor)

    elif opcao == 3:
        cliente1.ver_saldo()

    elif opcao == 4:
        if isinstance(cliente1.conta, ContaPoupanca):
            cliente1.conta.render_juros()

        else:
            print("Esta não é uma conta poupança")

    else:
        print("Escolha uma opção válida")


# 
# 1 - Depositar
# 2 - Sacar
# 3 - Ver saldo
# 4 - Render juros (se for conta poupança)
# 0 - Sair