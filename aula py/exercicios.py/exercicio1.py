import math
with open("tabuada9 .txt" , "w") as arquivo:
    for i in range(1, 11):
        linha = f""9 x {i} = {9 * i}\n"
        arquivo.write(linha)
print("Tabuada do 9 salva em tabuada9.txt")