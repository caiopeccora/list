numero1 = int(input("Digite o primeiro número: "))
numero2 = int(input("Digite o segundo número: "))

print("\nescolha uma opção:")
print("1 - adição")
print("2 - subtração")
print("3 - multiplicação")
print("4 - divisão")

opcao = int(input("ecolha uma opção: "))

if opcao == 1:
    resultado = numero1 + numero2
    print("Resultado da adição:", resultado)
elif opcao == 2:
    resultado = numero1 - numero2
    print("Resultado da subtração:", resultado)
elif opcao == 3:
    resultado = numero1 * numero2
    print("Resultado da multiplicação:", resultado)
elif opcao == 4:
    resultado = numero1 / numero2
    print("Resultado da divisão:", resultado)
