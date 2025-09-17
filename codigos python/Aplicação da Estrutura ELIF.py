#Calculo da idadde com condicional IF e ELSE

idade=int(input("Digite sua idade: "))
if idade>65:# impoe uma condição
  print("Você é idoso")
elif idade==65:# ELIF impoecodições intermediarias
  print("Você está na flor da idade")
elif idade==64:
  print("arrume a documentação para a aposentadoria")
else: # caso contrario
  print("Você não é jovem")