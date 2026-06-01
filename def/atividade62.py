def q_62():
    contador = 0
    soma = 0
    idade_maior_21 = 0
    
    continuar = "s"
    
    while continuar == "s":
        idade = int(input("Idade: "))
    
        # 👉 FAÇA AQUI:
        idade += 1
        soma += idade
    
        if idade >= 21:
            idade_maior_21 += 1
    
        # contar quantas idades
        # somar idades
        # verificar se >= 21
    
        continuar = input("Quer continuar? (s/n): ").lower()
    
    
    print("Quantidade de idades:", contador)
    print("Média:", soma / idade)
    print("Pessoas com 21 ou mais:", idade_maior_21)
