def q_33():
    valor_casa = float(input("Valor da casa: "))
    salario = float(input("Salário do comprador: "))
    anos = int(input("Quantos anos vai pagar: "))
    
    # calcular prestação mensal
    meses = anos * 12
    prestacao = valor_casa / meses
    
    if prestacao <= salario * 0.30:
        print("Impréstimo aceito")
    
    else:
        print("Impréstimo negado")