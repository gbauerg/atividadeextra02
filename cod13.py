# Desenvolva um programa que solicite o valor de um ingresso e permita ao usuário escolher o tipo de entrada. 

# As opções disponíveis são: 

# 1 - Inteira (sem desconto);  

# 2 - Meia entrada (50% de desconto);  

# 3 - Promoção (30% de desconto).  

# De acordo com a opção escolhida, o programa deve calcular e exibir o valor final do ingresso. Caso o usuário informe uma opção inválida, o programa deve exibir uma mensagem informando o erro. 

valor = float(input("Qual o valor do ingresso? "))

print("""
#1 - Inteira (sem desconto);  

#2 - Meia entrada (50% de desconto);  

#3 - Promoção (30% de desconto).  
""")

opcao = int(input("Qual foi a opção escolhida? "))

match opcao:
    case 1:
        ingresso = valor
        print(f"O valor do Ingresso será R${ingresso:.2f}.")
    case 2:
        ingresso = valor *0.5
        print(f"O valor do Ingresso será R${ingresso:.2f}.")
    case 3:
        ingresso = valor *0.7
        print(f"O valor do Ingresso será R${ingresso:.2f}.")
    case _:
        print("Opção errada! Tente novamente.")