#Recebendo dados da pressão
pressao_bar = float(input("Digite a pressão do sistema hidráulico (bar):\n"))
if pressao_bar < 10.0:
    print(f"Pressão Baixa (Aguardando carga do compressor)")
elif pressao_bar <= 25.0:
    print(f"Pressão Normal (Sistema operando normalmente)")
elif pressao_bar <= 35.0:
    print(f"Pressão Alta (Corra para as colinas)")
else:
    print(f"Status: Parada de emergência! Pressão em nível crítico!")