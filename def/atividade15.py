def q_15():
    dias = int(input("Quantos dias você trabalhou no mês? "))
    
    horas = dias * 8
    salario = horas * 25
    
    print(f"Seu salário no mês é: R${salario:.2f}")