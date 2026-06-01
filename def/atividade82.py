def q_82():
    notas = []
    
    for i in range(10):
    
        nota = float(input("Digite a nota: "))
    
        notas.append(nota)
    
    
    soma = 0
    
    for i in range(10):
    
        soma += notas[i]
    
    media = soma / 10
    
    print("Média da turma:", media)
    
    
    contador = 0
    
    for i in range(10):
    
        if notas[i] > media:
    
            contador += 1
    
    print("Acima da média:", contador)
    
    
    maior = notas[0]
    
    for i in range(10):
    
        if notas[i] > maior:
    
            maior = notas[i]
    
    print("Maior nota:", maior)
    
    
    for i in range(10):
    
        if notas[i] == maior:
    
            print("posição:", i)