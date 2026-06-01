def q_56():
    numero = int(input("Digite um número (1111 para parar): "))
    
    soma = 0
    
    while numero != 1111:
        soma += numero
        numero = int(input("Digite um número (1111 para parar): "))
    
    print("Soma total:", soma)