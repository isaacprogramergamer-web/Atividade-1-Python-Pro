# 1. Criando um dicionário de palavras e significados

meme_dict = {
    "CRINGE": "Algo vergonhoso ou constrangedor",
    "STALKEAR": "Investigar a vida de alguém online",
    "VDD": "Abreviação da palavra verdade",
    "BISCOITAR": "Postar algo apenas para chamar a atenção",
    "HATER": "Pessoa que está constantemente criticando os outros",
    "VLW": "Abreviação da palavra valeu",
    "LOL": "Expressão utilizada para indicar risada",
    "FLOPAR": "Não alcançar o sucesso esperado",
    "BORA": "Abreviação de vamos embora",
    "TMJ": "Abreviação de tamo junto"
}

# Saudação e instruções

print("Bem-vindo ao Dicionário de Gírias!")
print("Descubra o significado das palavras modernas!")
print("Você pode pesquisar 5 palavras.")
print()

# Loop para pesquisar 5 palavras

for i in range(5):

    # 2. Obtendo a solicitação do usuário

    word = input("Digite uma palavra moderna: ").upper()

    # 3. Verificando se a palavra está no dicionário

    if word in meme_dict.keys():
        print("Significado:", meme_dict[word])
    else:
        print("Palavra não encontrada no dicionário.")

    print()

print("Obrigado por utilizar o dicionário!")
print("Até a próxima!")
