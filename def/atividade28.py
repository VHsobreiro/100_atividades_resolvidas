def q_28():
    largura = float(input("Escreva a largura: "))
    comprimento = float(input("Escreva o comprimento: "))
    area = largura * comprimento
    
    if area < 100:
        print("Terreno Popular")
    
    elif area >= 100 and area <= 500:
        print("TERRENO MASTER")
    
    else:
        print("TERRENO VIP")