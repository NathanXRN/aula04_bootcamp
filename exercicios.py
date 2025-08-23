# 1. Crie uma lista com os números de 1 a 10 e use um loop para imprimir cada número elevado ao quadrado.

numeros = list(range(1, 11))

for numero in numeros:
    print(numero**2)

# 2. Dada a lista ["Python", "Java", "C++", "Javascript"], remova o item "C++" e adicione "Ruby".

lista = ["Python", "Java", "C++", "Javascript"]

lista.remove("C++")
lista.append("Ruby")

print(lista)

# 3. Crie um dicionário para armazenar informações de um livro, incluindo título, autor e ano de publicação. Imprima cada informação.

livro = {
    "Título"            : "Pai Rico Pai Pobre",
    "Autor"             : "Robert Kiyosaki",
    "Ano de publicação" : "1997"
}

for chave, valor in livro.items():
    print(f"{chave}: {valor}")

# 4. Escreva um programa que conta o número de ocorrências de cada caractere em uma string usando um dicionário.

def contar_caracteres(s):
    contagem = {}
    for caractere in s:
        contagem[caractere] = contagem.get(caractere, 0) + 1
    return contagem
print(contar_caracteres("engenharia de dados"))

# 5. Dada a lista ["maçã", "banana", "cereja"] e o dicionário {"maçã" : 0.45, "banana" : 0.30, "cereja" : 0.65}, calcule o preço total da lista
# de compras.

lista = ["maçã", "banana", "cereja"]

precos = {
    "maçã"   : 0.45,
    "banana" : 0.30,
    "cereja" : 0.65
}

total = 0

for item in lista:
    total += precos[item]

print(f"Preço total: {total}")

# 6. Eliminação de Duplicatas 
# Dada uma lista de emails, remover todos os duplicados.

emails = ['rogerio@gmail.com', 'lucas@gmail.com', 'barbara@gmail.com', 'lucas@gmail.com', 'barbara@gmail.com']

emails_unicos = list(dict.fromkeys(emails))

print(emails_unicos)

# 7. Filtragem de Dados
# Dada uma lista de idades, filtrar apenas aquelas que são maiores ou iguais a 18.

idades = [21, 24, 25, 45, 59, 80, 79, 54, 17, 15, 11, 8, 93]

idades_validas = []

for idade in idades:
    if idade > 18:
        idades_validas.append(idade)

print(idades_validas)

# 8. Ordenação Personalizada
# Dada uma lista de dicionários representando pessoas, ordená-las pelo nome.

pessoas = [
    {"nome" : "Reinaldo",  "idade" : 30},
    {"nome" : "Bianca",    "idade" : 27},
    {"nome" : "Francisco", "idade" : 32}
]

pessoas.sort(key = lambda pessoa: pessoa["nome"])

print(pessoas)

# 9. Agregação de Dados
# Dado um conjunto de números, calcular a média.
numeros = [10, 25, 34, 48, 75]

numeros_media = sum(numeros) / len(numeros)

print(numeros_media)

# 10. Divisão de dados em grupos 
# Dada uma lista de valores, dividir em duas listas: uma para valores pares e outra para ímpares.

valores = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

valores_pares   = [par for par in valores if par % 2 == 0]
valores_impares = [impares for impares in valores if impares % 2 == 1]
print(f"Pares: {valores_pares}")
print(f"Ímpares: {valores_impares}")

# 11. Atualização de Dados 
# Dada uma lista de dicionários representando produtos, atualizar o preço de um produto específico.

produtos = [
    {"id": 1, "nome": "Miojo", "preço": 2.99},
    {"id": 2, "nome": "Casa", "preço": 200000},
    {"id": 3, "nome": "Tijolos", "preço": 1200}
]

for produto in produtos:
    if produto["id"] == 2:
        produto["preço"] = 900000

print(produtos)

# 12. Fusão de Dicionários
# Dados dois dicionários, fundi-los em um único dicionário.

dicionario1 = {"miojo": 1, "arroz": 2}
dicionario2 = {"macarrão": 3, "feijão": 4}

novo_dicionario = dicionario1 | dicionario2

print(novo_dicionario)

# 13. Filtragem de Dados em Dicionário 
# Dado um dicionário de estoque de produtos, filtrar aqueles com quantidade maior que 0.

estoque = {"Teclado": 10, "Mouse": 0, "Monitor": 3, "CPU": 0}

estoque_disponivel = {produto: quantidade for produto, quantidade in estoque.items() if quantidade > 0}

print(estoque_disponivel)

# 14. Extração de Chaves e Valores 
# Dado um dicionário, criar listas separadas para suas chaves e valores.

dicionario = {"Jeep": 1, "Ford": 2, "Fiat": 3}

lista_chave = list(dicionario.keys())

lista_valor = list(dicionario.values())

print(f"Lista de Chaves: {lista_chave} ")
print(f"Lista de Valores: {lista_valor} ")

# 15. Contagem de Frequência de Itens
# Dada uma string, contar a frequência de cada caractere usando um dicionário.

texto = "engenharia de dados"

frequencia = {}

for letra in texto:
    frequencia[letra] = frequencia.get(letra, 0) + 1
    
print(frequencia)