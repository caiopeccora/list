escola =[]

for i in range(3):
    alunos = {
        "nome": input("Digite o nome do aluno: "),
        "nota": int(input("Digite a nota do aluno: "))
    }
    escola.append(alunos)

print(escola)