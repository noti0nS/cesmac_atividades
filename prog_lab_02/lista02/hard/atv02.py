numbers = []

while True:
    number_input = input('Digite um número inteiro para adicionar ao conjunto [ou apenas pressione ENTER para finalizar a inserção]\n> ')
    if number_input == '': break
    numbers.append(int(number_input))

if len(numbers) == 0:
    print("Não é possível prosseguir com a operação num conjunto vazio.")
    exit(-1)

lowest = None
highest = None
sum = 0
for number in numbers:
    if lowest is None or number < lowest:
        lowest = number
    if highest is None or number > highest:
        highest = number
    sum += number

print(f"Menor valor: {lowest}\nMaior valor: {highest}\nSoma dos valores do conjunto: {sum}")