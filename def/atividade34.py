def q_34():
    peso = float(input("Digite seu peso (kg): "))
    altura = float(input("Digite sua altura (m): "))
    
    imc = peso / (altura ** 2)
    
    if imc <= 18.5:
        print("Abaixo do preço")
    
    elif imc > 18.5 and imc < 25:
        print("Peso ideal")
    
    elif imc > 25 and imc > 30:
        print("Sobrepeso")
    
    elif imc > 30 and imc < 40:
        print("Obesidade")
    
    else:
        print("Obesidade mórbida")