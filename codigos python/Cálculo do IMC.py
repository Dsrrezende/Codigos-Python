# calculo do IMC
peso=float(input("Digite seu peso: "))
altura=float(input("Digite sua altura: "))
imc=round(peso/altura**2,2)
if imc<18.5:
  print("Seu imc é de =",imc,"Kg ""abaixo do peso")
elif imc>=18.5 and imc<25:
  print("Seu imc é de =",imc,"Kg ""peso normal")
elif imc>=25 and imc<30:
  print("Seu imc é de =",imc,"Kg ""Sobrepeso")
elif imc>=30 and imc<35:
  print("Seu imc é de =",imc,"Kg ""Obesidade grau 1")
elif imc>=35 and imc<40:
  print("Seu imc é de =",imc,"Kg ""Obesidade grau 2")
else:
  print("Seu imc é de =",imc,"Kg ""Obesidade grau 3")
  