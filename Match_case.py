opcao = int(input("Digite dia da semana: "))

match opcao:
    case 1 :
        print("Você escolheu domingo")
    case 2:
        print("Você escolheu segunda-feira")
    case 3:
        print("Você escolheu terça-feira")
    case 4:
        print("Você escolheu quarta-feira")
    case 5:
        print("Você escolheu quinta-feira")
    case 6:
        print("Você escolheu sexta-feira")
    case 7:
        print("Voce escolheu Sábado")
    case _:
        print("Opcão Inválida")