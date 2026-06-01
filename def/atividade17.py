def q_17():
    velocidade = int(input("Digite qual a velocidade atual do carro: "))
    
    if velocidade > 80:
        excesso = velocidade - 80
        multa = excesso * 5
        print(f"Você tomou uma multa de R${multa}")
    
    else:
        print("Está tudo ok")