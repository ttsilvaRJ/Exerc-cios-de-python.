import os

try:
    nome = input("Digite seu nome completo: ").strip()

    if not nome.replace(" ", "").isalpha():
        raise ValueErrr("O nome deve conter apenas letras e espaçoes.")

    nome_formatado = " ".join([parte.capitalize() for parte in nome.split()])

    arquivo_nome = "nome_formatado.txt"

    with open(arquivo_nome, "w", encoding="utf-8") as arquivo:
        arquivo.write(f"Nome formatado: {nome_formatado}\n")
    
    if not os.path.exists(arquivo_nome):
        raise FileNotFoundError("O arqivo não foi criado orretamente.")

    print(f"Nome salvo com sucesso em '{arquivo_nome}'!")

except ValeError as e:
    print(f"Erro de validação: {e}")
except FileNotFoundError as e:
    print(f"Erro de arquivo: {e}")
except Exception as e:
    print(f"Ocorreu um erro inesperado: {e}")