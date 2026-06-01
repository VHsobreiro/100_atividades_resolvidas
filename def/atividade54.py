def q_54():
    contador = 0
    
    
    soma_altura = 0
    
    mais_90kg = 0
    menos_50_menos_160 = 0
    mais_190_mais_100 = 0
    
    while contador < 7:
        peso = float(input("Peso: "))
        altura = float(input("Altura: "))
    
     
        soma_altura += altura
    
    
        if peso > 90:
            mais_90kg += 1
     
        if peso < 50 and altura < 1.60:
            menos_50_menos_160 += 1
    
    
    
        if altura > 1.90 and peso > 100:
            mais_190_mais_100 += 1
       
    
        contador += 1
    
    
    print("Média de altura:", soma_altura / 7)
    print("Mais de 90Kg:", mais_90kg)
    print("Menos de 50Kg e <1.60m:", menos_50_menos_160)
    print("Mais de 1.90m e >100Kg:", mais_190_mais_100)