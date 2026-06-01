def q_37():
    salario = float(input("Digite o salário atual: "))
    genero = input("Digite o gênero (M/F): ")
    anos = int(input("Quantos anos na empresa: "))
    
    if genero == "F":
        if anos < 15:
            aumento = salario * 0.05
        elif anos <= 20:
            aumento = salario * 0.12
        else:
            aumento = salario * 0.23
    
    elif genero == "M":
        if anos < 20:
            aumento = salario * 0.03
        elif anos <= 30:
            aumento = salario * 0.13
        else:
            aumento = salario * 0.25
    
    else:
        print("Gênero inválido!")
        aumento = 0
    
    novo_salario = salario + aumento
    
    print("Novo salário:", novo_salario)
    
