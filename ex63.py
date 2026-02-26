n = int(input("Digite um número: "))

def impar_ou_par(n):
    if n % 2 == 0:
        return "Par"
    else:
        return "Ímpar"
    
print(impar_ou_par(n))