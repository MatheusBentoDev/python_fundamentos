resposta = input("Deseja ativar as notificações? (S/N):\n").strip().upper()
while resposta not in ("S","N"):
    print(f"A opção está incorreta")
    resposta = input("Deseja ativar as notificações? (S/N):\n").strip().upper()
print(f"A opção foi registrada com sucesso: {resposta}")