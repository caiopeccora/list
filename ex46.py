impares = []
pares = []
for i in range(1, 11):
    if i % 2 == 0:
        pares.append(i)
    else:
        impares.append(i)
print("Números pares:", pares)
print("Números ímpares:", impares)