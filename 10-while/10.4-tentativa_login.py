print(f" - - - Tentativa de login (Máx. 3 tentativas) - - - ")
tentativas = 0

while True:
    senha = input("Digite a senha: \n")
    tentativas += 1 

    if senha == "python123":
        print(f"Acesso liberado!")
        break #Sai do laço imediatamente

    if tentativas == 3:
        print(f"Conta bloqueada por excesso de tentativas!")
        break #Sai do laço porque esgotou as três tentativas
    print(f"Senha incorreta! Tentativas restantes: {3 - tentativas}")
