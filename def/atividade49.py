def q_49():
    vezes = 1
    soma_par = 0
    soma_impar = 0
    
    while vezes <= 6:
        numero = int(input("Digite 1 numero inteiro: "))
        
        par = numero % 2 == 0
        impar = numero % 2 > 0
        soma_par += par
        soma_impar += impar
        vezes += 1
    
    print (f"A a quantidade de números pares é: {soma_par}, e de números ímpares é {soma_impar}")