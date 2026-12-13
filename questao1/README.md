# Questão 1 — Sentinela (Filtro de Bloom + SQLite)

Para cada identificador consultado, um filtro de Bloom responde rápido:

- **DEFINITIVAMENTE_DESCONHECIDO**: alguma lâmpada do id está apagada, então ele nunca foi registrado. Não vai ao banco.
- **POSSIVELMENTE_CONHECIDO**: todas as lâmpadas estão acesas. O SQLite confere e responde ENCONTRADO ou NÃO_ENCONTRADO.

Precisa só de Python 3 (o `sqlite3` e o `hashlib` já vêm com ele).

## Arquivos

- `bloom.py` - `dimensionar(n, p)` (calcula m e k) e a classe `FiltroBloom` (`calcular_posicoes`, `adicionar`, `consultar`)
- `banco.py` - leitura dos arquivos linha a linha e o banco SQLite (tabela com PRIMARY KEY, que já é indexada)
- `sentinela.py` - constrói o filtro, classifica cada consulta e conta as métricas
- `main.py` - programa principal e relatório
- `gerar_dados.py` - gera `historico.txt` e `consultas.txt`
- `experimentos.py` - roda as configurações A (5%), B (1%) e C (0,1%)
- `testes.py` - testes simples

## Como rodar

Entre na pasta `questao1` primeiro:

```
cd questao1
python gerar_dados.py
python main.py --taxa 0.01
python main.py --taxa 0.05 --id USR-00000001 --id USR-FFFFFFFF
python experimentos.py
python testes.py
```

Parâmetros do `main.py` (nenhum exige mudar o código):

- `--historico` e `--consultas`: arquivos de entrada (padrão: `historico.txt` e `consultas.txt`)
- `--taxa`: taxa desejada de alarmes falsos (`0.01` = 1%)
- `--n`: quantidade esperada de registros (padrão: conta as linhas do histórico)
- `--banco`: arquivo do SQLite (padrão: `sentinela.db`)
- `--saida`: arquivo com a classificação de cada consulta (padrão: `resultado.txt`)
- `--id`: consulta um identificador individual (pode repetir)

## Decisões

- **Uma lâmpada por byte** (`bytearray`): código mais simples. Com bits daria 8 vezes menos memória,
  mas mesmo assim os ~18 MB (1%) são bem menos que os mais de 100 MB de um `set` com 2 milhões de ids.
- **k hashes a partir do MD5**: a posição i vem do hash do texto `"i-id"`, com `% m` para caber na fileira.
- **Taxa observada** = alarmes falsos / (dispensadas + alarmes falsos). As dispensadas são todas desconhecidas
  de verdade, porque o filtro nunca dá falso negativo.

## Testes do professor

Os arquivos de teste enviados pelo professor estão em `testes_professor/`. Rodar de dentro da pasta `questao1`:

```
python main.py --historico testes_professor/fixos/01_basico/historico.txt --consultas testes_professor/fixos/01_basico/consultas.txt
python main.py --historico testes_professor/fixos/02_todas_conhecidas_divisao_zero/historico.txt --consultas testes_professor/fixos/02_todas_conhecidas_divisao_zero/consultas.txt
python main.py --historico testes_professor/fixos/03_todas_desconhecidas/historico.txt --consultas testes_professor/fixos/03_todas_desconhecidas/consultas.txt
python main.py --historico testes_professor/fixos/04_pegadinhas_strings/historico.txt --consultas testes_professor/fixos/04_pegadinhas_strings/consultas.txt
python main.py --historico testes_professor/grandes/grande_200k_100k/historico.txt --consultas testes_professor/grandes/grande_200k_100k/consultas.txt --taxa 0.05
```

Resultados conferidos (taxa 1%, exceto onde indicado):

| Caso | Resultado |
|---|---|
| 01_basico | 6 consultas: 3 encontradas (USR-A, USR-E, USR-C), 3 dispensadas (USR-X duas vezes, USR-Y) |
| 02_todas_conhecidas_divisao_zero | 4 encontradas; taxa observada "não se aplica" (0 desconhecidos, seria 0/0) |
| 03_todas_desconhecidas | 5 dispensadas, nenhuma ida ao banco |
| 04_pegadinhas_strings | diferencia maiúsculas/minúsculas (`USR-ABC` ≠ `Usr-Abc`), aceita espaço no meio do id, distingue ids de 259 e 258 caracteres |
| grande_200k_100k | taxas observadas 4,98% (5%), 1,07% (1%) e 0,11% (0,1%); 20.000 encontrados |
