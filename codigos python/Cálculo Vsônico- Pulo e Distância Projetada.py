import os
import math
import time

#Cálculo do Vsônico
while True:
  print("Qual variável você gostaria de Calcular?\n")
  print("Para Cálculo do Percurso sônico (VS), digite:[1]")
  print("Para Cálculo do Percurso sônico (VS 1/2 pulo), digite:[2]")
  print("Para Cálculo do Pulo (P), digite:[3]")
  print("Para Cálculo da Distância Projetada, digite:[4]")
  print("Para Cálculo da Profundidade na 1ª Perna do (VS), digite:[5]")
  print("Para Cálculo da Profundidade na 2ª Perna do (VS), digite:[6]")
  print("Para Realizar Todos os Cálculos, digite:[7]\n")
  escolha=int(input("Digite a opção desejada:"))
  print("\n")

  while escolha < 1 or escolha > 7:
      print("Você digitou uma opção inválida, tente novamente.\n")
      print("Qual variável você gostaria de Calcular?\n")
      print("Para Cálculo do Percurso sônico (VS), digite:[1]")
      print("Para Cálculo do Percurso sônico (VS 1/2 pulo), digite:[2]")
      print("Para Cálculo do Pulo (P), digite:[3]")
      print("Para Cálculo da Distância Projetada, digite:[4]")
      print("Para Cálculo da Profundidade na 1ª Perna do (VS), digite:[5]")
      print("Para Cálculo da Profundidade na 2ª Perna do (VS), digite:[6]")
      print("Para Realizar Todos os Cálculos, digite:[7]\n")
      escolha = int(input("Digite a opção desejada:"))
      print("\n")

  else:
      if escolha == 1:
          E = float(input("Digite a espessura do Material da Peça (em mm): "))
          cos= float(input("Digite o ângulo do cabeçote (em Graus): "))
          rad_cos = math.radians(cos)
          VS = round(2*E / math.cos(rad_cos), 2)
          print("O Percurso sônico (VS) é de:", VS,"mm\n")
          time.sleep(2)

      if escolha == 2:
          E = float(input("Digite a Espessura do Material da Peça (em mm): "))
          cos= float(input("Digite o Ângulo do Cabeçote (em Graus): "))
          rad_cos = math.radians(cos)
          VS = round(E/ math.cos(rad_cos), 2)
          print("O Percurso sônico (VS de 1/2 Pulo) é de:", VS,"mm\n")
          time.sleep(2)

      if escolha == 3:
          E = float(input("Digite a Espessura do Material da Peça (em mm): "))
          tg = float(input("Digite o Ângulo do Cabeçote (em Graus): "))
          rad_tg = math.radians(tg)
          P = round(2*E*math.tan(rad_tg), 2)
          print("O Pulo (P) é de:", P,"mm\n")
          time.sleep(2)

      if escolha == 4:
          S = float(input("Digite o Percurso Sônico (VS) (em mm): "))
          sen = float(input("Digite o Ângulo do Cabeçote (em Graus): "))
          rad_sen = math.radians(sen)
          A = round(S*math.sin(rad_sen), 2)
          print("A Distância Projetada é de:", A,"mm\n")
          time.sleep(2)

      if escolha == 5:
          S = float(input("Digite o Percurso Sônico (VS) (em mm): "))
          cos = float(input("Digite o Ângulo do Cabeçote (em Graus): "))
          rad_cos = math.radians(cos)
          t_1 = round(S*math.cos(rad_cos), 2)
          print("A Profundidade da Descontinuidade é de:", t_1,"mm\n")
          time.sleep(2)

      if escolha == 6:
          E = float(input("Digite a espessura do Material da Peça (em mm): "))
          S = float(input("Digite o Percurso Sônico (VS) (em mm): "))
          cos = float(input("Digite o Ângulo do Cabeçote (em Graus): "))
          rad_cos = math.radians(cos)
          t_2 = round(2*E - S*math.cos(rad_cos), 2)
          print("A Profundidade da Descontinuidade é de:", t_2,"mm\n")
          time.sleep(2)

      if escolha == 7:
          E = float(input("Digite a Espessura do Material da Peça (em mm): "))
          angulo = float(input("Digite o Ângulo do Cabeçote (em Graus): "))
          rad = math.radians(angulo)

          vs_total = round(2 * E / math.cos(rad), 2)
          vs_meio = round(E / math.cos(rad), 2)
          pulo = round(2 * E * math.tan(rad), 2)
          dist_proj = round(vs_total * math.sin(rad), 2)
          profundidade_1 = round(vs_total * math.cos(rad), 2)
          profundidade_2 = round(2 * E - vs_total * math.cos(rad), 2)

          print(f"\nResultados de Todos os Cálculos:")
          print(f"VS Total: {vs_total} mm")
          print(f"VS Meio Pulo: {vs_meio} mm")
          print(f"Pulo: {pulo} mm")
          print(f"Distância Projetada: {dist_proj} mm")
          print(f"Profundidade na 1ª Perna: {profundidade_1} mm")
          print(f"Profundidade na 2ª Perna: {profundidade_2} mm\n")
          time.sleep(2)

  print("Deseja calcular novamente?")
  print("Para sim, digite:[1], Para Não, digite:[2].\n")
  escolha2=int(input("Digite a opção desejada: "))
  print("\n")

  while escolha2<1 or escolha2>2:
    print("Você digitou uma opção inválida, tente novamente.\n")
    print("Deseja calcular novamente?")
    print("Para sim, digite:[1], Para Não, digite:[2].\n")
    escolha2=int(input("Digite a opção desejada: "))
    print("\n")

  if escolha2==1:
    print("Reiniciando...")
    time.sleep(2)
    os.system("cls")  # Use "clear" se estiver no Linux/macOS
    continue

  elif escolha2==2:
    print("Obrigado por usar o programa!")
    time.sleep(5)
    break
