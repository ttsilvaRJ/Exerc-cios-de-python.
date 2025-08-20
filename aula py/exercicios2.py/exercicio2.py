try:
    n1 = int(input("Digite o primeiro número: "))
    n2 = int(input("Digite o segundo número: "))

    resultado = n1 / n2
    print(f"Resultado da divisão: {resultado}")

except ZeroDivisionError:
    pint("Erro: Não é possível dividir por zero.")
except ValueError:
    print("Erro: Você deve digitar apenas números inteiros.")
except Exception as e:
    print(f"Ocorreu um erro: {e}")