frase = (input("Digite uma frase: "))

if frase.endswith("fim."):  #tive que pesquisar o endswith 
    print("A frase termina com 'fim.'")
else:
    print("A frase não termina com 'fim.'")