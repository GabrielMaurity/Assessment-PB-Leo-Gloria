import hashlib
import math


def dimensionar(n, p):
    m = math.ceil(-n * math.log(p) / (math.log(2) ** 2))
    k = max(1, round((m / n) * math.log(2)))
    return m, k


class FiltroBloom:
    def __init__(self, m, k):
        self.m = m
        self.k = k
        # uma lampada por byte: 0 = apagada, 1 = acesa
        self.fileira = bytearray(m)

    def calcular_posicoes(self, identificador):
        posicoes = []
        for i in range(self.k):
            texto = f"{i}-{identificador}"
            numero = int(hashlib.md5(texto.encode()).hexdigest(), 16)
            posicoes.append(numero % self.m)
        return posicoes

    def adicionar(self, identificador):
        for posicao in self.calcular_posicoes(identificador):
            self.fileira[posicao] = 1

    def consultar(self, identificador):
        for posicao in self.calcular_posicoes(identificador):
            if self.fileira[posicao] == 0:
                return False
        return True

    def lampadas_acesas(self):
        return self.fileira.count(1)
