tem_ingresso = True
tem_documento = False
# Dupla validação com operador and
if tem_ingresso and tem_documento:
    print(f"Entrada Liberada no Show!")
else:
    print(f"Entrada Negada")


    # Com IF Aninhado
if tem_ingresso:
    if tem_documento:
        print(f"Entrada Liberada! Bom Show!")
    else:
        print(f"Apresente um documento com foto para entrar")
else:
    print(f"Você precisa comprar o ingresso primeiro!")