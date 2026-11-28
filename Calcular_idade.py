ano_atual = 2026
nome = input("Digite seu nome: ")
ano_nascimento = int (input(f"Ola, {nome}, digite o ano que você nasceu:"))

print(type(ano_nascimento))

idade = ano_atual - ano_nascimento
maior_idade = True if idade>=18 else False
can_vote = True if idade>=16 else False
can_drive = True if maior_idade else False

print("maior_idade" if idade>=18 else "menor de idade")
print(f"Você{""if can_drive else " nao"} pode dirigir.")

#print(f"Olá, {nome}, você tem {idade} anos de vida !!")

#if idade >= 18:
#    print("Você é maior de idade.")
#else:
#    print("Vocẽ é menor de idade.")
    
