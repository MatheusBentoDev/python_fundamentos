def calcula_media(nota1,nota2,nota3):
    media_aluno = (nota1 + nota2 + nota3) / 3
    return media_aluno

nome_aluno = input("Qual o nome do aluno ?\n") 
nota_um = float(input("Qual a primeira nota do aluno ?\n"))
nota_dois = float(input("Qual a segunda nota do aluno ?\n")) 
nota_tres = float(input("Qual a terceira nota do aluno ?\n")) 

media = calcula_media(nota_um, nota_dois, nota_tres)

if media >= 7:
    print(f"A média do aluno {nome_aluno} é:  {media:.1f}")
    print(f"Aprovado! vá pra casa!")
else:
    print(f"Sua média foi: {media:.1f}\n")
    print(f"O aluno {nome_aluno} foi reprovado!")