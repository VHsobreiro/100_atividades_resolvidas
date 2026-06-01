def q_14():
    dias = int(input("Quantos dias o carro foi alugado? "))
    km = float(input("Quantos km foram percorridos? "))
    
    preco = (dias * 90) + (km * 0.20)
    
    print(f"O total a pagar é: R${preco:.2f}")