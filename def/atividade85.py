def q_85():
    nomes = []
    sexos = []
    salarios = []
    
    
    for i in range(5):
    
        nome = input("Digite o nome: ")
        sexo = input("Digite o sexo (M/F): ")
        salario = float(input("Digite o salário: "))
    
        nomes.append(nome)
        sexos.append(sexo)
        salarios.append(salario)
    
    
    print("\nFuncionárias mulheres com salário acima de R$5000:")
    
    for i in range(5):
    
        if sexos[i] == "F" and salarios[i] > 5000:
    
            print("Nome:", nomes[i], "- Sexo:", sexos[i], "- Salário:", salarios[i])