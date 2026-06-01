def q_80():
    import random
    contador = 0
    numeros = []
    
    for i in range(30):
        numero = random.randint(1, 15)
    
        numeros.append(numero)
    
    chave = int(input('Digite a chave: '))
    
    for i in range(30):
        if numeros[i] == chave:
            print("posição:", i)
            contador += 1
    
    print("Apareceu", contador, "vezes")