def q_24():
    distancia = float(input("Digite qual a distância percorrida: "))
    print(f"Distância: {distancia}km")
    
    if distancia <= 200:
        preco = distancia * 0.50
        print(f"O preço da corrida será de {preco}")
    
    else:
        preco = distancia * 0.45
        print(f"A distancia da corrida é de {distancia}Km, então o preço será: {preco}")
