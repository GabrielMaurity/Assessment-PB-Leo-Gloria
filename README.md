# Trabalho final — Questões 1 e 2

Precisa só de Python 3, sem bibliotecas externas.

- **Questão 1 — Sentinela** (filtro de Bloom + SQLite): pasta `questao1/`. Detalhes em `questao1/README.md`.
- **Questão 2 — Conecta Brasil** (Kruskal + Union-Find): pasta `questao 2/`. Detalhes em `questao 2/README.md`.

Cada questão roda **de dentro da sua pasta**. Para trocar de uma para a outra, volte primeiro para a pasta do projeto com `cd ..`.

---

# Comandos para a apresentação (PowerShell)

Todos começam na pasta do projeto (`Assessment-Leo-redes`).

## Questão 1 — Sentinela

Entrar na pasta:

```
cd questao1
```

Rodar os testes automáticos:

```
python testes.py
```

Rodar um teste do professor (troque `01_basico` pelo caso que ele pedir):

```
python main.py --historico testes_professor/fixos/01_basico/historico.txt --consultas testes_professor/fixos/01_basico/consultas.txt
```

Casos do professor: `01_basico`, `02_todas_conhecidas_divisao_zero`, `03_todas_desconhecidas`, `04_pegadinhas_strings`.

Ver a classificação de cada consulta (fica no `resultado.txt`):

```
type resultado.txt
```

Teste grande do professor (200 mil + 100 mil, roda em poucos segundos):

```
python main.py --historico testes_professor/grandes/grande_200k_100k/historico.txt --consultas testes_professor/grandes/grande_200k_100k/consultas.txt
```

Mudar a taxa de alarmes falsos (`0.05` = 5%, `0.01` = 1%, `0.001` = 0,1%):

```
python main.py --historico testes_professor/grandes/grande_200k_100k/historico.txt --consultas testes_professor/grandes/grande_200k_100k/consultas.txt --taxa 0.05
```

Consultar identificadores individuais:

```
python main.py --historico testes_professor/fixos/01_basico/historico.txt --consultas testes_professor/fixos/01_basico/consultas.txt --id USR-A --id USR-Z
```

Rodar com arquivos novos que o professor trouxer (troque o caminho):

```
python main.py --historico C:\caminho\historico.txt --consultas C:\caminho\consultas.txt
```

Gerar dados pequenos e rodar:

```
python gerar_dados.py --historico 10000 --consultas 5000
python main.py
```

Tabela das configurações A, B e C (**demora uns 4 minutos: evitar ao vivo**):

```
python experimentos.py
```

Voltar para a pasta do projeto:

```
cd ..
```

## Questão 2 — Conecta Brasil

Entrar na pasta (as aspas são por causa do espaço no nome):

```
cd "questao 2"
```

Rodar os testes automáticos:

```
python testes.py
```

Exemplo do enunciado (6 conexões, custo 33):

```
python main.py exemplos/rede_exemplo.txt
```

Ver o histórico da construção da rede:

```
type historico.txt
```

Rodar um teste do professor (troque o nome do caso):

```
python main.py testes_professor/fixos/04_desconectada_com_isolado/rede.txt
```

Casos do professor: `01_basico_agm_unica`, `02_paralelas_lacos_duplicadas`, `03_multiplas_agms_empate`, `04_desconectada_com_isolado`, `05_um_municipio_sem_conexoes`, `06_ciclo_barato_nao_pode_enganar`.

Teste grande do professor (10 mil municípios, 50 mil conexões), mostrando só 20 conexões:

```
python main.py testes_professor/grandes/grande_10k_50k/rede.txt --limite 20
```

Consultar se dois municípios estão conectados:

```
python main.py exemplos/rede_exemplo.txt --consulta 1 7 --consulta 2 5
```

Rodar com um arquivo novo que o professor trouxer (troque o caminho):

```
python main.py C:\caminho\rede.txt
```

Gerar uma rede conectada e uma desconectada:

```
python gerar_dados.py 100 500 -o rede.txt
python gerar_dados.py 100 500 -o desconectada.txt --componentes 3
python main.py desconectada.txt
```

Tabela dos cenários A, B, C e da rede desconectada:

```
python experimentos.py
```

Voltar para a pasta do projeto:

```
cd ..
```

## Se algo der errado

- **"No such file or directory"**: confira se está na pasta certa. O comando `pwd` mostra onde você está.
- **"python não é reconhecido"**: tente `py` no lugar de `python`.
- Os arquivos gerados pelo programa (`resultado.txt`, `historico.txt`, `sentinela.db`) ficam na pasta onde o comando foi rodado.
