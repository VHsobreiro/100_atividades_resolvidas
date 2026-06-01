def q_25():
    a = float(input("Digite o primeiro segmento: "))
    b = float(input("Digite o segundo segmento: "))
    c = float(input("Digite o terceiro segmento: "))
    
    if a >= b + c:
        print("Não forma triângulo")
    
    elif b >= a + c:
        print("Não forma triângulo")
    
    elif c >= a + b:
        print("Não forma triângulo")
    
    else:
        print("Forma um triângulo")