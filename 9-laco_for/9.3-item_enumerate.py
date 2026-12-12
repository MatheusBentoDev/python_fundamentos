podio = ["Ana","Bruno","Carla"]

#O argumento start=1 faz a contagem começar no 1 ao invés de 0
 #O enumerate traz no resultado (número de contagem,elemento da lista)
for posicao, atleta in enumerate(podio,start=1):
    print(f"{posicao}º Lugar: {atleta}")