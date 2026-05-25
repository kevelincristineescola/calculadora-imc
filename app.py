
# Solicita o peso do usuário em quilogramas e converte a resposta para um número decimal (float)
peso = float(input("Digite o seu peso em kg (ex: 70.5): "))

# Solicita a altura do usuário em metros e também a converte para um número decimal (float)
altura = float(input("Digite a sua altura em metros (ex: 1.75): "))

# Calcula o IMC dividindo o peso pela altura elevada ao quadrado
imc = peso / (altura ** 2)

# Exibe o valor do IMC na tela, formatando o número para ter apenas duas casas decimais
print(f"\nSeu IMC é: {imc:.2f}")

# Inicia a estrutura condicional para classificar o IMC do usuário
if imc < 18.5:
    # Se o IMC for menor que 18.5, exibe que o usuário está abaixo do peso
    print("Classificação: Abaixo do peso")

elif imc >= 18.5 and imc < 25:
    # Se o IMC estiver entre 18.5 e 24.9, exibe que o peso está normal
    print("Classificação: Peso normal")

elif imc >= 25 and imc < 30:
    # Se o IMC estiver entre 25 e 29.9, exibe que o usuário está com sobrepeso
    print("Classificação: Sobrepeso")

else:
    # Se o IMC for 30 ou mais (qualquer valor que não entrou nas condições anteriores), exibe obesidade
    print("Classificação: Obesidade")