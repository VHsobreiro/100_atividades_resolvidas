def q_45():
    inicio = int(input("Digite o primeiro valor: "))
    fim = int(input("Digite o último valor: "))
    incremento = int(input("Digite o incremento: "))
    
    numero = inicio
    
    if inicio < fim:
        while numero < fim:
            print(numero)
            numero += incremento
    
    else:
        while numero > fim:
            print(numero)
            numero -= incremento
        
    print("Acabou!!")