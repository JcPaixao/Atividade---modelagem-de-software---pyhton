def normalizar_votos(lista):
    # Converte os nomes para minúsculas para que nomes iguais sejam considerados o mesmo candidato [cite: 150, 154]
    return [voto.lower() for voto in lista]

def contar_votos(lista):
    # Conta quantos votos cada candidato recebeu [cite: 155]
    votos_norm = normalizar_votos(lista)
    contagem = {}
    for voto in votos_norm:
        if voto in contagem:
            contagem[voto] += 1
        else:
            contagem[voto] = 1
    return contagem

def total_votos(lista):
    # Calcula o número total de votos [cite: 158]
    return len(lista)

def identificar_vencedor(dicionario_votos):
    # Identifica o candidato mais votado manualmente, sem usar max() [cite: 159, 173]
    maior_quantidade = 0
    vencedores = []
    
    for candidato, qtd in dicionario_votos.items():
        if qtd > maior_quantidade:
            maior_quantidade = qtd
            vencedores = [candidato]
        elif qtd == maior_quantidade:
            vencedores.append(candidato)
            
    return vencedores

# Processamento e Saída
votos_entrada = ["Ana", "Bruno", "ana", "bruno"]
total = total_votos(votos_entrada)
contagem = contar_votos(votos_entrada)
vencedores = identificar_vencedor(contagem)

print(f"Total de votos: {total}")
print("Resultado:")
for candidato, qtd in contagem.items():
    palavra_voto = "votos" if qtd > 1 else "voto"
    print(f"{candidato}: {qtd} {palavra_voto}")

if len(vencedores) > 1:
    print(f"Empate entre: {' e '.join(vencedores)}")
else:
    print(f"Vencedor: {vencedores[0]}")