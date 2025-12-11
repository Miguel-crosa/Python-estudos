# --------- Importações ----------------

import os
import time
import random

# -------- EXERCICIOS FACEIS ----------------------

# Calculadora de Média: Peça 3 notas de um aluno, calcule a média e imprima se ele foi "Aprovado" (Média >= 7) ou "Reprovado" (Média < 7).


def exercicio_media():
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
    if soma / 3 >= 7:
        print("Aprovado")
    else:
        print("Reprovado")
    input("\nPressione Enter para voltar...")


# Par ou Ímpar: Peça um número inteiro ao usuário e diga se ele é par ou ímpar.

def exercicio_par_impar():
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

        m = int(input("Digite 1 para continuar e 2 para voltar ao menu\n--> "))

        if m == 2:
            os.system('cls')
            break


# Conversor de Temperatura: Crie um script que pergunte a temperatura em Celsius e a converta para Fahrenheit.
# Fórmula: F = C * 1.8 + 32

def exercicio_temperatura():
    while True:
        os.system("cls")
        c = float(input("Qual a temperatura em Celcius\n--> "))
        f = c * 1.8 + 32
        os.system("cls")
        print(f" A temperatura em fahrenheit é de: {f}")
        time.sleep(2)
        pergunta = int(
            input("Digite 1 para continuar e 2 para voltar ao menu\n--> "))
        if pergunta == 2:
            os.system('cls')
            break


# -------- EXERCICIOS INTERMEDIARIOS ----------------------

# Tabuada: Peça um número e exiba a tabuada dele de 1 a 10 usando um loop.

def exercicio_tabuada():
    os.system('cls')
    numero = int(input("Digite um numero para fazer a tabuada: "))

    for i in range(1, 11):
        print(f"A tabuada do número {numero} é: {numero} x {i} = {numero * i}")

    input("\nPressione Enter para voltar...")
    os.system('cls')


# Contador de Vogais: Crie uma função que receba uma palavra (string) e retorne quantas vogais ela possui.

def exercicio_contador_vogais():
    os.system('cls')
    palavra = input("Digite uma palavra: ")

    vogais = "aeiouáéíóú"
    contador = 0
    for letra in palavra.lower():
        if letra in vogais:
            contador += 1

    print(f"A palavra '{palavra}' tem {contador} vogal(is)")
    input("\nPressione Enter para voltar...")
    os.system('cls')


# Maior da Lista: Crie uma lista com 5 números (pode pedir ao usuário ou definir fixa). Sem usar a função max(), crie uma lógica para encontrar e imprimir o maior número dessa lista.

def exercicio_maior_lista():
    os.system('cls')
    numeros = []

    print("Digite 5 números:")
    for i in range(5):
        num = float(input(f"Número {i+1}: "))
        numeros.append(num)

    maior = numeros[0]
    for num in numeros:
        if num > maior:
            maior = num

    print(f"\nMaior número: {maior}")
    input("\nPressione Enter para voltar...")
    os.system('cls')


# Jogo de Adivinhação: O computador escolhe um número aleatório entre 1 e 100 (use import random). O usuário tenta adivinhar. O programa deve dizer "Muito alto" ou "Muito baixo" até o usuário acertar.

def exercicio_adivinhacao():
    os.system('cls')
    print("Jogo de Adivinhação - Adivinhe um número entre 1 e 100")

    numero_secreto = random.randint(1, 100)
    tentativas = 0

    while True:
        tentativa = int(input("Digite seu palpite: "))
        tentativas += 1

        if tentativa > numero_secreto:
            print("Muito alto! Tente novamente.")
        elif tentativa < numero_secreto:
            print("Muito baixo! Tente novamente.")
        else:
            print(f"Parabéns! Você acertou em {tentativas} tentativas!")
            break

    input("\nPressione Enter para voltar...")
    os.system('cls')


# Contador de Palavras: Peça uma frase longa ao usuário. Crie um dicionário onde a chave é a palavra e o valor é o número de vezes que ela aparece na frase.

def exercicio_contador_palavras():
    os.system('cls')
    frase = input("Digite uma frase longa: ")

    palavras = frase.lower().replace('.', '').replace(
        ',', '').replace('!', '').replace('?', '').split()

    contador = {}
    for palavra in palavras:
        if palavra in contador:
            contador[palavra] += 1
        else:
            contador[palavra] = 1

    print("\nFrequência de palavras:")
    for palavra, freq in sorted(contador.items()):
        print(f"{palavra}: {freq}x")

    input("\nPressione Enter para voltar...")
    os.system('cls')


# -------- EXERCICIOS DIFICEIS ----------------------

