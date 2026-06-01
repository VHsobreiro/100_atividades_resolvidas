def q_31():
    import random
    
    escolha = input("Escolha pedra, papel ou tesoura: ")
    pc = random.choice(["pedra", "papel", "tesoura"])
    print(pc)
    
    if escolha == pc:
        print("Empate")
    
    elif (escolha == "pedra" and pc == "tesoura") or \
         (escolha == "papel" and pc == "pedra") or \
         (escolha == "tesoura" and pc == "papel"):
         print("Você ganhou!!")
    
    else:
         print("Você perdeu!!")