import os 
import time
while True:
  print("UNIVERSIDADE ESTÁCIO DE SÁ")
  print("Aluno: Douglas de Sousa Rezende")
  print("Matrícula: 202308601903")
  print("Professor: Magno Felipe de Holanda Barbosa Inacio Teixeira")
  print("Disciplina: Lógica de Programação")
  print("Data: 04/06/2024")
  print("\n")
  print("Hello World!!!")
  print("ATIVIDADE AVALIATIVA")
  print("______________________________________________________""\n")
  print("Para calculo do IMC, Digite [1]:""\n")
  print("Para gráfico consumo de água por dia, Digite [2]:""\n")

  escolha=float(input("Digite a opção desejada:"))
  print("\n")
  while escolha<1 or escolha>4:
    print("Você digitou uma opção inválida, tente novamente.""\n")
    print("Para calculo do IMC, Digite [1]:""\n")
    print("Para gráfico consumo de água por dia, Digite [2]:""\n")
    escolha=float(input("Digite a opção desejada:"))
    print("\n")

  else:

    if escolha == 1:
      print("Iniciando o calculo do IMC...""\n")
      time.sleep(1)
      peso = float(input("Digite seu peso:"))
      altura = float(input("Digite sua altura:"))

      imc= round(peso/(altura**2),2)

      if imc < 17:
        print("Seu IMC é de =",imc,"Considerado - ""MUITO ABAIXO DO PESO")

      elif imc>=17 and imc<18.5:
        print("Seu IMC é de =",imc,"Considerado - ""ABAIXO DO PESO")

      elif imc>=18.5 and imc<25:
        print("Seu IMC é de =",imc,"Considerado - ""PESO NORMAL")

      elif imc>=25 and imc<30:
        print("Seu IMC é de =",imc,"Considerado - ""SOBREPESO")

      elif imc>=30 and imc<35:
        print("Seu IMC é de =",imc,"Considerado - ""OBESIDADE GRAU 1")

      elif imc>=35 and imc<40:
        print("Seu IMC é de =",imc,"Considerado - ""OBESIDADE GRAU 2")

      else:
        print("Seu IMC é de =",imc,"Considerado - ""OBESIDADE GRAU 3 (MÓRBIDA)")
      print("\n")
      time.sleep(2)

    if escolha == 2:
      print("Iniciando o gráfico consumo de água por dia...""\n")
      time.sleep(1)
      import matplotlib.pyplot as plt

      def coletar_dados_usuario(nome_usuario):
          consumo_manha = float(input("Quantidade de mL consumidos de manhã: "))
          consumo_tarde = float(input("Quantidade de mL consumidos à tarde: "))
          consumo_noite = float(input("Quantidade de mL consumidos à noite: "))
          return [consumo_manha, consumo_tarde, consumo_noite]        

      nome_usuario1 = input("Digite o nome do usuário 1: ")
      dados_usuario1 = coletar_dados_usuario(nome_usuario1)
      print("\n")

      nome_usuario2 = input("Digite o nome do usuário 2: ")
      dados_usuario2 = coletar_dados_usuario(nome_usuario2)

      horarios = ['Manhã', 'Tarde', 'Noite']
      dados = {
          nome_usuario1: dados_usuario1,
          nome_usuario2: dados_usuario2
      }
      fig, ax = plt.subplots()

      largura_barra = 0.35
      x = range(len(horarios))

      ax.bar([i - largura_barra / 2 for i in x], dados[nome_usuario1], largura_barra, label=nome_usuario1)
      ax.bar([i + largura_barra / 2 for i in x], dados[nome_usuario2], largura_barra, label=nome_usuario2)

      ax.set_ylabel('Consumo de água (mL)')
      ax.set_title('Consumo de água por dia')
      ax.set_xticks(x)
      ax.set_xticklabels(horarios)
      ax.legend()
      plt.show()
      print("\n")
      time.sleep(2)


  print("Deseja Reiniciar o Programa?")
  print("Para sim, Digite:[1], Para Fechar o Programa, Digite:[2].")
  print("\n")
  escolha2=float(input("Digite a opção desejada: "))
  print("\n")
  while escolha2<1 or escolha2>2:
    print("Você digitou uma opção inválida, tente novamente.""\n")
    print("Deseja Reiniciar o Programa?")
    print("Para sim, Digite:[1], Para Fechar o Programa, Digite:[2].")
    print("\n")
    escolha2=float(input("Digite a opção desejada: "))
    print("\n")

  if escolha2==1:
    print("Reiniciando...")
    time.sleep(2)
    os.system("cls")
    continue
  elif escolha2==2:
    print("Obrigado por usar o programa, NÃO ESQUECE DO MEU 10 KKKK")
    time.sleep(5)
    break
