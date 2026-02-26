lista = [1, 2, 3, 4, 5, 8, 14, 64, 12, 53,]

def maior_numero(lista):
    maior = lista[0]
    for numero in lista:
        if numero > maior:
            maior = numero
    return maior

print(maior_numero(lista))