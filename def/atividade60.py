def q_60():
    maior = 0
    nome_velho = ""
    
    idade_mulher = 0
    nome_mulher = ""
    
    soma = 0
    total = 0
    
    h30 = 0
    m18 = 0
    
    c = "s"
    
    while c == "s":
        nome = input("Nome: ")
        idade = int(input("Idade: "))
        sexo = input("Sexo (M/F): ")
    
        total += 1
        soma += idade
    
        if idade > maior:
            maior = idade
            nome_velho = nome
    
        if sexo == "f" and (idade_mulher == 0 or idade < idade_mulher):
            idade_mulher = idade
            nome_mulher = nome
    
        if sexo == "m" and idade > 30:
            h30 += 1
    
        if sexo == "f" and idade < 18:
            m18 += 1
    
        c = input("Continuar? (s/n): ")
    
    media = soma / total if total > 0 else 0
    
    print("Mais velho:", nome_velho)
    print("Mulher mais jovem:", nome_mulher)
    print("Média:", media)
    print("Homens >30:", h30)
    print("Mulheres <18:", m18)