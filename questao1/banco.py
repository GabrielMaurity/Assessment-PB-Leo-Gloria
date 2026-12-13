import os
import sqlite3

TAMANHO_LOTE = 50000


def ler_ids(caminho):
    # le uma linha por vez, sem carregar o arquivo inteiro na memoria
    with open(caminho, encoding="utf-8") as arquivo:
        for linha in arquivo:
            identificador = linha.strip()
            if identificador:
                yield identificador


def contar_ids(caminho):
    total = 0
    for _ in ler_ids(caminho):
        total += 1
    return total


def criar_banco(caminho_historico, caminho_banco):
    if os.path.exists(caminho_banco):
        os.remove(caminho_banco)

    conexao = sqlite3.connect(caminho_banco)
    conexao.execute("PRAGMA journal_mode = OFF")
    conexao.execute("PRAGMA synchronous = OFF")
    conexao.execute("CREATE TABLE historico (id TEXT PRIMARY KEY)")

    lote = []
    for identificador in ler_ids(caminho_historico):
        lote.append((identificador,))
        if len(lote) == TAMANHO_LOTE:
            conexao.executemany("INSERT OR IGNORE INTO historico VALUES (?)", lote)
            lote = []
    if lote:
        conexao.executemany("INSERT OR IGNORE INTO historico VALUES (?)", lote)

    conexao.commit()
    return conexao


def abrir_banco(caminho_banco):
    if not os.path.exists(caminho_banco):
        raise FileNotFoundError(f"banco '{caminho_banco}' nao existe")
    return sqlite3.connect(caminho_banco)


def existe_no_banco(conexao, identificador):
    cursor = conexao.execute("SELECT 1 FROM historico WHERE id = ?", (identificador,))
    return cursor.fetchone() is not None
