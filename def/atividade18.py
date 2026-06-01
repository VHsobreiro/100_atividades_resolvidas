def q_18():
    nascimento = int(input("Digite qual a sua data de nascimento: "))
    idade = 2026 - nascimento
    
    if idade >= 16:
        print(f"Você tem {idade} anos, então pode votar!!")
    
    else:
        print("Não pode votar")