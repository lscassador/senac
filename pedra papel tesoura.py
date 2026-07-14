jogador1 = input("V1: ")
jogador2 = input("V2: ")

if jogador1 == jogador2:
    print("Empate")

elif jogador1 == "pedra":
    if jogador2 == "tesoura":
        print("Jogador 1 Venceu")
    elif jogador2 == "papel":
        print("Jogador 2 Venceu")
    else:
        print("Opção inválida")

elif jogador1 == "papel":
    if jogador2 == "pedra":
        print("Jogador 1 Venceu")
    elif jogador2 == "tesoura":
        print("Jogador 2 Venceu")
    else:
        print("Opção inválida")


elif jogador1 == "tesoura":
    if jogador2 == "papel":
        print("Jogador 1 Venceu")
    elif jogador2 == "pedra":
        print("Jogador 2 Venceu")
    else:
        print("Opção inválida")



