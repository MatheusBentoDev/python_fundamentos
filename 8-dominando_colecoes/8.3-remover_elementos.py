#Criando a lista de elementos
fila = ["Ana","Bruno","Carla","Daniel"]

#Remove a primeira vez que aparece o item na lista
fila.remove("Bruno")
print(f"Clientes na fila: {fila}")

#Remove quem estiver na posição indicada
cliente_atendido = fila.pop(1)

print(f"Clientes na fila: {cliente_atendido}")
print(f"Clientes na fila: {fila}")

#Esvaziar a lista por completo
fila.clear()
print(f"Clientes na fila: {fila}")