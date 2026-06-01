def q_78():
    numeros = []
    
    for i in range(15):
    
        numero = int(input("Digite um número: "))
    
        numeros.append(numero)  
    
    print(numeros)
    
    
    for i in range(15):
    
        if numeros[i] % 10 == 0: 
    
            print(i, end=" ")