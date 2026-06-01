def q_94():
    def Fibonacci(qtd):
    
        primeiro = 1
        segundo = 1
    
        print(primeiro, end=" >> ")
        print(segundo, end=" >> ")
    
        for i in range(qtd - 2):
    
            novo = primeiro + segundo
    
            print(novo, end=" >> ")
    
            primeiro = segundo
            segundo = novo
    
        print("FIM")
    
    
    qtd = int(input("Quantos termos deseja mostrar? "))
    
    Fibonacci(qtd)