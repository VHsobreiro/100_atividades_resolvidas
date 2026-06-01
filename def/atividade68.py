def q_68():
    
    mulheres = 0
    homens_mais_100 = 0
    
    soma_peso_mulheres = 0
    
    maior_peso_homens = 0
    
    
    for i in range(2):
        sexo = input("Sexo (M/F): ").lower()
        peso = float(input("Peso: "))
    
        if sexo == "f":
            mulheres += 1
            soma_peso_mulheres += peso
        
        if sexo == "m":
            if peso > 100:
                homens_mais_100 += 1
    
        if sexo == "m":
            if peso == 0 or peso > maior_peso_homens:
                maior_peso_homens = peso
                    
    print("Mulheres:", mulheres)
    print("Homens > 100Kg:", homens_mais_100)
    print("Média peso mulheres:", soma_peso_mulheres / mulheres)
    print("Maior peso homens:", maior_peso_homens)