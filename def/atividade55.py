def q_55():
    import random
    
    numero = random.randint(1, 10)
    
    tentativas = 0
    
    while tentativas < 4:
        palpite = int(input("Tente adivinhar (1 a 10): "))
    
        if palpite == numero:
            print("Acertou papai!!")
    
            break
    
        else:
            print("Errou!!")
    
    
        tentativas += 1
