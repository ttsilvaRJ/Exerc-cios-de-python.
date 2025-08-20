nome = input("Digite o nome do aluno: ")
nota1 = float(input("Digite a primeira nota: "))
nota2 = float(input("Digite a segunda nota: "))

media = (nota1 + nota2) / 2
status = "Aprovado" if media >= 6 else "Rerovado"

with open("notas.txt", "w") as arquivo:
    arquivo.write(f"Aluno: {nome}\n")
    arquivo.write(f"Média: {media: .2f}\n")
    arquivo.write(f"Resultado: {status}\n")
pint("Dados salvos em notas.txt")