from gerar_dados import gerar_rede
from kruskal import grupos_isolados, kruskal, ler_rede
from union_find import UnionFind


def teste_union_find():
    uf = UnionFind(4)
    assert uf.grupos == 4
    assert uf.union(1, 2)
    assert uf.union(3, 4)
    assert not uf.conectados(1, 4)
    assert uf.union(2, 4)
    assert uf.conectados(1, 3)
    assert not uf.union(1, 4)
    assert uf.grupos == 1


def teste_cadeia_grande():
    n = 200000
    uf = UnionFind(n)
    for i in range(1, n):
        uf.union(i, i + 1)
    assert uf.conectados(1, n)


def teste_exemplo_enunciado():
    n, conexoes = ler_rede("exemplos/rede_exemplo.txt")
    selecionadas, historico, uf = kruskal(n, conexoes)
    assert len(selecionadas) == 6
    assert sum(c[2] for c in selecionadas) == 33
    assert sum(c[2] for c in conexoes) == 88
    assert [h[3] for h in historico] == [6, 5, 4, 3, 2, 1]


def teste_lacos_e_duplicadas():
    conexoes = [(1, 1, 1), (1, 2, 5), (1, 2, 2), (2, 3, 4), (3, 3, 1)]
    selecionadas, _, _ = kruskal(3, conexoes)
    assert sum(c[2] for c in selecionadas) == 6


def teste_rede_desconectada():
    conexoes = [(1, 2, 3), (2, 3, 1), (4, 5, 2)]
    _, _, uf = kruskal(5, conexoes)
    assert uf.grupos == 2
    assert grupos_isolados(uf, 5) == [[1, 2, 3], [4, 5]]


def teste_rede_gerada():
    conexoes = gerar_rede(1000, 5000, semente=1)
    selecionadas, _, uf = kruskal(1000, conexoes)
    assert uf.grupos == 1
    assert len(selecionadas) == 999


if __name__ == "__main__":
    testes = [
        teste_union_find,
        teste_cadeia_grande,
        teste_exemplo_enunciado,
        teste_lacos_e_duplicadas,
        teste_rede_desconectada,
        teste_rede_gerada,
    ]
    for teste in testes:
        teste()
        print(f"ok - {teste.__name__}")
    print("Todos os testes passaram")
