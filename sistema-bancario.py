
def criar_senha():
    return input("Crie uma senha: ")


def consultar_saldo(saldo):
    print(f"Seu saldo é de R$ {saldo:.2f}")


def depositar(saldo):
    deposito = float(input("Quanto deseja depositar? "))

    if deposito <= 0:
        print("Não é possível fazer o depósito.")
    else:
        saldo += deposito
        print("Ok, depositado.")

    return saldo


def sacar(saldo):
    saque = float(input("Quanto deseja sacar? "))

    if saque > saldo:
        print("Você não tem dinheiro o suficiente para efetuar o saque.")

    elif saque <= 0:
        print("Não é possível fazer o saque.")

    else:
        saldo -= saque
        print("Ok, sacando.")

    return saldo


def menu_bancario(saldo):
    opcao = 0

    while opcao != 4:
        print("\n1 - Consultar saldo")
        print("2 - Depositar dinheiro")
        print("3 - Sacar dinheiro")
        print("4 - Sair")

        opcao = int(input("O que deseja fazer? "))

        if opcao == 1:
            consultar_saldo(saldo)

        elif opcao == 2:
            saldo = depositar(saldo)

        elif opcao == 3:
            saldo = sacar(saldo)

        elif opcao == 4:
            print("Saindo...")

        else:
            print("Opção inválida!")

    return saldo


def login(senha_correta, saldo):
    limite = 0

    while limite < 3:
        senha = input("Digite sua senha: ")

        if senha == senha_correta:
            print("Acesso concedido!")
            return menu_bancario(saldo), True

        else:
            print("Senha incorreta! Caso erre 3 vezes sua conta será bloqueada.")
            limite += 1

    print("Conta bloqueada!")
    return saldo, False


def main():
    saldo = 0

    print("-" * 30)
    print("$ Conta Bancária $")
    print("-" * 30)

    senha_correta = criar_senha()

    while True:
        saldo, acesso = login(senha_correta, saldo)

        if not acesso:
            break

        voltar = input("Deseja voltar ao menu de login? (s/n): ").lower()

        if voltar != "s":
            print("Saindo...")
            break


main()
