def normalizar_nome(nome):
    # Remove espaços extras no início, fim e entre palavras [cite: 18]
    return " ".join(nome.split())

def remover_preposicoes(nome):
    # Ignora preposições ao identificar os nomes [cite: 19]
    preposicoes = ['da', 'de', 'do', 'dos', 'das']
    palavras = normalizar_nome(nome).split()
    palavras_limpas = [p for p in palavras if p.lower() not in preposicoes]
    return " ".join(palavras_limpas)

def extrair_primeiro_nome(nome):
    # Considera o primeiro nome válido [cite: 21]
    nome_limpo = remover_preposicoes(nome)
    return nome_limpo.split()[0]

def extrair_sobrenome(nome):
    # Considera o último sobrenome válido [cite: 22]
    nome_limpo = remover_preposicoes(nome)
    return nome_limpo.split()[-1]

def formatar_curso(curso):
    # O curso deve ser representado pelas 3 primeiras letras [cite: 24]
    return curso[:3]

def gerar_login(nome, curso, ano):
    primeiro = extrair_primeiro_nome(nome).lower()
    sobrenome = extrair_sobrenome(nome).lower()
    curso_fmt = formatar_curso(curso).lower()
    
    login = f"{primeiro}.{sobrenome}.{curso_fmt}.{ano}"
    print(f"Login: {login}")
    return login

# Teste com o exemplo do documento
gerar_login("Maria Fernanda dos Santos Oliveira", "Engenharia", 2023)