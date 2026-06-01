def q_32():
    import random
    escolha = input("Escolha um número entre 1 e 5: ")
    pc = random.randint(1, 5)
    print(pc)
    
    if escolha == pc:
        print("Você acertou!!")
        
    else:
        print("Você errou!")
    
