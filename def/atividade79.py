def q_79():
    numeros = []
    
    
    for i in range(10):
    
        numero = int(input("Digite um número: "))
    
        numeros.append(numero)
    
    
    print("\nNúmeros pares:")
    
    for i in range(10):
        if numeros[i] % 2 == 0:
    
            print(numeros[i], "na posição", i)
