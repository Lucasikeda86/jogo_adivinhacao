import random

numero1 = random.randint(1, 100)
numero2 = random.randint(1, 100)
numero3 = random.randint(1, 100)

escolha1 = int(input("Escolha o primeiro número de 1 a 100: "))
escolha2 = int(input("Escolha o segundo número de 1 a 100: "))
escolha3 = int(input("Escolha o terceiro número de 1 a 100: "))

while ((escolha1 != numero1) or (escolha2 != numero2) or (escolha3 != numero3)):
    if (escolha1 == numero1):
            x = "ACERTOU"
    while (escolha1 != numero1):
        if ((escolha1 - numero1 <= 5) and (escolha1 - numero1 > 0) or (escolha1 - numero1 >= -5) and (escolha1 - numero1 < 0)):
            x = "Muito quente"
        elif ((escolha1 - numero1 <= 10) and (escolha1 - numero1 > 5) or (escolha1 - numero1 >= -10) and (escolha1 - numero1 < 5)):
            x = "Quente"
        elif ((escolha1 - numero1 <= 15) and (escolha1 - numero1 > 10) or (escolha1 - numero1 >= -15) and (escolha1 - numero1 < 10)):
            x = "Morno"
        elif ((escolha1 - numero1 <= 20) and (escolha1 - numero1 > 15) or (escolha1 - numero1 >= -20) and (escolha1 - numero1 < 15)):
            x = "Frio"
        else:
            x = "Gelado"
        break

    if (escolha1 - numero1 > 0):
        a = "para esquerda"
    elif (escolha1 - numero1 < 0):
        a = "para direita"
    else:
        a = ""

    if (escolha2 == numero2):
            y = "ACERTOU"
    while (escolha2 != numero2):
        if ((escolha2 - numero2 <= 5) and (escolha2 - numero2 > 0) or (escolha2 - numero2 >= -5) and (escolha2 - numero2 < 0)):
            y = "Muito quente"
        elif ((escolha2 - numero2 <= 10) and (escolha2 - numero2 > 5) or (escolha2 - numero2 >= -10) and (escolha2 - numero2 < 5)):
            y = "Quente"
        elif ((escolha2 - numero2 <= 15) and (escolha2 - numero2 > 10) or (escolha2 - numero2 >= -15) and (escolha2 - numero2 < 10)):
            y = "Morno"
        elif ((escolha2 - numero2 <= 20) and (escolha2 - numero2 > 15) or (escolha2 - numero2 >= -20) and (escolha2 - numero2 < 15)):
            y = "Frio"
        else:
            y = "Gelado"
        break

    if (escolha2 - numero2 > 0):
        b = "para esquerda"
    elif (escolha2 - numero2 < 0):
        b = "para direita"
    else:
        b = ""

        if (escolha3 == numero3):
            z = "ACERTOU"
    while (escolha3 != numero3):
        if ((escolha3 - numero3 <= 5) and (escolha3 - numero3 > 0) or (escolha3 - numero3 >= -5) and (escolha3 - numero3 < 0)):
            z = "Muito quente"
        elif ((escolha3 - numero3 <= 10) and (escolha3 - numero3 > 5) or (escolha3 - numero3 >= -10) and (escolha3 - numero3 < 5)):
            z = "Quente"
        elif ((escolha3 - numero3 <= 15) and (escolha3 - numero3 > 10) or (escolha3 - numero3 >= -15) and (escolha3 - numero3 < 10)):
            z = "Morno"
        elif ((escolha3 - numero3 <= 20) and (escolha3 - numero3 > 15) or (escolha3 - numero3 >= -20) and (escolha3 - numero3 < 15)):
            z = "Frio"
        else:
            z = "Gelado"
        break

    if (escolha3 - numero3 > 0):
        c = "para esquerda"
    elif (escolha3 - numero3 < 0):
        c = "para direita"
    else:
        c = ""

    print("({} {}, {} {}, {} {})\n".format(x, a, y, b, z, c))

    escolha1 = int(input("Escolha o primeiro número de 1 a 100: "))
    escolha2 = int(input("Escolha o segundo número de 1 a 100: "))
    escolha3 = int(input("Escolha o terceiro número de 1 a 100: "))

print(f"[{numero1}, {numero2}, {numero3}]")
print("ACERTOU!")