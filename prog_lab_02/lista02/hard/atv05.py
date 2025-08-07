n = int(input("Digite um número inteiro positivo: "))
if n < 1:
    print(f"O número {n} é inválido! Digite um número inteiro maior que zero.")
    exit(-1)
elif n == 1:
    print("1 é um número primo.")
    exit(0)

for i in range(2, n): # we're excluding both '1' and the n itself from the range.
    if n % i == 0:
        print(f"{n} não é um número primo.")
        exit(0)

print(f"{n} é um número primo.")