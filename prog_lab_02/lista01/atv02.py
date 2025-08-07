primeiro_numero = int(input("Digite o primeiro número: "))
segundo_numero = int(input("Digite o segundo número: "))
if primeiro_numero > segundo_numero:
    print("O primeiro número é maior que o segundo.")
elif segundo_numero > primeiro_numero:
    print("O segundo número é maior que o primeiro.")
else:
    print("Ambos os números são iguais.")