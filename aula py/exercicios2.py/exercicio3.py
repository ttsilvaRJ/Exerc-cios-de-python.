import math

numeros = [5, 3, "a", -2, 4]

for num in numeros:
    try:
        if not isinstance(num, int):
            raise TypeError(f"O valor '{num}' não é um número inteiro.")
        if num < 0:
            raise ValueError(f"Não é possível calcular fatorial de número negativo ({num}).")
        print(f"Fatorial de {num} = {math.factorial(num)}")

    except TypError as e:
        print(f"Erro: {e}")
    except ValueError as e:
        print(f"Erro: {e}")
    except Exception as e:
        print(f"Erro inesperado: {e}")