escola =[]

for i in range(3):
    alunos = {
        "nome": input("Digite o nome do aluno: "),
        "nota": int(input("Digite a nota do aluno: "))
    }
    escola.append(alunos)

print(escola)

melhor_nota = 0
melhor_aluno = ""
for aluno in escola:
    if aluno["nota"] > melhor_nota:
        melhor_nota = aluno["nota"]
        melhor_aluno = aluno["nome"]
print("o melhor aluno é:", melhor_aluno)
    