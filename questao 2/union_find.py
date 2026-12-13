class UnionFind:
    def __init__(self, n):
        # posicao 0 nao e usada, os municipios vao de 1 ate n
        self.pai = list(range(n + 1))
        self.tamanho = [1] * (n + 1)
        self.grupos = n

    def find(self, x):
        raiz = x
        while self.pai[raiz] != raiz:
            raiz = self.pai[raiz]

        # compressao de caminho: todo mundo no caminho passa a apontar direto pra raiz
        while self.pai[x] != raiz:
            proximo = self.pai[x]
            self.pai[x] = raiz
            x = proximo

        return raiz

    def union(self, a, b):
        raiz_a = self.find(a)
        raiz_b = self.find(b)

        if raiz_a == raiz_b:
            return False

        # uniao por tamanho: o grupo menor fica embaixo do maior
        if self.tamanho[raiz_a] < self.tamanho[raiz_b]:
            raiz_a, raiz_b = raiz_b, raiz_a

        self.pai[raiz_b] = raiz_a
        self.tamanho[raiz_a] += self.tamanho[raiz_b]
        self.grupos -= 1
        return True

    def conectados(self, a, b):
        return self.find(a) == self.find(b)
