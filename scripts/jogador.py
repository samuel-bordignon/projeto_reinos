# jogador.py
from regras import calcular_forca

def menu_jogador(mundo, centros, turno, pontos):

    # Definição dos custos de cada poder
    CUSTO_MONTANHA = 50
    CUSTO_BENCAO = 150
    CUSTO_PURIFICAR = 100

    print(f"\n MENU DE PODERES DIVINOS | Seus Pontos: {pontos} ")
    print(f"1 - Criar Montanha (Custo: {CUSTO_MONTANHA} pts)")
    print(f"2 - Purificar Pestilência (Custo: {CUSTO_PURIFICAR} pts)")
    print("3 - Passar Turno (Ganha +25 pontos de graça)")
    
    escolha = input("\nEscolha sua ação (1-4): ")

    if escolha == "1":
        if pontos < CUSTO_MONTANHA:
            print("❌ Pontos insuficientes para esta ação divina!")
            return mundo, centros, pontos
        
        print("\n[CRIAR MONTANHA]")
        linha = int(input(f"Digite a linha (0 a {len(mundo)-1}): "))
        coluna = int(input(f"Digite a coluna (0 a {len(mundo[0])-1}): "))
        
        if 0 <= linha < len(mundo) and 0 <= coluna < len(mundo[0]):
            if (linha, coluna) in centros:
                del centros[(linha, coluna)]
            mundo[linha][coluna] = "🗻"
            pontos -= CUSTO_MONTANHA  # Deduz o custo
            print(f"🏔️ Montanha criada em ({linha}, {coluna})! Saldo: {pontos} pts.")
        else:
            print("❌ Coordenadas inválidas!")

    elif escolha == "2":
        if pontos < CUSTO_PURIFICAR:
            print("❌ Pontos insuficientes!")
            return mundo, centros, pontos

        print("\n[PURIFICAR PESTILÊNCIA]")
        linha = int(input(f"Digite a linha (0 a {len(mundo)-1}): "))
        coluna = int(input(f"Digite a coluna (0 a {len(mundo[0])-1}): "))
        
        if 0 <= linha < len(mundo) and 0 <= coluna < len(mundo[0]):
            if mundo[linha][coluna] != "🗻":
                if (linha, coluna) in centros:
                    del centros[(linha, coluna)]
                mundo[linha][coluna] = "🟩"
                pontos -= CUSTO_PURIFICAR  # Deduz o custo
                print(f"🌿 Área purificada em ({linha}, {coluna})! Saldo: {pontos} pts.")
            else:
                print("❌ Montanhas não podem ser purificadas.")
        else:
            print("❌ Coordenadas inválidas.")

    elif escolha == "3":
        pontos += 25  # Recompensa opcional por economizar poder!
        print(f"\n⌛ Turno poupado. Você canalizou energia e ganhou +25 pontos! Saldo: {pontos} pts.")
    
    else:
        print("\n❌ Comando inválido! O turno passou sem gastos.")

    # IMPORTANTE: Agora retornamos também o novo valor de pontos
    return mundo, centros, pontos