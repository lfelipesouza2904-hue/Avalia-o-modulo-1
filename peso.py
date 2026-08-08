nome = input("Digite seu nome: ")
idade = int(input("Digite a sua idade: "))
peso = float(input("Digite o seu peso: "))
altura = float(input("Digite a sua altura: "))

imc = peso / altura ** 2

if imc < 18.5:
    situação = "e jogador ta abixo do peso emmm"
elif imc < 24.9:
    situação = "Peso maravilhoso jogador"
elif imc < 29.9:
    situação = "peso um pouco em jogador "
elif imc < 34.9:
    situação = "ta gordinho em"
elif imc < 39.9:
    situação = "ta enorme garoto "
else:
    situação = "vai aparecer nos kilos mortais em "

largura = 50

print("╔" + "═" * largura + "╗")
print("║" + f"{'Dados do Jogador':^{largura}}" + "║")
print("╠" + "═" * largura + "╣")
print("║" + f"{f'Nome: {nome}':<{largura}}" + "║")
print("║" + f"{f'Idade: {idade} anos':<{largura}}" + "║")
print("║" + f"{f'Peso: {peso:.1f} kg':<{largura}}" + "║")
print("║" + f"{f'Altura: {altura:.2f} m':<{largura}}" + "║")
print("║" + f"{f'IMC: {imc:.2f}':<{largura}}" + "║")
print("║" + f"{f'Situação: {situação}':<{largura}}" + "║")
print("╚" + "═" * largura + "╝")