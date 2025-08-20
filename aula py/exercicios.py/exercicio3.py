linhas = []
with open("tabuada9.txt", "r") as arquivo:
    for linha in arquivo:
        linhas.append(linha.strip())

print("Conteúdo em lista: ")
print(linhas)        