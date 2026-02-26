termos = 11

primeiro = 0
segundo = 1

for i in range(termos):
    print(primeiro, end=" ")
    
    soma = primeiro + segundo
    primeiro = segundo
    segundo = soma
    
