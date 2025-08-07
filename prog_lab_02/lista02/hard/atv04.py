nome = input("Digite o seu nome: ")
idade = int(input("Digite a sua idade: "))
salario = float(input("Digite o seu salário: R$ "))
sexo = input("Digite o seu sexo [M ou F]: ").lower()
estado_civil = input("Digite o seu estado civil [S, C, V ou D]: ")

if len(nome) <= 3:
    print("O nome precisa ser maior que 3 caracteres!")
if idade < 0 or idade > 150:
    print("A idade precisa ser entre 0 e 150!")
if salario <= 0:
    print("O salário precisa ser maior que zero!")
if sexo != 'f' and sexo != 'm':
    print("O sexo precisa ser 'f' ou 'm'!")
if estado_civil not in 'scvd':
    print("O estado civil precisa ser 's', 'c', 'v' ou 'd'!")