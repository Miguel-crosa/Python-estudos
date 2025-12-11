# --------- Importações ----------------

import os
import time

# -------- EXERCICIOS FACEIS ----------------------

# Calculadora de Média: Peça 3 notas de um aluno, calcule a média e imprima se ele foi "Aprovado" (Média $\ge$ 7) ou "Reprovado" (Média < 7).

n = 0
soma = 0

while True:
    n += 1
    k = float(input(f"Digite sua {n}° prova\n--> "))
    soma += k
    if n == 3:
        break

os.system('cls')
print(f"Media = {soma / 3}")

# Par ou Ímpar: Peça um número inteiro ao usuário e diga se ele é par ou ímpar.
time.sleep(2)
os.system('cls')
print("Calculador de par ou impar")

while True:
    j = int(input("Digite o numero inteiro desejado\n--> "))
    if j % 2 == 0:
        os.system('cls')
        print(f"-- {j} Par --")
    else:
        os.system('cls')
        print(f"-- {j} Impar --")

    m = int(input("Digite 1 para continuar e 2 para encerrar\n--> "))

    if m == 2:
        os.system('cls')
        break

# Conversor de Temperatura: Crie um script que pergunte a temperatura em Celsius e a converta para Fahrenheit.
# Fórmula: F = C * 1.8 + 32

while True:
    os.system("cls")
    c = float(input("Qual a temperatura em Celcius\n--> "))
    f = c * 1.8 + 32
    os.system("cls")
    print(f" A temperatura em fahrenheit é de: {f}")
    time.sleep(2)
    pergunta = int(input("Digite 1 para continuar e 2 para encerrar\n--> "))
    if pergunta == 2:
        break


# ----------------------------------------FIM DOS EXERCICIOS FACEIS-------------------------------------------


# --------------------------------------------Exercicios Intermediarios--------------------------------------------------------------

# Tabuada: Peça um número e exiba a tabuada dele de 1 a 10 usando um loop.
numero = int(input("Digite um numero para fazer a tabuada: "))

for i in range(11):
    print(f"A tabuada do número {numero} é: {numero} x {i} = {numero * i}")

# Contador de Vogais: Crie uma função que receba uma palavra (string) e retorne quantas vogais ela possui.

# Maior da Lista: Crie uma lista com 5 números (pode pedir ao usuário ou definir fixa). Sem usar a função max(), crie uma lógica para encontrar e imprimir o maior número dessa lista.

# Jogo de Adivinhação: O computador escolhe um número aleatório entre 1 e 100 (use import random). O usuário tenta adivinhar. O programa deve dizer "Muito alto" ou "Muito baixo" até o usuário acertar.

# Contador de Palavras: Peça uma frase longa ao usuário. Crie um dicionário onde a chave é a palavra e o valor é o número de vezes que ela aparece na frase.

# Validador de Senha: Crie uma função que verifique se uma senha é forte. Requisitos:

# Pelo menos 8 caracteres.

# Pelo menos uma letra maiúscula.

# Pelo menos um número.
