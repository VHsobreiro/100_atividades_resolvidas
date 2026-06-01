def q_69():
    primeiro = int(input("Primeiro termo: "))
    razao = int(input("Razão: "))
    
    soma = 0
    termo = primeiro
    
    for i in range(10):
        print(termo)
    
        soma = soma + termo
    
        termo = termo + razao
    
    print("Soma =", soma)