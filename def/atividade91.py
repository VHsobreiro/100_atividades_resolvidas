def q_91():
    def maior(a, b):
        if a > b:
            print("O maior número é: ", a)
        elif b > a:
            print("O maior número é: ", b)
        
        else:
            print("são iguais")
    
    n1 = int(input("Digite um número:"))
    n2 = int(input("Digite outro número:"))
    
    maior(n1, n2)