frase = input("Digite uma frase: ")

frase_n = ""

for letra in frase:
    if letra == "a":
        frase_n += "e"
    else:
        frase_n += letra

print(frase_n)
