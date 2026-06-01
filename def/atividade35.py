def q_35():
    tipo = input("Tipo de carro (popular/luxo): ")
    dias = int(input("Quantos dias de aluguel: "))
    km = float(input("Quantos Km percorridos: "))
    
    if tipo == "popular":
        preco_dia = dias * 90
        if km <= 100:
           preco_km = km * 0.20
        else:
           preco_km = km * 0.10
    
        total = preco_km + preco_dia
        print(f"O valor fica: {total}")
    
    elif tipo == "luxo":
        preco_dia = dias * 150
        if km <= 200:
            preco_km = km * 0.30
        else:
            preco_km = km * 0.25
            
            total = preco_km + preco_dia
        print(f"O valor fica: {total}")
