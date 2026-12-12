# Crie uma função que receba uma string e retorne o número de
# vogais presentes nela.

def contar_vogais (texto):
    vogais = "aeiouAEIOU"
    contador = 0
    for letra in texto:
        if letra in vogais:
            contador += 1
    return contador

palavra = input("Digite uma palavra: ")
print (contar_vogais (palavra))
