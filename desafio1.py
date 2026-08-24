


# Aprovado: média maior ou igual a 6,0;  

# Exame: média maior ou igual a 3,0 e menor que 6,0;  

# Reprovado: média menor que 3,0. 

nota1 = float(input("Qual a primeira nota? "))
nota2 = float(input("Qual a segunda nota? "))
nota_optativa = float(input("Qual a nota da avaliação optativa? Se o aluno não fez, digite -1."))

if nota_optativa > min(nota1, nota2):
    menor = min(nota1, nota2)

    if nota1 == menor:
        nota1 = nota_optativa
    else:
        nota2 = nota_optativa

media = (nota1 + nota2) / 2

if media >=6:
    print("Aluno Aprovado!")
elif 3 < media < 6:
    print("Aluno precisa fazer exame.")
else: 
    print("Aluno reprovado. ")

