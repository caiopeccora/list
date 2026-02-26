frase = input("Digite uma frase: ")

def contar_cossoantes(frase):
    consoantes = "bcdfghjklmnpqrstvwxyz"
    contador = 0
    for letra in frase:
        if letra in consoantes:
            contador += 1
    return contador

print(contar_cossoantes(frase))