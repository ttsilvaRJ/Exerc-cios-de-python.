import os

arquivo_nome = "texto.txt"

try:
    if not os.path.exists(arqivo_nome):
        raise FileNotFoundError(f"O arquivo '{arquivo_nome}' não foi encontrado no diretório.")

    with open(arquivo_nome, "r", encoding="utf-8") as arquivo:
        conteudo = arquivo.readlines()

    num_linhas = len(conteudo)
    num_palavras = sum(len(linha.split()) for linha in conteudo)

    print(f"Arquivo: {arquivo_nome}")
    print(f"Número de linhas: {num_linhas}")
    print(f"Número de palavras: {num_palavras}")

except FileNotFoundError as e:
    print(f"Erro: {e}")
except Exception as e:
    print(f"Ocorreu um erro: {e}")