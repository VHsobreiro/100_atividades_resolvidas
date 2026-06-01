def q_16():
    cigarros_por_dia = int(input("Quantos cigarros você fuma por dia: "))
    anos_fumando = int(input("Hà quantos anos você fuma: "))
    
    dias_totais = anos_fumando * 365
    
    total_cigarros = cigarros_por_dia * dias_totais
    
    minutos_perdidos = total_cigarros * 10
    
    dias_perdidos = minutos_perdidos / 1440
    
    print(f"A quantidade de dias perdidos é: {dias_perdidos:.2f}")