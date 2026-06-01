def q_13():
    salario = float(input("Digite o seu salário: "))
    aumento = salario * 0.15
    novo_salario = salario + aumento
    
    print(f"Com o aumento, o novo salário do funcionário será de R${novo_salario:.2f}")