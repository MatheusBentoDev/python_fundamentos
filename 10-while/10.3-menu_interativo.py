opcao = ""

while opcao != 0:
    print(f"\n - - - MENU DO APLICATIVO - - - \n")
    print(f"1 - Ver Saldo")
    print(f"2 - Fazer Recarga")
    print(f"3 - Suporte ao Cliente")
    print(f"0 - Sair")

    opcao = input("Escolha uma opção: \n").strip()
    
    if opcao == "1":
        print(f"Seu saldo é R$ 45,00. \n")
    elif opcao == "2":
        print(f"Recarga efetuada com sucesso\n")
    elif opcao == "3":
        print(f"Conectando com atendente...\n")
    elif opcao == "0":
        print(f"Saindo do sistema. Até logo!\n")
    else:
        print(f"Opção inválida. Tente novamente\n")
