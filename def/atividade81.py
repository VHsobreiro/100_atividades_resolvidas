def q_81():
    idades = []
    
    
    for i in range(8):
    
        idade = int(input("Digite a idade: "))
    
        idades.append(idade)
    
    soma = 0
    
    for i in range(8):
    
        soma += idades[i]
    
    media = soma / 8
    
    print("Média:", media)
    
    for i in range(8):
    
        if idades[i] > 25:
    
            print("posição:", i)
    
    maior = idades[0]
    
    for i in range(8):
    
        if idades[i] > maior:
    
            maior = idades[i]
    
    print("Maior idade:", maior)
    
    for i in range(8):
    
        if idades[i] == maior:
    
            print("posição da maior:", i)