def contar_caracteres(senha):
    # Quantidade total de caracteres [cite: 80]
    return len(senha)

def contar_letras(senha):
    # Quantidade de letras (a-z ou A-Z) [cite: 75, 81]
    return sum(1 for c in senha if c.isalpha())

def contar_digitos(senha):
    # Quantidade de dígitos (0-9) [cite: 76, 82]
    return sum(1 for c in senha if c.isdigit())

def contar_especiais(senha):
    # Qualquer caractere que não seja letra nem número (incluindo espaços) [cite: 77]
    return sum(1 for c in senha if not c.isalpha() and not c.isdigit())

def possui_maiuscula(senha):
    # Presença de letras maiúsculas [cite: 84]
    return any(c.isupper() for c in senha)

def possui_minuscula(senha):
    # Presença de letras minúsculas [cite: 85]
    return any(c.islower() for c in senha)

def classificar_senha(senha):
    total = contar_caracteres(senha)
    digitos = contar_digitos(senha)
    especiais = contar_especiais(senha)
    maiusculas = possui_maiuscula(senha)
    minusculas = possui_minuscula(senha)
    
    # Muito forte: > 12 chars, >= 1 maiúscula, >= 1 minúscula, >= 1 dígito, >= 1 especial [cite: 100, 101, 102, 103, 104, 105, 106]
    if total > 12 and maiusculas and minusculas and digitos > 0 and especiais > 0:
        classificacao = "Muito forte"
    # Forte: > 10 chars, >= 1 dígito, >= 1 especial [cite: 93, 97, 98, 99]
    elif total > 10 and digitos > 0 and especiais > 0:
        classificacao = "Forte"
    # Média: entre 6 e 10 caracteres (inclusive) sem caracteres especiais [cite: 90, 91, 92]
    elif 6 <= total <= 10 and especiais == 0:
        classificacao = "Média"
    # Fraca: menos de 6 caracteres [cite: 88, 89]
    elif total < 6:
        classificacao = "Fraca"
    else:
        classificacao = "Indefinida" # Caso não se encaixe perfeitamente nas regras delimitadas

    print(f"Quantidade de caracteres: {total}")
    print(f"Letras: {contar_letras(senha)}")
    print(f"Dígitos: {digitos}")
    print(f"Especiais: {especiais}")
    print(f"Classificação: {classificacao}")
    return classificacao

# Teste com o exemplo do documento
classificar_senha("Abc@12345xyz")