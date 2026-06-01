def q_29():
    nome = input("Digite o nome do funcionário: ")
    salario = float(input("Digite o salário do funcionário: "))
    anos = float(input("Digite há quantos anos o funcionário está na empresa: "))
    
    if anos <= 3:
        aumento = 0.03 * salario
    
    elif anos <= 10:
        aumento = 0.125 * salario
    
    else:
        aumento = 0.20 * salario
    
    novo_salario = salario + aumento
    
    print(f"Com o aumento o salário fica: {novo_salario}")
