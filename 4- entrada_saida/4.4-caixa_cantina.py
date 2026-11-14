#Resolução do exercicio 1 
#--Caixa Cantina---

produto = input("Qual o nome do produto?\n")
preco = float(input("Qual o valor do produto?\n"))
quantidade = int(input("Qual a quantidade de produtos comprados?\n"))

total = preco * quantidade
total_br = f"{total:.2f}".replace(".",",")

print("---Resumo da compra---")
print(f"O nome do produto é : {(produto.title())}")
print(f"O preço foi de : {float(preco)}")
print(f"A quantidade foi de : {int(quantidade)}")
print(f"O total foi de : {(total_br)}")
