import math
from datetime import datetime

nome = input("Digite o nome: ")
rg = input("Digite o RG: ")
cpf = input("Digite o CPF: ")
ano_nasc = int(input("Digite o ano de nascimento: "))

ano_atual = datetime.now().year
idade = ano_aual - ano_nasc

with open("pessoa.txt", "w") as arquivo:
    arquivo.write(f"Nome: {nome}\n")
    arquivo.write(f"RG: {rg}\n")
    arquivo.write(f"CPF: {cpf}\n")
    arquivo.write(f"Ano de nascimento: {ano_nasc}\n")
    arquivo.write(f"Idade: {idade}\n")

print("Dados salvos em pessoa.txt")    