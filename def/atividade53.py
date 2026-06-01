def q_53():
    contador = 0
    
    soma_idade = 0
    soma_idade_homens = 0
    homem = 0
    mulher = 0
    mulher_mais_de_20 = 0
    
     
    while contador < 5:
        sexo = (input("Digite o seu sexo: "))
        idade = int(input("Digite a idade: "))
    
        soma_idade += idade
    
    
        if sexo == "masculino":
            homem += 1
            soma_idade_homens += idade
    
        if sexo == "feminino":
            mulher += 1
    
        if idade > 20 and sexo == "feminino":
            mulher_mais_de_20 += 1
    
    
        
        contador += 1
    
    print("Quantidade de homens:", homem)
    print("Quantidade de mulheres:", mulher)
    print("Média de idade:", soma_idade / 5 )
    print("Média de idade dos homens:", soma_idade_homens / homem )
    print("Mulheres com mais de 20 anos:", mulher_mais_de_20)
