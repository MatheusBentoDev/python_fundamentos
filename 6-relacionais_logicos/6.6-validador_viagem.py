#Solicitando dados do veículo

combustivel = float(input("Quanto de combustível você tem ? \n"))
pneus_kalibrados = input("Os pneus estão kalibrados ? (sim/nao) \n").lower().strip()
documento_ok = input("A documentação está em dia ? (sim/nao)\n").lower().strip()

#Checagem individual (Retorna True ou False)
combustivel_suficiente = combustivel >= 10.0
pneus_ok = pneus_kalibrados == "sim"
documento_regularizado = documento_ok == "sim"

#Combinação lógica para liberação da viagem
viagem_liberada = combustivel_suficiente and pneus_ok and documento_regularizado

#Apresentando o status da liberação
print("\n ----Status de segurança da viagem -----")
print(f"O combustível está suficente?: {combustivel_suficiente}\n Os pneus estão ok?: {pneus_ok}\n O documento está regularizado?: {documento_regularizado}")
print(f"\n Viagem liberada: {viagem_liberada}")