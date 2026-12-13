import os
import tempfile

from banco import criar_banco
from bloom import FiltroBloom, dimensionar
from gerar_dados import gerar_dados
from sentinela import construir_filtro, processar_consultas, taxa_observada


def teste_dimensionamento():
    assert dimensionar(2_000_000, 0.05)[1] == 4
    assert dimensionar(2_000_000, 0.01)[1] == 7
    assert dimensionar(2_000_000, 0.001)[1] == 10
    m1, _ = dimensionar(2_000_000, 0.05)
    m2, _ = dimensionar(2_000_000, 0.01)
    assert m1 < m2


def teste_mesmas_posicoes():
    filtro = FiltroBloom(1000, 5)
    assert filtro.calcular_posicoes("USR-1") == filtro.calcular_posicoes("USR-1")
    assert all(0 <= p < 1000 for p in filtro.calcular_posicoes("USR-1"))


def teste_sem_falso_negativo():
    filtro = FiltroBloom(*dimensionar(20000, 0.01))
    ids = [f"USR-{i:08X}" for i in range(20000)]
    for identificador in ids:
        filtro.adicionar(identificador)
    for identificador in ids:
        assert filtro.consultar(identificador)


def teste_taxa_proxima_da_desejada():
    filtro = FiltroBloom(*dimensionar(20000, 0.01))
    for i in range(20000):
        filtro.adicionar(f"USR-{i:08X}")
    falsos = sum(filtro.consultar(f"OUTRO-{i}") for i in range(20000))
    assert falsos / 20000 < 0.02


def teste_fluxo_completo():
    pasta = tempfile.mkdtemp()
    historico = os.path.join(pasta, "historico.txt")
    consultas = os.path.join(pasta, "consultas.txt")
    conhecidos, desconhecidos = gerar_dados(5000, 2000, semente=1,
                                            caminho_historico=historico, caminho_consultas=consultas)

    filtro = construir_filtro(historico, 5000, 0.01)
    conexao = criar_banco(historico, os.path.join(pasta, "teste.db"))
    contadores = processar_consultas(filtro, conexao, consultas)
    conexao.close()

    assert contadores["consultas"] == 2000
    assert contadores["dispensadas"] + contadores["verificacoes"] == 2000
    assert contadores["encontrados"] == conhecidos
    assert contadores["dispensadas"] + contadores["alarmes_falsos"] == desconhecidos
    assert taxa_observada(contadores) < 0.03


if __name__ == "__main__":
    testes = [
        teste_dimensionamento,
        teste_mesmas_posicoes,
        teste_sem_falso_negativo,
        teste_taxa_proxima_da_desejada,
        teste_fluxo_completo,
    ]
    for teste in testes:
        teste()
        print(f"ok - {teste.__name__}")
    print("Todos os testes passaram")