# Validador de Senha: Crie uma função que verifique se uma senha é forte. Requisitos:
# Pelo menos 8 caracteres.
# Pelo menos uma letra maiúscula.
# Pelo menos um número.

def exercicio_validador_senha():
    os.system('cls')
    senha = input("Digite uma senha: ")

    requisitos = []
    if len(senha) >= 8:
        requisitos.append("✓ Mínimo 8 caracteres")
    else:
        requisitos.append("✗ Mínimo 8 caracteres")

    if any(c.isupper() for c in senha):
        requisitos.append("✓ Letra maiúscula")
    else:
        requisitos.append("✗ Letra maiúscula")

    if any(c.isdigit() for c in senha):
        requisitos.append("✓ Número")
    else:
        requisitos.append("✗ Número")

    print("\nResultado:")
    for req in requisitos:
        print(req)

    input("\nPressione Enter para voltar...")
    os.system('cls')


# -------- MENUS ----------------------

def menu_dificuldade():
    os.system('cls')
    print("=" * 50)
    print("ESCOLHA A DIFICULDADE")
    print("=" * 50)
    print("1 - Fácil")
    print("2 - Intermediário")
    print("3 - Difícil")
    print("0 - Sair")
    print("=" * 50)
    return input("Escolha: ").strip()


def menu_facil():
    os.system('cls')
    print("=" * 50)
    print("EXERCÍCIOS FÁCEIS")
    print("=" * 50)
    print("1 - Calculadora de Média")
    print("2 - Par ou Ímpar")
    print("3 - Conversor de Temperatura")
    print("0 - Voltar")
    print("=" * 50)
    return input("Escolha: ").strip()


def menu_intermediario():
    os.system('cls')
    print("=" * 50)
    print("EXERCÍCIOS INTERMEDIÁRIOS")
    print("=" * 50)
    print("1 - Tabuada")
    print("2 - Contador de Vogais")
    print("3 - Maior da Lista")
    print("4 - Jogo de Adivinhação")
    print("5 - Contador de Palavras")
    print("0 - Voltar")
    print("=" * 50)
    return input("Escolha: ").strip()


def menu_dificil():
    os.system('cls')
    print("=" * 50)
    print("EXERCÍCIOS DIFÍCEIS")
    print("=" * 50)
    print("1 - Validador de Senha")
    print("0 - Voltar")
    print("=" * 50)
    return input("Escolha: ").strip()


def perguntar_continuar():
    print("\n" + "=" * 50)
    print("O que deseja fazer?")
    print("=" * 50)
    print("1 - Fazer outro exercício")
    print("2 - Sair do programa")
    print("=" * 50)
    return input("Escolha: ").strip()


# -------- PROGRAMA PRINCIPAL ----------------------

def main():
    while True:
        escolha_dificuldade = menu_dificuldade()

        if escolha_dificuldade == "0":
            os.system('cls')
            print("Até logo!")
            break

        elif escolha_dificuldade == "1":
            while True:
                escolha_exercicio = menu_facil()

                if escolha_exercicio == "0":
                    break
                elif escolha_exercicio == "1":
                    exercicio_media()
                elif escolha_exercicio == "2":
                    exercicio_par_impar()
                elif escolha_exercicio == "3":
                    exercicio_temperatura()
                else:
                    os.system('cls')
                    print("Opção inválida!")
                    input("Pressione Enter...")

        elif escolha_dificuldade == "2":
            while True:
                escolha_exercicio = menu_intermediario()

                if escolha_exercicio == "0":
                    break
                elif escolha_exercicio == "1":
                    exercicio_tabuada()
                elif escolha_exercicio == "2":
                    exercicio_contador_vogais()
                elif escolha_exercicio == "3":
                    exercicio_maior_lista()
                elif escolha_exercicio == "4":
                    exercicio_adivinhacao()
                elif escolha_exercicio == "5":
                    exercicio_contador_palavras()
                else:
                    os.system('cls')
                    print("Opção inválida!")
                    input("Pressione Enter...")

        elif escolha_dificuldade == "3":
            while True:
                escolha_exercicio = menu_dificil()

                if escolha_exercicio == "0":
                    break
                elif escolha_exercicio == "1":
                    exercicio_validador_senha()
                else:
                    os.system('cls')
                    print("Opção inválida!")
                    input("Pressione Enter...")

        else:
            os.system('cls')
            print("Opção inválida!")
            input("Pressione Enter...")
            continue

        resposta = perguntar_continuar()
        if resposta == "2":
            os.system('cls')
            print("Até logo!")
            break


if __name__ == "__main__":
    main()
