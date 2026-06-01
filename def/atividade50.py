def q_50():
    import random
    
    contador = 0
    acima_de_5 = 0
    divisivel_por_3 = 0
    
    
    while contador < 20:
        numero = random.randint(1, 10) 
        print(numero)
    
        if numero > 5:
            acima_de_5 += 1
    
        if numero % 3 == 0:
            divisivel_por_3 += 1
    
        
        contador += 1
    
    print("Quantidade acima de 5:", acima_de_5)
    print("Quantidade divisíveis por 3:", divisivel_por_3)
     