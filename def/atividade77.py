def q_77():
    # cria o vetor
    nomes = []
    
    # repete 7 vezes
    for i in range(7):
    
        # lê um nome
        nome = input("Escreva o seu nome: ") 
    
        # adiciona no vetor
        
        nomes.append(nome)
    
    # mostra os nomes na ordem inversa
    for i in range(6 , -1, -1):
        
        print(nomes[i])