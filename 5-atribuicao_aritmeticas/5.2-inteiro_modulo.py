# Definindo o valor das variáveis
total_sensores = int(input("Quantos sensores você tem?\n"))
CAPACIDADE_CAIXA = 12

#Quantas caixas completas podemos encher?
caixas_fechadas = total_sensores // CAPACIDADE_CAIXA

#Quantos sensores vão sobrar avulsos?
resto = total_sensores % CAPACIDADE_CAIXA
#Imprimindo os resultados
print(f"O total de caixas é:{caixas_fechadas} \n O resto é: {resto}")


