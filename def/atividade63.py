def q_63():
    contador = 0
    numero = 0
    menor = 0
    soma_numero = 0
    par = 0
    
    continuar = "s"
    
    while continuar == "s":
        numero = int(input("Digite um número: "))
        numero += 1
        soma_numero += numero
    
        if contador == 0 or numero < menor:
            menor = numero
    
        if numero % 2 == 0:
            par += 1
    
            continuar = input("Quer continuar? (s/n): ").lower()
    
    print("Soma:", numero)
    print("Menor valor:", menor)
    print("Média:", soma_numero / numero)
    print("Quantidade de pares:", par)
    
