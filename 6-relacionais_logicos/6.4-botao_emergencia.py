#Situação do botão não pressionado
emergencia_pressionada = False

#Liberação do funcionamento da máquinq
maquina_liberada = not emergencia_pressionada

print(f"A máquina foi liberada: {emergencia_pressionada}")
print(f"A máquina pode rodar? {maquina_liberada}")