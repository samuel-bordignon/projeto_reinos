import random

def contar_vizinhos(mundo, linha, coluna, tipo):
    contador = 0

    for i in range(linha - 1, linha + 2):
        for j in range(coluna - 1, coluna + 2):

            # Ignora a própria célula
            if i == linha and j == coluna:
                continue

            # Verifica limites da matriz
            if 0 <= i < len(mundo) and 0 <= j < len(mundo[0]):

                if mundo[i][j] == tipo:
                    contador += 1

    return contador

def calcular_forca(mundo, centros):

    territorios_azuis = 0
    territorios_vermelhos = 0

    # Conta os territórios
    for linha in mundo:
        for celula in linha:

            if celula == "🟦":
                territorios_azuis += 1

            elif celula == "🟥":
                territorios_vermelhos += 1

    # Conta os centros
    centros_azuis = 0
    centros_vermelhos = 0

    for dono in centros.values():

        if dono == "🟦":
            centros_azuis += 1

        elif dono == "🟥":
            centros_vermelhos += 1

    # Calcula a força
    forca_azul =  territorios_azuis + (centros_azuis * 5)
    forca_vermelho = territorios_vermelhos + (centros_vermelhos * 5)

    return {
        "forca_azul": forca_azul,
        "forca_vermelho": forca_vermelho,
        "t_azul": territorios_azuis,
        "t_vermelho": territorios_vermelhos,
        "c_azul": centros_azuis,
        "c_vermelho": centros_vermelhos
    }


def proxima_geracao(mundo, centros):
    novo_mundo = []
    status = calcular_forca(mundo, centros)

    for linha in mundo:
        novo_mundo.append(linha.copy())

    for i in range(len(mundo)):
        for j in range(len(mundo[i])):

            vizinhos_azuis = contar_vizinhos(mundo, i, j, "🟦")
            vizinhos_vermelhos = contar_vizinhos(mundo, i, j, "🟥")
            vizinhos_centro = contar_vizinhos(mundo, i, j, "🏠")
            pestilencias_proximas = contar_vizinhos(mundo, i, j, "☣️")
            
            # Força de disputa baseada nos vizinhos e no poder global do reino
            forca_disputa_azul = vizinhos_azuis * status['forca_azul']
            forca_disputa_vermelho = vizinhos_vermelhos * status['forca_vermelho']

            chance_azul = random.random() * forca_disputa_azul
            chance_vermelho = random.random() * forca_disputa_vermelho

            # --- LÓGICA DE CONQUISTA --
            
            if pestilencias_proximas >= 1 and random.random() * 1 < 0.2:  # 30% de chance de contágio
                novo_mundo[i][j] = "☣️"
                # Se infectou um centro administrativo, remove ele do dicionário
                if (i, j) in centros:
                    del centros[(i, j)]
                continue  # A célula foi corrompida, pula as outras disputas☣️")  
               
            
            if mundo[i][j] == "☣️":
                if vizinhos_azuis >= 1 and vizinhos_vermelhos >= 1 and random.random() * 1 < 0.8:
                    novo_mundo[i][j] = "🟩"
                elif vizinhos_azuis >= 4 and random.random() * 1 < 0.3:
                    novo_mundo[i][j] = "🟦"
                elif vizinhos_vermelhos >= 4 and random.random() * 1 < 0.3:
                    novo_mundo[i][j] = "🟥"

            if mundo[i][j] == "🟥":
                if vizinhos_azuis >= 1 and chance_azul > chance_vermelho:
                    novo_mundo[i][j] = "🟦"
            
            elif mundo[i][j] == "🟦":
                if vizinhos_vermelhos >= 1 and chance_vermelho > chance_azul:
                    novo_mundo[i][j] = "🟥"

            # --- NOVA LÓGICA DE EXPANSÃO ALEATÓRIA ---
            if mundo[i][j] == "🟩":
                # Só há disputa/expansão se pelo menos um dos lados tiver vizinhos (mínimo 1 para expandir)
                if vizinhos_azuis > 0 or vizinhos_vermelhos > 0:
                    
                    # Definimos uma "chance de falha" ou resistência do espaço vazio para não expandir instantaneamente
                    # Quanto maior o número, mais devagar eles colonizam o mapa vazio
                    resistencia_vazio = 0.5 * (status['forca_azul'] + status['forca_vermelho']) / 2
                    chance_vazio = random.random() * resistencia_vazio
                    
                    # O maior valor vence a disputa pelo espaço
                    if chance_azul > chance_vermelho and chance_azul > chance_vazio:
                        novo_mundo[i][j] = "🟦"
                    elif chance_vermelho > chance_azul and chance_vermelho > chance_vazio:
                        novo_mundo[i][j] = "🟥"
            
           # --- LÓGICA DE CENTROS (SUPER SEGURA) ---
            if novo_mundo[i][j] == "🟦" and mundo[i][j] == "🟦":
                if vizinhos_azuis == 8 and vizinhos_centro == 0 and status['c_azul']  <= 6:
                    # Verifica se nenhum vizinho já virou centro neste mesmo turno (no novo_mundo)
                    if contar_vizinhos(novo_mundo, i, j, "🏠") == 0:
                        novo_mundo[i][j] = "🏠"
                        centros[(i, j)] = "🟦"
            
            elif novo_mundo[i][j] == "🟥" and mundo[i][j] == "🟥":
                if vizinhos_vermelhos == 8 and vizinhos_centro == 0 and status['c_vermelho']  <= 6:
                    # Verifica se nenhum vizinho já virou centro neste mesmo turno (no novo_mundo)
                    if contar_vizinhos(novo_mundo, i, j, "🏠") == 0:
                        novo_mundo[i][j] = "🏠"
                        centros[(i, j)] = "🟥"

    return novo_mundo

def pestilencia(mundo):

    c_pestilencia = 0.15  # 15% de chance por turno
    
    if random.random() < c_pestilencia:
        # Encontra todas as posições vazias no mapa
        posicoes_vazias = []
        for i in range(len(mundo)):
            for j in range(len(mundo[i])):
                if mundo[i][j] == "🟩" or mundo[i][j] == "🟥" or mundo[i][j] == "🟦":
                    posicoes_vazias.append((i, j))
        
        # Se houver espaço vazio, sorteia um para infectar
        if posicoes_vazias:
            i, j = random.choice(posicoes_vazias)
            mundo[i][j] = "☣️"
            print(f"☣️ UMA PESTILÊNCIA SURGIU NA COORDENADA ({i}, {j})!")
            
    return mundo