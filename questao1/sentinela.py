from banco import existe_no_banco, ler_ids
from bloom import FiltroBloom, dimensionar


def construir_filtro(caminho_historico, n, p):
    m, k = dimensionar(n, p)
    filtro = FiltroBloom(m, k)
    for identificador in ler_ids(caminho_historico):
        filtro.adicionar(identificador)
    return filtro


def classificar(filtro, conexao, identificador):
    if not filtro.consultar(identificador):
        return "DEFINITIVAMENTE_DESCONHECIDO", "DISPENSADA"

    if existe_no_banco(conexao, identificador):
        return "POSSIVELMENTE_CONHECIDO", "ENCONTRADO"
    return "POSSIVELMENTE_CONHECIDO", "NÃO_ENCONTRADO"


def processar_consultas(filtro, conexao, caminho_consultas, saida=None):
    contadores = {
        "consultas": 0,
        "dispensadas": 0,
        "verificacoes": 0,
        "encontrados": 0,
        "alarmes_falsos": 0,
    }

    for identificador in ler_ids(caminho_consultas):
        classificacao, verificacao = classificar(filtro, conexao, identificador)

        contadores["consultas"] += 1
        if verificacao == "DISPENSADA":
            contadores["dispensadas"] += 1
        else:
            contadores["verificacoes"] += 1
            if verificacao == "ENCONTRADO":
                contadores["encontrados"] += 1
            else:
                contadores["alarmes_falsos"] += 1

        if saida is not None:
            saida.write(f"{identificador}\n")
            saida.write(f"Classificação: {classificacao}\n")
            saida.write(f"Verificação definitiva: {verificacao}\n\n")

    return contadores


def taxa_observada(contadores):
    # desconhecidos de verdade = dispensados (sem falso negativo) + alarmes falsos
    desconhecidos = contadores["dispensadas"] + contadores["alarmes_falsos"]
    if desconhecidos == 0:
        return 0.0
    return contadores["alarmes_falsos"] / desconhecidos
