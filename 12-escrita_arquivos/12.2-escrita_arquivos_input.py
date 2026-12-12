with open("historico_vendas.txt","a", encoding="utf-8") as arquivo:
    while True:
        produto = input("Qual produto foi vendido? \n")
        valor = input("Qual o valor do produto? \n")
        

        arquivo.write(f"{produto} - R$ {valor}\n")

        continuar = input("Deseja continuar ? (S/N)\n")
        
        if continuar.upper() == "N":
            break
        

print(f"Dados registrados com sucesso!")

