def saudar_aniversario(nome, nascimento):
    ano_atual = 2026
    idade = ano_atual - nascimento
    print (f"Feliz aniversario {nome}, você tem {idade} anos.")
    
aniversariante = input ("Digite o nome do aniversariante : ")
ano_nascimento = int(input("Digite ano de nascimento: "))

saudar_aniversario (aniversariante, ano_nascimento)




