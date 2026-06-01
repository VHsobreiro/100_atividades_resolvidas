def q_57():
    soma_homens = 0
    soma_mulheres = 0
    
    continuar = "s"
    
    while continuar == "s":
        salario = float(input("Salário: "))
        sexo = input("Sexo (M/F): ")
    
        if sexo == "M":
            soma_homens += salario   
        
        if sexo == "F":
            soma_mulheres += salario
    
        continuar = input("Quer continuar? (s/n): ")
    
    print("Total pago aos homens:", soma_homens)
    print("Total pago às mulheres:", soma_mulheres)