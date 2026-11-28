#Criando a lista de dias
dias = ["Seg","Ter","Qua","Qui","Sex","Sab","Dom"]

dias_uteis = dias[0:5] # Pega os índices 0 a 4 (Seg a Sex)
fim_semana = dias[5:] # Do índice 5 até o final da lista (Sab e Dom)
primeiros_tres = dias[:3] # Do iníncio até o índice 2 (Seg a Qua)

print(f"Dias úteis: ",dias_uteis)
print(f"Fim de Semana: ",fim_semana)
print(f"Primeiros 3 itens da lista: ",primeiros_tres)
