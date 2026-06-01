def q_36():
    horas = float(input("Quantas horas de atividade no mês? "))
    
    # calcular pontos
    if horas <= 10:
        pontos = horas * 2
    
    elif horas <= 20:
        pontos = horas * 5
    
    else:
        pontos = horas * 10
    
    # calcular dinheiro
    dinheiro = pontos * 0.05
    
    print("Total de pontos:", pontos)
    print("Valor ganho: R$", dinheiro)