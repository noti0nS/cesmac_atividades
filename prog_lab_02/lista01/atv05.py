primeiro_numero = int(input("Digite o primeiro número: "))
segundo_numero = int(input("Digite o segundo número: "))
terceiro_numero = int(input("Digite o terceiro número: "))
if primeiro_numero > segundo_numero and primeiro_numero > terceiro_numero:
    print("O primeiro número é o maior.")
elif segundo_numero > primeiro_numero and segundo_numero > terceiro_numero:
    print("O segundo número é o maior.")
elif terceiro_numero > primeiro_numero and terceiro_numero > primeiro_numero:
    print("O terceiro número é o maior.")
else:
    print("Não é possível determinar qual o maior número.")