#Solicitando CPF ao usuário
cpf = input("Digite o seu CPF: \n")

 #Realizando a remoção do "." e traço "-"  e armazenando o CPF limpo

cpf_limpo = cpf.replace(".","").replace("-","")

#Apresentando o resultado do cpf limpo

print(f"CPF Limpo: {cpf_limpo}")

