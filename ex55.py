pessoa = {
    "nome": "Caio",
    "idade": 18,
    "cidade": "São Paulo"
}

profissao = input("Digite sua profissão: ")

pessoa["profissao"] = profissao

pessoa["idade"] = 37
pessoa.pop("cidade")

if "email" in pessoa:
    print("existe email no dicionário")
else:
    print("não existe email no dicionário")
print(pessoa)

