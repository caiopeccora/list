pessoa = {
    "nome": "Caio",
    "idade": 18,
    "cidade": "São Paulo"
}

profissao = input("Digite sua profissão: ")

pessoa["profissao"] = profissao

pessoa["idade"] = 37
pessoa.pop("cidade")
print(pessoa)

