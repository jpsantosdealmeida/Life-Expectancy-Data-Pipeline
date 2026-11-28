# Global Life Expectancy

Projeto de engenharia de dados em Python e pandas que transforma um CSV histórico de expectativa de vida ao nascer em uma base validada para análise. A etapa Python está concluída, da leitura do arquivo bruto à exportação do CSV tratado. Cada registro representa uma observação de uma entidade em um ano.

## Fonte dos dados

A série [Life expectancy, do Our World in Data](https://ourworldindata.org/grapher/life-expectancy) reúne estimativas de expectativa de vida ao nascer, em anos. A coluna de entidade inclui países, territórios e agregados regionais ou mundiais.

## Pipeline Python

| Etapa | Arquivo | O que faz |
| --- | --- | --- |
| Extração | `src/extract.py` | Lê o CSV com pandas e sinaliza arquivo ausente, vazio ou com erro de interpretação. |
| Transformação | `src/transform.py` | Remove espaços dos cabeçalhos, padroniza os nomes das colunas e cria `Tipo_Codigo`. |
| Validação | `src/validate.py` | Confere a quantidade de linhas, a unicidade de `Entidade + Ano`, o preenchimento dos campos obrigatórios e a expectativa de vida acima de zero. |
| Exportação | `src/load.py` | Cria a pasta de saída quando necessário e grava o CSV tratado sem o índice do pandas. |

O `main.py` executa as quatro etapas. A exportação ocorre após a validação, que também exige uma tabela com pelo menos um registro. `Codigo` aceita valores ausentes.

### Campos da saída

| Campo | Descrição |
| --- | --- |
| `Entidade` | Nome da entidade na fonte |
| `Codigo` | Código da entidade, quando disponível |
| `Ano` | Ano da observação |
| `Expectativa_Vida` | Expectativa de vida ao nascer, em anos |
| `Tipo_Codigo` | Categoria do código |

A classificação usa `SEM_CODIGO` para valores lidos como nulos pelo pandas, `OWID` para códigos com prefixo `OWID_`, `POSSIVEL_ISO` para códigos com três letras e `OUTRO` para os demais valores. `POSSIVEL_ISO` indica apenas o formato do código.

## Como executar no Windows

Na pasta que contém `main.py`, crie o ambiente virtual e instale o pandas.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install pandas
```

O pipeline lê `data/raw/expectativa_de_vida.csv`. O CSV de origem usa os cabeçalhos `Entity`, `Code`, `Year` e `Life expectancy`.

```powershell
.\.venv\Scripts\python.exe main.py
```

A saída é gravada em `data/processed/expectativa_de_vida_tratada.csv`.

## Cenários de validação

A pasta `tests/` contém 12 CSVs preparados para exercitar as regras de qualidade, incluindo dados válidos, tabela vazia, duplicidades, nulos em campos obrigatórios, código ausente permitido, expectativa de vida igual a zero ou negativa, perda de registros e múltiplas falhas.

## Resultado da etapa Python

O CSV bruto e o CSV tratado da mentoria têm **21.565 registros** cada.

| Tipo_Codigo | Registros no CSV tratado |
| --- | ---: |
| `POSSIVEL_ISO` | 19.452 |
| `OWID` | 765 |
| `OUTRO` | 1.348 |
| `SEM_CODIGO` | 0 |

No arquivo da mentoria, os 1.348 códigos preenchidos só com espaços são lidos como texto. Depois de remover os espaços para classificar, a função atribui `OUTRO` a esses registros.

## Próximas etapas

A etapa Python entrega o CSV tratado. A carga no PostgreSQL e o dashboard fazem parte da evolução do projeto.
