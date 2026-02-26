frase = input("Digite uma frase: ")
espaco = " "
évolgal = 0
for letra in frase:
    if letra in espaco:
        évolgal += 1
print(évolgal)