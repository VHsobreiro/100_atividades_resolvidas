def q_52():
    contador = 0
    
    soma = 0
    maior = 0
    mais_de_18 = 0
    menos_de_5 = 0
     
    while contador < 10:
        idade = int(input("Digite a idade: "))
        soma += idade
    
        if contador == 0:
            maior = idade
        elif idade > maior:
            maior = idade
    
        if idade > 18:
            mais_de_18 = idade
    
        if idade < 5:
            menos_de_5 = idade
        
        contador += 1
    
    print("Média:", soma / 10)
    print("Mais de 18:", mais_de_18)
    print("Menos de 5:", menos_de_5)
    print("Maior idade:", maior)