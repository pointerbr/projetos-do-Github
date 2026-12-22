import random

vezes = 0
while True:
	opções = ["pedra", "papel", "tesoura"]
	
	escolha_sua = input("escolha pedra, papel ou tesoura: ")
	
	print("você escolheu: ", escolha_sua)
	print("================================")
	computador = random.choice(opções)
	
	print("O computador escolheu: ", computador)
	print("================================")
	if escolha_sua == computador:
	    print("Empate!")
	
	elif escolha_sua == "pedra" and computador == "tesoura":
	    print("Você ganhou!")
	
	elif escolha_sua == "papel" and computador == "pedra":
	    print("Você ganhou!")
	
	elif escolha_sua == "tesoura" and computador == "papel":
	    print("Você ganhou!")
	elif escolha_sua == "sair":
		break
	
	else:
	    print("O computador ganhou!")