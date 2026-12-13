import argparse
import sys
import time

from banco import abrir_banco, contar_ids, criar_banco
from sentinela import classificar, construir_filtro, processar_consultas, taxa_observada


def porcentagem(valor):
    return f"{valor * 100:.2f}%".replace(".", ",")


def imprimir_relatorio(filtro, n, p, tempo_filtro, tempo_banco, tempo_consultas, contadores):
    memoria_filtro = sys.getsizeof(filtro.fileira) / (1024 * 1024)
    acesas = filtro.lampadas_acesas() / filtro.m

    print("=== SENTINELA ===")
    print()
    print(f"Registros históricos (n): {n}")
    print(f"Taxa desejada de alarmes falsos (p): {porcentagem(p)}")
    print(f"Tamanho da fileira (m): {filtro.m} lâmpadas")
    print(f"Funções de hash (k): {filtro.k}")
    print(f"Memória do filtro: {memoria_filtro:.2f} MB")
    print(f"Lâmpadas acesas: {porcentagem(acesas)}")
    print()
    print(f"Tempo para construir o filtro: {tempo_filtro:.2f} s")
    print(f"Tempo para criar o banco: {tempo_banco:.2f} s")
    print(f"Tempo para as consultas: {tempo_consultas:.2f} s")
    print()
    print(f"Consultas processadas: {contadores['consultas']}")
    print(f"Dispensadas da verificação definitiva: {contadores['dispensadas']}")
    print(f"Verificações definitivas realizadas: {contadores['verificacoes']}")
    print(f"  Encontrados: {contadores['encontrados']}")
    print(f"  Alarmes falsos: {contadores['alarmes_falsos']}")
    desconhecidos = contadores["dispensadas"] + contadores["alarmes_falsos"]
    if desconhecidos == 0:
        print("Taxa observada de alarmes falsos: não se aplica (nenhuma consulta desconhecida)")
    else:
        print(f"Taxa observada de alarmes falsos: {porcentagem(taxa_observada(contadores))}")


def main():
    parser = argparse.ArgumentParser(description="Sentinela - filtro de Bloom + verificação no SQLite")
    parser.add_argument("--historico", default="historico.txt")
    parser.add_argument("--consultas", default="consultas.txt")
    parser.add_argument("--taxa", type=float, default=0.01, help="taxa desejada de alarmes falsos (0.01 = 1%%)")
    parser.add_argument("--n", type=int, help="quantidade esperada de registros (padrão: conta o histórico)")
    parser.add_argument("--banco", default="sentinela.db")
    parser.add_argument("--saida", default="resultado.txt", help="arquivo com a classificação de cada consulta")
    parser.add_argument("--id", action="append", default=[], help="consulta um identificador individual")
    args = parser.parse_args()

    if not 0 < args.taxa < 1:
        print("A taxa deve estar entre 0 e 1 (ex.: 0.01 para 1%).")
        return

    try:
        n = args.n if args.n else contar_ids(args.historico)
    except FileNotFoundError:
        print(f"Arquivo '{args.historico}' nao encontrado.")
        print("Gere os dados com: python gerar_dados.py")
        return

    inicio = time.perf_counter()
    filtro = construir_filtro(args.historico, n, args.taxa)
    tempo_filtro = time.perf_counter() - inicio

    inicio = time.perf_counter()
    conexao = criar_banco(args.historico, args.banco)
    tempo_banco = time.perf_counter() - inicio

    for identificador in args.id:
        classificacao, verificacao = classificar(filtro, conexao, identificador)
        print(f"{identificador}\nClassificação: {classificacao}\nVerificação definitiva: {verificacao}\n")

    try:
        inicio = time.perf_counter()
        with open(args.saida, "w", encoding="utf-8") as saida:
            contadores = processar_consultas(filtro, conexao, args.consultas, saida)
        tempo_consultas = time.perf_counter() - inicio
    except FileNotFoundError:
        print(f"Arquivo '{args.consultas}' nao encontrado.")
        return

    imprimir_relatorio(filtro, n, args.taxa, tempo_filtro, tempo_banco, tempo_consultas, contadores)
    print(f"\nClassificação de cada consulta salva em {args.saida}")
    conexao.close()


if __name__ == "__main__":
    main()
