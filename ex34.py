palvra = input("Digite uma palavra: ")
vogal = "a e i o u"
évolgal = 0
for letra in palvra:
    if letra in vogal:
        évolgal += 1
print(évolgal)