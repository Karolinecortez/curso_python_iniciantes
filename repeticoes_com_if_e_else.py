# Fzer um for onde o usuario vai dizer o
# numero inicial e o final, o passo sera sempre 4

inicio = int(input("Digite o numero inicial:"))
fim = int(input("Digite o numero final:"))


    
if inicio < fim:
    for i in range (inicio, fim, 4):
        print(i)
else:
    for i in range (inicio, fim, -4):
        print(i)
