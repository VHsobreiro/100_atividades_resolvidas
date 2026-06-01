def q_83():
    import random
    
    vetor = []
    
    
    for i in range(20):
        numero_sorteado = random.randint(0, 99)
        vetor.append(numero_sorteado)
    
    print("Números gerados:")
    print(vetor)
    
    vetor.sort()
    
    print("Números em ordem crescente:")
    print(vetor)