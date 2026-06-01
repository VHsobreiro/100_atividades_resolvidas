def q_93():
    def contador(inicio, fim, incremento):
    
        for i in range(inicio, fim +1, incremento):
            print(i, end=" ")
    
    inicio = int(input("Digite o inicio:"))
    fim = int(input("Digite o fim:"))
    incremento = int(input("Digite o incremento:"))
    
    contador(inicio, fim, incremento)