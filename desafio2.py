# Crie um algoritmo que solicite três números inteiros ao usuário e organize os valores em ordem crescente. 

# Ao final, informe os três números organizados do menor para o maior. 

# Caso os três números informados sejam iguais, informe que os valores são iguais. 

num1 = int(input("Digite o primeiro número: "))
num2 = int(input("Digite o segundo número: "))
num3 = int(input("Digite o terceiro número: "))

numeros = [num1, num2, num3]

numeros.sort()

if num1 == num2 and num2 == num3:
    print("Os três valores são iguais.")
else:
    print("Ordem crescente:", numeros[0], numeros[1], numeros[2])