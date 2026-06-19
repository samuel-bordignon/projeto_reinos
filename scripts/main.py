from mundo import carregar_mundo, mostrar_mundo, salvar_mundo
from regras import proxima_geracao, calcular_forca, pestilencia
from jogador import menu_jogador
from pathlib import Path

BASE_DIR = Path(__file__).parent.parent

ARQUIVO_MUNDO = BASE_DIR / "data" / "mundo.txt"
ARQUIVO_FINAL = BASE_DIR / "data" / "mundo_final.txt"


pontos = 500
mundo = carregar_mundo(ARQUIVO_MUNDO)
salvar_mundo(ARQUIVO_FINAL, mundo)
centros = {}

for turno in range(1, 11):
    status = calcular_forca(mundo, centros)

    print(f"--- TURNO {turno} ---")
    print(f"AZUL: {status['t_azul']} territórios | {status['c_azul']} centros | Força Total: {status['forca_azul']}")
    print(f"VERMELHO: {status['t_vermelho']} territórios | {status['c_vermelho']} centros | Força Total: {status['forca_vermelho']}")
    print("-" * 30)
    mostrar_mundo(mundo)
    mundo, centros, pontos = menu_jogador(mundo, centros, turno, pontos)
    mundo = proxima_geracao(mundo, centros)
    mundo = pestilencia(mundo)
    salvar_mundo(ARQUIVO_FINAL, mundo)



