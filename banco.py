# Sistema de Caixa Eletrônico com Saques Repetidos

nome = input("Digite o nome do cliente: ")
saldo = float(input("Digite o saldo inicial da conta: "))

saques_aprovados = 0
total_sacado = 0

while saldo > 0:
    saque = float(input("\nDigite o valor do saque (0 para encerrar): "))

    if saque == 0:
        print("Atendimento encerrado pelo cliente.")
        break

    elif saque < 0:
        print("Valor inválido! Não é permitido sacar valores negativos.")

    elif saque > saldo:
        print("Saldo insuficiente para realizar o saque.")

    else:
        saldo -= saque
        saques_aprovados += 1
        total_sacado += saque

        print("Saque realizado com sucesso!")
        print(f"Saldo atual: R$ {saldo:.2f}")

        if saldo == 0:
            print("Saldo zerado. Atendimento encerrado automaticamente.")
            break

print("\n===== RESUMO DO ATENDIMENTO =====")
print(f"Cliente: {nome}")
print(f"Saques aprovados: {saques_aprovados}")
print(f"Total sacado: R$ {total_sacado:.2f}")
print(f"Saldo final: R$ {saldo:.2f}")