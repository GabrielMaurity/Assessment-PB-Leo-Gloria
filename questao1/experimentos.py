import os
import sys
import time

from banco import criar_banco, contar_ids
from gerar_dados import gerar_dados
from sentinela import construir_filtro, processar_consultas, taxa_observada

CONFIGURACOES = [
    ("A", 0.05),
    ("B", 0.01),
    ("C", 0.001),
]

HISTORICO = "dados/historico.txt"
CONSULTAS = "dados/consultas.txt"
BANCO = "dados/sentinela.db"


def main():
    os.makedirs("dados", exist_ok=True)
    if not os.path.exists(HISTORICO) or not os.path.exists(CONSULTAS):
        print("Gerando dados (2.000.000 históricos, 500.000 consultas)...")
        gerar_dados(2_000_000, 500_000, semente=42,
                    caminho_historico=HISTORICO, caminho_consultas=CONSULTAS)

    n = contar_ids(HISTORICO)

    print("Criando o banco SQLite...")
    inicio = time.perf_counter()
    conexao = criar_banco(HISTORICO, BANCO)
    tempo_banco = time.perf_counter() - inicio

    linhas = []
    for nome, p in CONFIGURACOES:
        print(f"Configuração {nome} ({p * 100:g}%)...")

        inicio = time.perf_counter()
        filtro = construir_filtro(HISTORICO, n, p)
        tempo_filtro = time.perf_counter() - inicio

        inicio = time.perf_counter()
        contadores = processar_consultas(filtro, conexao, CONSULTAS)
        tempo_consultas = time.perf_counter() - inicio

        memoria = sys.getsizeof(filtro.fileira) / (1024 * 1024)
        taxa = taxa_observada(contadores)

        linhas.append(
            f"| {nome} | {p * 100:g}% | {filtro.m} | {filtro.k} | {memoria:.2f} | {tempo_filtro:.2f} | "
            f"{tempo_consultas:.2f} | {contadores['dispensadas']} | {contadores['verificacoes']} | "
            f"{contadores['alarmes_falsos']} | {taxa * 100:.3f}% |"
        )

    conexao.close()

    tabela = "| Config. | Taxa desejada | m (lâmpadas) | k | Memória (MB) | Tempo histórico (s) | Tempo consultas (s) | Dispensadas | Verificações | Alarmes falsos | Taxa observada |\n"
    tabela += "|---|---|---|---|---|---|---|---|---|---|---|\n"
    tabela += "\n".join(linhas)

    print()
    print(tabela)
    print(f"\nTempo para criar o banco SQLite (uma vez só): {tempo_banco:.2f} s")

    os.makedirs("resultados", exist_ok=True)
    with open("resultados/experimentos.md", "w", encoding="utf-8") as arquivo:
        arquivo.write(tabela + "\n")
        arquivo.write(f"\nTempo para criar o banco SQLite: {tempo_banco:.2f} s\n")
    print("Tabela salva em resultados/experimentos.md")


if __name__ == "__main__":
    main()
