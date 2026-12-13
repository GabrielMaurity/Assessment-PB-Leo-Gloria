import argparse
import random


def gerar_rede(n, m, componentes=1, semente=None, custo_maximo=1000):
    rnd = random.Random(semente)

    if m < n - componentes:
        raise ValueError(f"precisa de pelo menos {n - componentes} conexoes")

    cidades = list(range(1, n + 1))
    rnd.shuffle(cidades)

    # divide as cidades em grupos que nunca vao se ligar entre si
    cortes = sorted(rnd.sample(range(1, n), componentes - 1))
    limites = [0] + cortes + [n]
    grupos = [cidades[limites[i]:limites[i + 1]] for i in range(componentes)]

    conexoes = []

    # primeiro uma arvore dentro de cada grupo, pra garantir que o grupo e conexo
    for grupo in grupos:
        for i in range(1, len(grupo)):
            outra = grupo[rnd.randrange(i)]
            conexoes.append((grupo[i], outra, rnd.randint(1, custo_maximo)))

    # depois conexoes extras aleatorias, sempre dentro do mesmo grupo
    grupos_validos = [g for g in grupos if len(g) > 1]
    while len(conexoes) < m:
        grupo = rnd.choice(grupos_validos)
        a, b = rnd.sample(grupo, 2)
        conexoes.append((a, b, rnd.randint(1, custo_maximo)))

    rnd.shuffle(conexoes)
    return conexoes


def salvar_rede(caminho, n, conexoes):
    with open(caminho, "w", encoding="utf-8") as arquivo:
        arquivo.write(f"{n} {len(conexoes)}\n")
        for a, b, custo in conexoes:
            arquivo.write(f"{a} {b} {custo}\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Gera um arquivo rede.txt aleatorio")
    parser.add_argument("municipios", type=int)
    parser.add_argument("conexoes", type=int)
    parser.add_argument("-o", "--saida", default="rede.txt")
    parser.add_argument("--componentes", type=int, default=1, help="maior que 1 gera rede desconectada")
    parser.add_argument("--semente", type=int)
    args = parser.parse_args()

    conexoes = gerar_rede(args.municipios, args.conexoes, args.componentes, args.semente)
    salvar_rede(args.saida, args.municipios, conexoes)
    print(f"Gerado {args.saida} com {args.municipios} municipios e {len(conexoes)} conexoes")
