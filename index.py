import csv

ARQUIVO_PEDIDOS = "pedidos.csv"

# Salvar pedido no arquivo
def salvar_pedido(pedido):
    with open(ARQUIVO_PEDIDOS, mode="a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(pedido)

# Carregar pedidos do arquivo
def carregar_pedidos():
    try:
        with open(ARQUIVO_PEDIDOS, mode="r", encoding="utf-8") as file:
            reader = csv.reader(file)
            return list(reader)
    except FileNotFoundError:
        return []

# Função imprimir pedidos
def imprimir_pedidos(pedidos, indice=0):
    if indice < len(pedidos):
        print(f"Pedido {indice+1}: {pedidos[indice]}")
        imprimir_pedidos(pedidos, indice + 1)

# tabela de preços
def mostrar_precos():
    print("\nTABELA DE PREÇOS")
    print("-" * 40)

    print("\nTamanhos:")
    print("Pequena (4 fatias)  - R$25,00")
    print("Média (6 fatias)    - R$35,00")
    print("Grande (8 fatias)   - R$45,00")
    print("Família (10 fatias) - R$55,00")

    print("\nBordas (adicional):")
    print("Catupiry     - R$5,00")
    print("Cheddar      - R$5,00")
    print("Sem recheio  - Sem custo adicional")

    print("-" * 40)

# Fazer pedido
def fazer_pedido():

    precos_tamanho = {
        "Pequena": 25.00,
        "Média": 35.00,
        "Grande": 45.00,
        "Família": 55.00
    }

    precos_borda = {
        "Catupiry": 5.00,
        "Cheddar": 5.00,
        "Sem recheio": 0.00
    }
    #Dados do cliente
    nome = input("Digite seu nome: ")

    # Função para validar telefone
    def num_telefone():
        while True:
            telefone = input("Digite seu telefone (11 dígitos): ").strip()

            if len(telefone) != 11:
                print("Telefone inválido! Digite novamente. (DDD + 9 + número).")
                continue

            somente_numeros = True
            for caractere in telefone:
                if caractere not in "0123456789":
                    somente_numeros = False
                    break

            if somente_numeros:
                return telefone
            else:
                print("Telefone inválido! Digite novamente. (DDD + 9 + número).")

    telefone = num_telefone()

    # Escolha do tamanho
    tamanhos = ["Pequena", "Média", "Grande", "Família"]
    print("\nEscolha o tamanho da pizza:")
    for i, t in enumerate(tamanhos, 1):
        print(f"{i} - {t}")
    # validação
    op_tam = input("Opção: ")
    while op_tam not in ["1", "2", "3", "4"]:
        print("Opção inválida! Escolha uma opção entre 1 e 4.")
        op_tam = input("Opção: ")

    tamanho = tamanhos[int(op_tam) - 1]

    # Escolha de sabores (1 sabor ou meio a meio)
    sabores = ["Mussarela", "Calabresa", "Frango", "Portuguesa"]

    print("\nVocê deseja:")
    print("1 - Apenas 1 sabor")
    print("2 - Meio a meio (2 sabores)")

    tipo_sabor = input("Escolha: ")
    while tipo_sabor not in ["1", "2"]:
        print("Opção inválida! Digite 1 para 1 sabor ou 2 para meio a meio.")
        tipo_sabor = input("Escolha: ")

    tipo_sabor = int(tipo_sabor)
    sabores_escolhidos = []

    # 1 sabor
    if tipo_sabor == 1:
        print("\nEscolha o sabor:")
        for i, s in enumerate(sabores, 1):
            print(f"{i} - {s}")

        op_sabor = input("Opção: ")
        while op_sabor not in ["1", "2", "3", "4"]:
            print("Opção inválida! Escolha uma opção entre 1 e 4.")
            op_sabor = input("Opção: ")

        sabores_escolhidos.append(sabores[int(op_sabor) - 1])

    # Meio a meio (obrigatório escolher 2 sabores)
    elif tipo_sabor == 2:
        print("\nEscolha dois sabores diferentes:")

        while len(sabores_escolhidos) < 2:
            for i, s in enumerate(sabores, 1):
                print(f"{i} - {s}")

            escolha = input("Opção: ")

            if escolha not in ["1", "2", "3", "4"]:
                print("Opção inválida! Digite um número entre 1 e 4.")
                continue

            sabor = sabores[int(escolha) - 1]

            if sabor not in sabores_escolhidos:
                sabores_escolhidos.append(sabor)
            else:
                print("Esse sabor já foi adicionado. Escolha novamente.")

    # Escolha da borda
    opcoes_borda = ["Catupiry", "Cheddar", "Sem recheio"]
    print("\nEscolha apenas uma opção:")
    for i, b in enumerate(opcoes_borda, 1):
        print(f"{i} - {b}")

    op_borda = input("Opção: ")
    while op_borda not in ["1", "2", "3"]:
        print("Opção inválida! Digite 1, 2 ou 3.")
        op_borda = input("Opção: ")

    borda = opcoes_borda[int(op_borda) - 1]

    observacao = input("\nObservações: ")

    # Pagamento
    pagamentos = ["Dinheiro", "Cartao", "Pix"]
    print("\nForma de pagamento:")
    for i, p in enumerate(pagamentos, 1):
        print(f"{i} - {p}")

    op_pag = input("Opção: ")
    while op_pag not in ["1", "2", "3"]:
        print("Opção inválida! Digite 1, 2 ou 3.")
        op_pag = input("Opção: ")

    pagamento = pagamentos[int(op_pag) - 1]

    troco = "Não precisa"

    # Se pagamento for dinheiro, perguntar sobre troco
    if pagamento == "Dinheiro":
        print("\nPrecisa de troco?")
        print("1 - Sim")
        print("2 - Não")

        precisa_troco = input("Opção: ")
        while precisa_troco not in ["1", "2"]:
            print("Opção inválida! Digite 1 para sim ou 2 para não.")
            precisa_troco = input("Opção: ")

        if precisa_troco == "1":
            troco = input("Troco para quanto? R$: ")

    # valor do pedido
    total = precos_tamanho[tamanho] + precos_borda[borda]

    print(f"\nO valor total do seu pedido é: R$ {total:.2f}")

    # Finalizando o pedido
    pedido = [
        nome,
        telefone,
        tamanho,
        ", ".join(sabores_escolhidos),
        borda,
        observacao,
        pagamento,
        troco,
        f"R$ {total:.2f}"
    ]

    salvar_pedido(pedido)
    print("\nPedido registrado com sucesso!")

# Menu principal
def menu():
    while True:
        print("\nBem vindos(as) ao Pizza Fast")
        print("1 - Fazer pedido")
        print("2 - Ver pedidos")
        print("3 - Consultar preços")
        print("4 - Sair")
        opcao = input("Escolha: ")

        if opcao == "1":
            fazer_pedido()
        elif opcao == "2":
            pedidos = carregar_pedidos()
            if pedidos:
                imprimir_pedidos(pedidos)
            else:
                print("Nenhum pedido registrado.")
        elif opcao == "3":
            mostrar_precos()
        elif opcao == "4":
            print("Saindo... Obrigado!")
            break
        else:
            print("Opção inválida, tente novamente.")

if __name__ == "__main__":
    menu()