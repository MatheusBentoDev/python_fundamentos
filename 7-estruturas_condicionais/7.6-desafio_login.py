usuario = input("Qual o nome de usuário ?\n")
if usuario == "aluno":
    print(f"Usuário verificado\n")
    senha = input("Qual a senha do usuário ?\n")
    if senha == '1234':
        print(f"Senha correta")
    else:
        print(f"Senha incorreta") 
else:
    print(f"Usuário errado")


