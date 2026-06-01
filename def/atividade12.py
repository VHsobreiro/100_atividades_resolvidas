def q_12():
    preco = float(input("Digite o preço do produto: "))
    desconto = preco * 0.05
    preco_final = preco - desconto
    
    print(f"Com o desconto, o produto ficará por R${preco_final}")