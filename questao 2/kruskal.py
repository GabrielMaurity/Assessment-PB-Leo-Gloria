from union_find import UnionFind


def ler_rede(caminho):
    with open(caminho, encoding="utf-8") as arquivo:
        n, m = map(int, arquivo.readline().split())
        conexoes = []

        for linha in arquivo:
            partes = linha.split()
            if len(partes) != 3:
                continue

            a, b, custo = map(int, partes)
            if a < 1 or a > n or b < 1 or b > n or custo <= 0:
                print(f"Aviso: conexao invalida ignorada: {linha.strip()}")
                continue

            conexoes.append((a, b, custo))

    if len(conexoes) != m:
        print(f"Aviso: o arquivo diz {m} conexoes, mas foram lidas {len(conexoes)}")

    return n, conexoes


def kruskal(n, conexoes):
    uf = UnionFind(n)
    selecionadas = []
    historico = []

    ordenadas = sorted(conexoes, key=lambda conexao: conexao[2])

    for a, b, custo in ordenadas:
        if len(selecionadas) == n - 1:
            break

        if a == b:
            continue

        if uf.union(a, b):
            selecionadas.append((a, b, custo))
            historico.append((a, b, custo, uf.grupos))

    return selecionadas, historico, uf


def grupos_isolados(uf, n):
    grupos = {}
    for cidade in range(1, n + 1):
        raiz = uf.find(cidade)
        if raiz not in grupos:
            grupos[raiz] = []
        grupos[raiz].append(cidade)

    return sorted(grupos.values(), key=len, reverse=True)
