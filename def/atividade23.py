def q_23():
    nome = input("Digite o seu nome: ")
    sexo = input("Digite o seu sexo: ")
    preco = float(input("Digite o valor das compras: "))
    
    desconto_mulher = preco * 0.13
    desconto_homem = preco * 0.05
    
    preco_final_mulher = preco - desconto_mulher
    preco_final_homem = preco - desconto_homem
    
    if sexo == "feminino":
        print(f"{nome}, valor final: {preco_final_mulher}")
    else:
         print(f"{nome}, valor final: {preco_final_homem}")