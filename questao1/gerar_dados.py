import argparse
import random


def formatar(numero):
    return f"USR-{numero:08X}"


def gerar_dados(n_historico, n_consultas, proporcao_conhecidos=0.5, semente=None,
                caminho_historico="historico.txt", caminho_consultas="consultas.txt"):
    rnd = random.Random(semente)

    n_conhecidos = int(n_consultas * proporcao_conhecidos)
    n_desconhecidos = n_consultas - n_conhecidos

    # sorteia numeros sem repetir: os primeiros vao pro historico, o resto sao ids que nunca foram registrados
    numeros = rnd.sample(range(16 ** 8), n_historico + n_desconhecidos)
    historico = numeros[:n_historico]
    desconhecidos = numeros[n_historico:]
    conhecidos = rnd.sample(historico, n_conhecidos)

    consultas = conhecidos + desconhecidos
    rnd.shuffle(consultas)

    with open(caminho_historico, "w", encoding="utf-8") as arquivo:
        for numero in historico:
            arquivo.write(formatar(numero) + "\n")

    with open(caminho_consultas, "w", encoding="utf-8") as arquivo:
        for numero in consultas:
            arquivo.write(formatar(numero) + "\n")

    return n_conhecidos, n_desconhecidos


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Gera historico.txt e consultas.txt")
    parser.add_argument("--historico", type=int, default=2_000_000)
    parser.add_argument("--consultas", type=int, default=500_000)
    parser.add_argument("--conhecidos", type=float, default=0.5, help="fração das consultas que está no histórico")
    parser.add_argument("--semente", type=int)
    args = parser.parse_args()

    conhecidos, desconhecidos = gerar_dados(args.historico, args.consultas, args.conhecidos, args.semente)
    print(f"historico.txt: {args.historico} ids")
    print(f"consultas.txt: {args.consultas} ids ({conhecidos} conhecidos, {desconhecidos} desconhecidos)")
