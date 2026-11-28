tabuada = int(input("Digite um número para imprimir a tabuada:\n"))
print(f"\n ---TABUADA DO ---{tabuada}")

for i in range(1,11):
    resultado = tabuada * i 
    print(f"{tabuada} x {i} = {resultado}")