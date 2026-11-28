#Exemplo de alerta de temperatura do motor
temperatura_motor = float(input("Digite a temperatura do motor ()\n"))
if temperatura_motor > 85.0:
    print(f"Temperatura maior que o permitido, favor ligar a refrigeração")

print(f"Monitoramento concluído")

#----------------------------------------------------------------------------

temperatura_motor = float(input("Digite a temperatura do motor ()\n"))
alerta = temperatura_motor > 85.0

if alerta:
    print(f"Temperatura maior que o permitido, favor ligar a refrigeração")
print(f"Monitoramento concluído")
