letra = input("Digite uma letra: ")[0]
eh_vogal = letra.lower() in "aeiou"
print(f"A letra '{letra}' é uma {'vogal' if eh_vogal else 'consoante'}.")