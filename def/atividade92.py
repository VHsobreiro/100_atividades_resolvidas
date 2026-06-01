def q_92():
    def par_ou_impar(numero):
        if numero % 2 == 0:
            print("O numero é par")
        
        else:
            print("O numero é impar")
    
    n1 = int(input("Digite um número:"))
    
    par_ou_impar(n1)