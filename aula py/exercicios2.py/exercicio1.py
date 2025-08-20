try:
    nome = input("Digite seu nome: ")

    if not nome.isalpha():
        raise ValueError("O nome deve conter apenas letras.")

    print(f"Nome válido: {nome}")

except ValueError as e:
    print(f"Error: {e}")
except Exception as e:
    print(f"Ocorreu um erro: {e}")