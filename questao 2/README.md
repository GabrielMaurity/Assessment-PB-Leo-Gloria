# Conecta Brasil

Trabalho da Questão 2: encontrar as conexões de menor custo que ligam todos os municípios
(Árvore Geradora Mínima) usando o algoritmo de Kruskal com Union-Find.

Precisa só de Python 3, sem bibliotecas externas.

## Arquivos

- `union_find.py` - classe UnionFind (find com compressão de caminho, union por tamanho)
- `kruskal.py` - leitura do arquivo, algoritmo de Kruskal e grupos isolados
- `main.py` - programa principal, relatório e historico.txt
- `gerar_dados.py` - gera redes aleatórias para teste
- `experimentos.py` - roda os cenários A, B, C e a rede desconectada
- `testes.py` - testes simples
- `exemplos/rede_exemplo.txt` - exemplo do enunciado

## Como rodar

Entre na pasta primeiro (as aspas são por causa do espaço no nome):

```
cd "questao 2"
```


```
python main.py exemplos/rede_exemplo.txt
python main.py exemplos/rede_exemplo.txt --consulta 1 7
python main.py dados/rede_c.txt --limite 20
```

Gerar dados:

```
python gerar_dados.py 5000 25000 -o rede.txt
python gerar_dados.py 5000 25000 -o desconectada.txt --componentes 4
```

Experimentos e testes:

```
python experimentos.py
python testes.py
```

## Testes do professor

Os arquivos de teste enviados pelo professor estão em `testes_professor/`. Rodar de dentro da pasta `questao 2`:

```
python main.py testes_professor/fixos/01_basico_agm_unica/rede.txt
python main.py testes_professor/fixos/02_paralelas_lacos_duplicadas/rede.txt
python main.py testes_professor/fixos/03_multiplas_agms_empate/rede.txt
python main.py testes_professor/fixos/04_desconectada_com_isolado/rede.txt
python main.py testes_professor/fixos/05_um_municipio_sem_conexoes/rede.txt
python main.py testes_professor/fixos/06_ciclo_barato_nao_pode_enganar/rede.txt
python main.py testes_professor/grandes/grande_10k_50k/rede.txt --limite 20
```

Resultados conferidos:

| Caso | Conexões | Custo | Situação |
|---|---|---|---|
| 01_basico_agm_unica | 3 | 6 | conectada |
| 02_paralelas_lacos_duplicadas | 3 | 9 | conectada (laços ignorados, duplicadas descartadas) |
| 03_multiplas_agms_empate | 3 | 3 | conectada (empate: qualquer AGM custa 3) |
| 04_desconectada_com_isolado | 3 | 4 | inviável: grupos {1,2,3}, {4,5} e {6} |
| 05_um_municipio_sem_conexoes | 0 | 0 | conectada (1 município não precisa de cabo) |
| 06_ciclo_barato_nao_pode_enganar | 4 | 22 | conectada (a 3-1 é descartada: formaria ciclo) |
| grande_10k_50k | 9.999 | 933.793.857 | conectada (custo conferido com o algoritmo de Prim) |
