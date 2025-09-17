#Cálculo da Refração e Lei de Snell
import os
import math
import time
while True:
  print("Qual variável você gostaria de Calcular?""\n")
  print("Para Velocidade da Água, digite:[1]")
  print("Para Velocidade do Material da Peça, digite:[2]")
  print("Para Ângulo de Incidência, digite:[3]")
  print("Para Ângulo de Refração, digite:[4]""\n ")

  escolha=int(input("Digite a opção desejada:"))
  print("\n")
  while escolha<1 or escolha>4:
    print("Você digitou uma opção inválida, tente novamente.""\n")
    print("Qual variável você gostaria de calcular?""\n")
    print("Para Velocidade da Água, Digite:[1]")
    print("Para Velocidade do Material da Peça, Digite:[2]")
    print("Para Ângulo de Incidência, Digite:[3]")
    print("Para Ângulo de Refração, Digite:[4]""\n ")
    escolha=int(input("Digite a opção desejada:"))
    print("\n")

  else:
    if escolha==1:
      V2 =float(input("Digite a Velocidade do Material da Peça: "))#velocidade do meio 2
      i =float(input("Digite o ângulo de incidência indicado no ESM: "))#angulo incidente
      R =float(input("Digite o ângulo de Refração: "))#angulo de refração
      rad_i=math.radians(i)
      rad_r=math.radians(R)
      V1=round(V2*(math.sin(rad_i))/math.sin(rad_r),2)
      print("A velocidade do Material da Peça:",V1)
      print("\n")
      time.sleep(2)

    if escolha==2:
      V1 =float(input("Digite a Velocidade da Água: "))#velocidade do meio 1
      i =float(input("Digite o ângulo de incidência indicado no ESM: "))#angulo incidente
      R =float(input("Digite o ângulo de Refração: "))
      rad_i=math.radians(i)
      rad_r=math.radians(R)
      V2=round(V1*(math.sin(rad_r))/math.sin(rad_i),2)
      print("A velocidade do Material da Peça deverá ser de:",V2)
      print("\n")
      time.sleep(2)

    if escolha==3:
      V1 =float(input("Digite a Velocidade do meio 1?: "))#velocidade do meio acoplante
      V2 =float(input("Digite a Velocidade do meio 2?: "))#velocidade do meio Ensaiado
      R =float(input("Digite o ângulo de Refração: "))#angulo de refração
      rad = math.radians(R)
      i =((V1*(math.sin(rad)))/V2)#angulo de incidente
      inverso = math.asin(i)
      graus = round(math.degrees(inverso),2)
      print("O ângulo de incidência é: ",graus,"°")
      print("\n")
      time.sleep(2)

    if escolha==4:
      V1 =float(input("Digite a Velocidade do meio 1: "))#velocidade do meio 1
      V2 =float(input("Digite a Velocidade do meio 2: "))#velocidade do meio 2
      i =float(input("Digite o ângulo de incidência: "))#angulo incidente
      rad = math.radians(i)
      R = ((V2*(math.sin(rad)))/V1)#angulo de refração
      inverso = math.asin(R)
      graus = round(math.degrees(inverso),2)
      print("O ângulo de refração é: ", graus,"°")
      time.sleep(2)
      print("\n")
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
    print("Reiniciando...")
    time.sleep(2)
    os.system("cls")
    continue
  elif escolha2==2:
    print("Obrigado por usar o programa!")
    time.sleep(5)
    break