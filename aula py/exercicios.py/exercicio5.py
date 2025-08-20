n1 = int(input("Digite o primeiro número: "))
n2 = int(input("Digite o segndo número: "))

soma = n1 + n2
sub = n1 - n2
mult = n1 * n2
div = n1 / n2 if n2 != 0 else "Divisão por zero não permirida"

with open("calculadora.txt", "w") as arquivo:
    arquivo.write(f"Soma: {soma}\n")
    arquivo.write(f"Subtração: {sub}\n")
    arquivo.write(f"Multiplicação: {mult}\n")
    arquivo.write(f"Divisão: {div}\n")

print("Resultado salvos em calculadora.txt")    