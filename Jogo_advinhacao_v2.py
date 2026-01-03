# %%

import random
aleatorio = random.randint(1, 15)
cont=0
print("--- Bem-vindo ao Jogo de Adivinhação v2.0 ---")

while cont<3:
    try:
        chute = int(input("Digite um número entre 1 e 15: "))
    except ValueError:
        print("Entrada inválida! Por favor, digite apenas números inteiros.")

        continue
    if chute==aleatorio:
        print("Parabéns! Você acertou o número.")
        break
    elif chute>aleatorio:
        print("O número é menor que o seu chute.")
    else:
        print("O número é maior que o seu chute.")
    cont+=1

if cont==3:
    print("Suas tentativas acabaram. O número sorteado era:", aleatorio)

