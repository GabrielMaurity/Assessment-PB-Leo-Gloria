import argparse

from kruskal import grupos_isolados, kruskal, ler_rede


def imprimir_relatorio(n, conexoes, selecionadas, uf, limite=None):
    print("=== CONECTA BRASIL ===")
    print()
    print(f"Municípios analisados: {n}")
    print(f"Conexões disponíveis: {len(conexoes)}")
    print()
    print("Conexões selecionadas:")
    print()

    mostrar = selecionadas if limite is None else selecionadas[:limite]
    for a, b, custo in mostrar:
        print(f"{a} - {b} | Custo: {custo}")
    if len(mostrar) < len(selecionadas):
        print(f"... (+{len(selecionadas) - len(mostrar)} conexões)")

    custo_total = sum(c[2] for c in selecionadas)
    custo_todas = sum(c[2] for c in conexoes)

    print()
    print("----------------------------")
    print()
    print(f"Total de conexões: {len(selecionadas)}")
    print(f"Custo total: {custo_total}")
    print(f"Conexões descartadas: {len(conexoes) - len(selecionadas)}")
    print()

    if uf.grupos <= 1:
        economia = custo_todas - custo_total
        percentual = economia / custo_todas * 100 if custo_todas > 0 else 0
        print(f"Custo de todas as conexões: {custo_todas}")
        print(f"Economia obtida: {economia}")
        print(f"Economia percentual: {percentual:.2f}%".replace(".", ","))
        print()
        print("Situação: REDE COMPLETAMENTE CONECTADA")
    else:
        grupos = grupos_isolados(uf, n)
        print("Situação: PROJETO INVIÁVEL")
        print(f"Grupos isolados: {len(grupos)}")
        print()
        for i, grupo in enumerate(grupos, start=1):
            cidades = ", ".join(str(c) for c in grupo[:20])
            if len(grupo) > 20:
                cidades += ", ..."
            palavra = "município" if len(grupo) == 1 else "municípios"
            print(f"Grupo {i} ({len(grupo)} {palavra}): {cidades}")


def salvar_historico(historico, caminho):
    with open(caminho, "w", encoding="utf-8") as arquivo:
        for i, (a, b, custo, grupos) in enumerate(historico):
            if i > 0:
                arquivo.write("\n")
            arquivo.write(f"Conexão: {a} - {b}\n")
            arquivo.write(f"Custo: {custo}\n")
            arquivo.write(f"Grupos independentes restantes: {grupos}\n")


def main():
    parser = argparse.ArgumentParser(description="Conecta Brasil - arvore geradora minima com Kruskal")
    parser.add_argument("arquivo", nargs="?", default="rede.txt")
    parser.add_argument("--historico", default="historico.txt")
    parser.add_argument("--limite", type=int, help="quantas conexoes mostrar no relatorio")
    parser.add_argument("--consulta", nargs=2, type=int, action="append", default=[], metavar=("A", "B"))
    args = parser.parse_args()

    try:
        n, conexoes = ler_rede(args.arquivo)
    except FileNotFoundError:
        print(f"Arquivo '{args.arquivo}' nao encontrado.")
        print("Use: python main.py exemplos/rede_exemplo.txt")
        print("Ou gere um com: python gerar_dados.py 100 500 -o rede.txt")
        return
    selecionadas, historico, uf = kruskal(n, conexoes)

    imprimir_relatorio(n, conexoes, selecionadas, uf, args.limite)
    salvar_historico(historico, args.historico)

    for a, b in args.consulta:
        if a < 1 or a > n or b < 1 or b > n:
            print(f"Consulta invalida: {a} {b}")
        elif uf.conectados(a, b):
            print(f"Municípios {a} e {b}: CONECTADOS")
        else:
            print(f"Municípios {a} e {b}: NÃO CONECTADOS")


if __name__ == "__main__":
    main()
