import os
import time
import tracemalloc

from gerar_dados import gerar_rede, salvar_rede
from kruskal import kruskal, ler_rede

CENARIOS = [
    ("A - Pequena rede", 100, 500, 1),
    ("B - Rede regional", 5000, 25000, 1),
    ("C - Rede nacional", 50000, 250000, 1),
    ("D - Rede desconectada", 5000, 25000, 4),
]


def rodar(caminho):
    inicio = time.perf_counter()
    n, conexoes = ler_rede(caminho)
    selecionadas, historico, uf = kruskal(n, conexoes)
    tempo = time.perf_counter() - inicio

    # mede a memoria numa segunda execucao, porque o tracemalloc deixa tudo mais lento
    tracemalloc.start()
    n, conexoes = ler_rede(caminho)
    kruskal(n, conexoes)
    _, pico = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    return tempo, pico / (1024 * 1024), conexoes, selecionadas, uf


def main():
    os.makedirs("dados", exist_ok=True)
    linhas = []

    for nome, n, m, componentes in CENARIOS:
        print(f"Rodando {nome}...")
        caminho = f"dados/rede_{nome[0].lower()}.txt"
        salvar_rede(caminho, n, gerar_rede(n, m, componentes, semente=42))

        tempo, memoria, conexoes, selecionadas, uf = rodar(caminho)
        custo = sum(c[2] for c in selecionadas)
        descartadas = len(conexoes) - len(selecionadas)
        situacao = "Conectada" if uf.grupos <= 1 else f"Inviavel ({uf.grupos} grupos)"

        linhas.append(
            f"| {nome} | {n} | {m} | {tempo:.4f} | {memoria:.2f} | "
            f"{len(selecionadas)} | {descartadas} | {custo} | {situacao} |"
        )

    tabela = "| Cenario | Municipios | Conexoes | Tempo (s) | Memoria (MB) | Selecionadas | Descartadas | Custo | Situacao |\n"
    tabela += "|---|---|---|---|---|---|---|---|---|\n"
    tabela += "\n".join(linhas)

    print()
    print(tabela)

    os.makedirs("resultados", exist_ok=True)
    with open("resultados/experimentos.md", "w", encoding="utf-8") as arquivo:
        arquivo.write(tabela + "\n")
    print("\nTabela salva em resultados/experimentos.md")


if __name__ == "__main__":
    main()
