def q_19():
    nota1 = float(input("Digite a primeira nota: "))
    nota2 = float(input("Digite a segunda nota: "))
    
    soma = nota1 + nota2
    media = soma / 2
    
    print(f"Média: {media}")
    
    if media >= 7:
        print(f"Você teve um bom desempenho!!")
        
    else:
        print("Você não foi bem, estude mais")