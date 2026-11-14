#Cirando o statu dos sensores
grade_fechada = True
emergencia_desativada = True

#Ambas precisam ser True pra liberar o sistema
sistema_pronto = grade_fechada and emergencia_desativada
print(f"Sistema Liberado: {sistema_pronto}")