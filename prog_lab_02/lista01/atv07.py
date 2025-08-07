def is_positive_answer(answer: str):
    return answer[0].upper() == "S"

positive_answer_count = 0
if is_positive_answer(input("Telefonou para a vítima? [S/N]: ")):
    positive_answer_count += 1
if is_positive_answer(input("Esteve no local do crime? [S/N]: ")):
    positive_answer_count += 1
if is_positive_answer(input("Mora perto da vítima? [S/N]: ")):
    positive_answer_count += 1
if is_positive_answer(input("Mora perto da vítima? [S/N]: ")):
    positive_answer_count += 1
if is_positive_answer(input("Devia para a vítima? [S/N]: ")):
    positive_answer_count += 1
if is_positive_answer(input("Já trabalhou com a vítima? [S/N]: ")):
    positive_answer_count += 1

if positive_answer_count == 2:
    print("Suspeita")
elif positive_answer_count >= 3 and positive_answer_count <= 4:
    print("Cúmplice")
elif positive_answer_count == 5:
    print("Assassino")
else:
    print("Inocente")