# Uma empresa estabelece uma meta de R$ 15.000 em vendas para cada vendedor. 

# Crie um algoritmo que permita registrar o total de vendas de cada vendedor e informar o percentual de atingimento da meta de cada um. 

# Após mostrar cada percentual, o algoritmo deve perguntar ao usuário se deseja continuar. O programa deverá permitir novos registros, até que o próprio usuário interrompa.

venda = float(input("Qual o valor das vendas? "))

META = 15000

contador = 0
while contador < 1:
    if venda >= META:
        print("Parabéns! A meta foi batida!")
    else:
        print("Meta não batida!")
    contador = int(input("Se quiser continuar, digite 1. "))