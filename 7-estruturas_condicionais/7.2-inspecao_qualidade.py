#Exemplo Inspeção de qualidade diâmetro
diametro_medido = float(input("Digite a medida do diâmetro da peça em (mm) \n"))
MEDIDA_PADRAO = 50.0
if diametro_medido == MEDIDA_PADRAO:
    print(f"Medida está batendo")
else:
    print(f"Peça recusada")