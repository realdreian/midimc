'''
Faixa de IMC	  Classificação
Abaixo de 18.5	 Abaixo do peso
De 18.5 até 24.9    Peso normal
De 25 até 29.9	  Sobrepeso
De 30 até 39.9	  Obesidade
Acima de 40	     Obesidade grave
'''



imc = float(input("Digite seu IMC: "))

if (imc) <= 18.5:
    print("Abaixo do peso")

elif (imc) <= 24.9:
    print("Peso normal")

elif (imc) <= 29.9:
     print("Sobrepeso")

elif (imc) <= 39.9:
    print("Obesidade")
    
else:
    print("Obesidade Grave!!")