def q_21():
    ano = int(input("Digite um ano: "))
    
    if ano % 4 == 0:
        print("O ano é bissexto")
        
    elif ano % 100 == 0:
        print("O ano não é bissexto")
        
    elif ano % 400 == 0:
        print("O ano é bissexto")
        
    else:
        print("Não é bissexto")
        
