def q_59():
    maior = 0
    homens = 0
    soma_homens = 0
    mulher_jovem = 0
    
    continuar = "sim"
    
    while continuar == "sim":
        sexo = input("Sexo (M/F): ").lower()
        idade = int(input("Idade: "))
    
        if idade > maior:
            maior = idade
    
        if sexo == "m":
            homens += 1
            soma_homens += idade
    
        if sexo == "f":
            if mulher_jovem == 0 or idade < mulher_jovem:
                mulher_jovem = idade
    
        continuar = input("Continuar? (sim/não): ")
    
    if homens > 0:
        media = soma_homens / homens
    else:
        media = 0
    
    print("Maior:", maior)
    print("Homens:", homens)
    print("Mulher mais jovem:", mulher_jovem)
    print("Média homens:", media)