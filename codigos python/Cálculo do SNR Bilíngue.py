import os
import time

# ============================
# Cálculo do SNR -
# ============================

while True:
    print("===== CÁLCULO DO SNR (Signal to Noise Ratio) =====\n")
    print("Este programa realiza o cálculo do SNR.")
    print("(This program calculates the SNR.)\n")
    print("Para realizar o cálculo, insira os seguintes dados:")
    print("(To perform the calculation, enter the following values:)\n")

    try:
        pico = float(input("Digite o valor do Pico de Sinal:\nEnter the Signal Peak value: "))
        print("\n")
        ruido_medio = float(input("Digite o valor do Ruído Médio (AVG) da Caixa Vermelha:\nEnter the Average Noise value (AVG) in the Red Box: "))
        print("\n")
        sinal_maximo = float(input("Digite o valor do Sinal Máximo (MAX) da Caixa Vermelha:\nEnter the Maximum Signal (MAX) in the Red Box: "))
    except ValueError:
        print("\nErro: Por favor, insira apenas números válidos.")
        print("(Error: Please enter valid numbers only.)\n")
        time.sleep(2)
        os.system("cls")  # Use "clear" no Linux/macOS

        continue

    if sinal_maximo - ruido_medio == 0:
        print("\nErro: O divisor (Sinal Máximo - Ruído Médio) é igual a zero.")
        print("(Error: The divisor (Maximum Signal - Average Noise) is zero.)")
        print("Verifique os valores inseridos.")
        print("(Please check the entered values.)\n")
        time.sleep(2)
        os.system("cls")
        continue
    else:
        snr = round((pico - ruido_medio) / (sinal_maximo - ruido_medio), 2)
        print(f"\nO valor calculado do SNR é: {snr}")
        print(f"(The calculated SNR value is: {snr})\n")
        time.sleep(2)

    print("Deseja realizar outro cálculo?")
    print("(Do you want to perform another calculation?)\n")
    print("Para sim, digite:[1] | Para não, digite:[2]")
    print("(Enter [1] for yes | Enter [2] for no)\n")

    try:
        escolha = int(input("Digite a opção desejada (Enter your choice): "))
    except ValueError:
        escolha = 0

    while escolha < 1 or escolha > 2:
        print("Opção inválida! Tente novamente.")
        print("(Invalid option! Please try again.)")
        try:
            escolha = int(input("Digite [1] para sim ou [2] para não: (Enter [1] for yes or [2] for no): "))
        except ValueError:
            escolha = 0
        print("\n")

    if escolha == 1:
        print("Reiniciando o programa...")
        print("(Restarting the program...)\n")
        time.sleep(2)
        os.system("cls")  # Use "clear" no Linux/macOS
        continue
    else:
        print("\n")
        print("Obrigado por utilizar o programa de cálculo do SNR!")
        print("(Thank you for using the SNR calculation program!)")
        time.sleep(3)
        break
