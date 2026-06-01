def q_58():
    contador = 0
    soma_idades = 0
    
    idade = int(input("Idade (999 para parar): "))
    
    while idade != 999:
        soma_idades += idade
        contador += 1
    
        idade = int(input("Idade (999 para parar): "))
    
    if contador > 0:
        media = soma_idades / contador
    else:
        media = 0
    
    print("Quantidade de alunos:", contador)
    print("Média de idade:", media)