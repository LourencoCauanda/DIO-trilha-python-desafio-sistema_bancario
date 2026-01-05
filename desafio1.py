menu = """

[0] Cadastro de Cliente
[1] Criar conta
[2] Depositar
[3] Sacar
[4] Extrato
[5] Sair

=> """

AGENCIA = "BPC"
saldo = 0
limite = 500
extrato = ""
numero_saques = 0
LIMITE_SAQUES = 3
cliente = []
contas = []

while True:

    opcao = input(menu)

    if opcao == "0":
        criar_usuario(cliente)

    elif opcao == "1":
       numero_conta = len(contas) + 1
       conta = criar_conta(AGENCIA, numero_conta, cliente)

       if conta:
           contas.append(conta)

    elif opcao == "2":
       valor = float(input("Qual valor você deseja depositar: "))

       saldo, valor, extrato = depositar_dinheiro(saldo, valor, extrato)

    elif opcao == "3":
        print("Saque")
        valor = float(input("Que valor o Sr(a) quer sacar?\n "))

        saldo, extrato = sacar_dinheiro(saldo=saldo, valor=valor, extrato=extrato, limite=limite, limite_saques=LIMITE_SAQUES)
    
    elif opcao == "4":
       extrato(saldo, extrato=extrato)

    elif opcao == "5":
        break

    else:
        print("Operação inválida, por favor escolha uma opção válida.")


def criar_usuario(usuarios):
    cpf = input("Digite o se cpf (só números): ")
    usuario = 1

    if usuario:
        print("Já existe um usuario com esse cpf!")

    nome = input("Infor-me seu nome: ")
    data_de_nascimento = input("Isere a sus data de nascimento (dd-mm-aaaa): ")
    endereco = input("Informr o seu endereço (ex: logradouro, nro - bairro - cidade/sigla, estado)")


    usuarios.append({"nome": nome, "data_de_nascimento": data_de_nascimento, "cpf": cpf, "endereco": endereco})

def criar_conta(usuario, agencia, numero_da_conta):
    print("vamos criar uma conta")


def sacar_dinheiro(*, valor, limite, limite_de_saques, saldo, ):
    excedeu_saldo = valor > saldo
    excedeu_limite = valor > limite
    excedeu_saques = numero_saques >= limite_de_saques

    if excedeu_saldo:
        print("O seu saldo não é suficiente para realizar essa operação")

    elif excedeu_limite:
        print("Não é permitido pelo seu banco efetuar um saque desse valor")

    elif excedeu_limite:
        print("Você atingiu o número maximo de saques por dia.")

    elif valor > 0:
        saldo -= valor
        extrato = f"Valor retirado: R$ {valor:.2f}"
        numero_saques += 1
        print("Operação realizada com sucesso")


def depositar_dinheiro(saldo, valor, extrato, /):
    if valor > 0:
        saldo += valor
        extrato += f"Valor Depositado: R$ {valor:.2f}"
    else:
        print("Depósito feito com sucesso!")
    
    return saldo, extrato

def extrato(saldo, /, *, extrato):
    print("\n================ EXTRATO ================")
    print("Não foram realizadas movimentações." if not extrato else extrato)
    print(f"\nSaldo: R$ {saldo:.2f}")
    print("==========================================")


