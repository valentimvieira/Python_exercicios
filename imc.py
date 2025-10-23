massa = float(input("Digite o valor da massa (kg)"))
altura = float(input("Digite a sua altura (m)"))

imc = massa/altura **2
print("O seu é imc é {:.2f}" .format(imc))


if imc <17 :
    print("Muito abaixo do peso .")
elif imc >17 and imc <= 18.5:
    print("Abaixo do peso")
elif imc >18.5 and imc <= 25:
    print("Peso ideal")
elif imc >25 and imc <=30:
    print("Sobrepeso")
elif imc >30 and imc <=35:
    print("Obesidade")
elif imc >35 and imc <=40:
    print("Obesidade severa")
else:
    print("Obesidade Mórbida")
    