#FATOR DE CORREÇÃO EZEDDY
#VARIÁVEIS
import time
import os
Titanio=2000 #valor em mV, 80%
Inconel=1400 #valor em mV, 56%
Rene95=1800 #valor em mV, 72%
Rene65=1700 #valor em mV, 68%
while True:
  print("Por qual material você deseja iniciar a conversão?""\n")
  print("Para Titanio digite [1]""\n""Para Inconel digite [2]""\n" "Para Rene95 digite [3]""\n""Para Rene65 digite [4]""\n")

  Material1=int(input("Digite a opção desejada:"))
  print("\n")
  while Material1<1 or Material1>4:
    print("Opção inválida, digite novamente""\n")
    Material1=int(input("Digite a opção desejada:"))
    print("\n")
    
  print("Para qual material você deseja o fator de correção?""\n")
  print("Para Titanio digite [1]""\n""Para Inconel digite [2]""\n" "Para Rene95 digite [3]""\n""Para Rene65 digite [4]""\n")

  material2=int(input("Digite a opção desejada:"))
  print("\n")
  while material2<1 or material2>4:
    print("Opção inválida, digite novamente""\n")
    material2=int(input("Digite a opção desejada:"))
    print("\n")
  
#Codigo para 1° entrada iniciando com Titanio
  if Material1==1 and material2==1:
    print("Você escolheu Titanio para Titanio, não há necessidade de fator de correção""\n")
  if Material1==2 and material2==2:
    print("Você escolheu Inconel para Inconel, não há necessidade de fator correção""\n")
  if Material1==3 and material2==3:
    print("Você escolheu Rene95 para Rene95, não há necessidade de fator correção""\n")
  if Material1==4 and material2==4:
    print("Você escolheu Rene65 para Rene65, não há necessidade de fator correção""\n")
  if Material1==1 and material2==2:
    print("A nova porcetagem de amplitude deve ser de:",Inconel*80/Titanio,"% ou 1400mV""\n")
  if Material1==1 and material2==3:
    print("A nova porcetagem de amplitude deve ser de:",Rene95*80/Titanio, "% ou 1800mV""\n")
  if Material1==1 and material2==4:
    print("A nova porcetagem de amplitude deve ser de:",Rene65*80/Titanio,"% ou 1700mV""\n")
#Codigo para 1° entrada iniciando com Inconel
  if Material1==2 and material2==1:
    print("A nova porcetagem de amplitude deve ser de:",Titanio*56/Inconel, "% ou 2000mV""\n")
  if Material1==2 and material2==3:
    print("A nova porcetagem de amplitude deve ser de:",Rene95*56/Inconel,"% ou 1800mV")
  if Material1==2 and material2==4:
    print("A nova porcetagem de amplitude deve ser de:",Rene65*56/Inconel, "% ou 1700mV""\n")
#Codigo para 1° entrada iniciando com Rene95
  if Material1==3 and material2==1:
    print("A nova porcetagem de amplitude deve ser de:",Titanio*72/Rene95, "% ou 2000mV""\n")
  if Material1==3 and material2==2:
    print("A nova porcetagem de amplitude deve ser de:",Inconel*72/Rene95, "% ou 1400mV""\n")
  if Material1==3 and material2==4:
    print("A nova porcetagem de amplitude deve ser de:",Rene65*72/Rene95, "% ou 1700mV""\n")
#Codigo para 1° entrada iniciando com Rene65
  if Material1==4 and material2==1:
    print("A nova porcetagem de amplitude deve ser de:",Titanio*68/Rene65, "% ou 2000mV""\n")
  if Material1==4 and material2==2:
    print("A nova porcetagem de amplitude deve ser de:",Inconel*68/Rene65, "% ou 1400mV""\n")
  if Material1==4 and material2==3:
    print("A nova porcetagem de amplitude deve ser de:",Rene95*68/Rene65, "% ou 1800mV""\n")
#A partir daqui é código para reeniciar o programa.
  print("Deseja calcular novamente?")
  print("Para sim, digite:[1], Para Não, digite:[2].")
  print("\n")
  escolha2=int(input("Digite a opção desejada: "))
  print("\n")
  while escolha2<1 or escolha2>2:
    print("Você digitou uma opção inválida, tente novamente.""\n")
    print("Deseja calcular novamente?")
    print("Para sim, digite:[1], Para Não, digite:[2].")
    print("\n")
    escolha2=int(input("Digite a opção desejada: "))
    print("\n")

  if escolha2==1:
    print("Reiniciando...""\n")
    time.sleep(2)
    os.system("cls")
    continue
  elif escolha2==2:
    print("Obrigado por usar o programa!")
    time.sleep(5)
    break
    
  