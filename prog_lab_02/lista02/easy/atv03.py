print("Operação - Adição!\n")

stop = False
while not stop:
    first_num = int(input("Digite um número: "))
    second_num = int(input("Digite outro número: "))
    print(f"\n{first_num} + {second_num} = {first_num + second_num}\n")
    stop = input("Deseja realizar mais uma soma? [S ou N]\nResposta: ").upper() == "N"