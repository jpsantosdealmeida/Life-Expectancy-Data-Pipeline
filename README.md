# Global Life Expectancy

Fiz este projeto durante minha mentoria em Engenharia de Dados. Comecei com um CSV de expectativa de vida e fui construindo o pipeline aos poucos, da exploração com pandas até a carga no PostgreSQL. Usei a série histórica de [expectativa de vida do Our World in Data](https://ourworldindata.org/grapher/life-expectancy).

## O passo a passo que segui

### 1. Explorei o CSV antes de transformar os dados

Comecei lendo o arquivo com pandas para entender as quatro colunas: entidade, código, ano e expectativa de vida. Olhei os valores ausentes, a cobertura de anos e os valores extremos. Também filtrei entidades como Brasil, Europa e Mundo para entender o que cada linha representava.

A partir dessa exploração, adotei a combinação de entidade e ano como unidade de análise. Mantive os valores extremos e as lacunas de anos da fonte.

### 2. Padronizei os dados e classifiquei os códigos

Renomeei as colunas para `Entidade`, `Codigo`, `Ano` e `Expectativa_Vida`. Depois, removi espaços extras dos nomes das entidades e dos códigos. Um detalhe que encontrei foi que havia códigos preenchidos só com espaços. Após a limpeza, passei a tratá-los como ausentes.

Criei a coluna `Tipo_Codigo` e usei `apply()` para aplicar a regra a cada código. Separei os valores ausentes em `SEM_CODIGO`, os que começam com `OWID_` em `OWID`, os que têm três letras em `POSSIVEL_ISO` e os demais em `OUTRO`. Usei `POSSIVEL_ISO` porque a regra verifica o formato do código.

### 3. Transformei as conferências em validações no código

No começo, eu imprimia as contagens e conferia os resultados no terminal. Depois, coloquei as regras em funções para interromper o pipeline se a tabela estivesse vazia, se a quantidade de linhas mudasse, se houvesse uma combinação repetida de entidade e ano ou se algum campo obrigatório estivesse ausente. Também incluí a checagem de expectativa de vida igual a zero ou negativa.

Preparei 12 arquivos CSV em `tests/` para exercitar casos válidos e inválidos, incluindo a diferença entre um código ausente, que pode ocorrer, e um ano ausente, que impede a carga.

### 4. Organizei o pipeline e gerei o CSV tratado

Separei a leitura, a transformação, a validação e a gravação nos módulos de `src/`. Deixei o `main.py` responsável pela ordem das etapas. Com isso, passei a gerar `data/processed/expectativa_de_vida_tratada.csv` após a validação, a partir do arquivo bruto em `data/raw/`.

### 5. Modelei e carreguei os dados no PostgreSQL

Criei duas tabelas em `sql/create_table.sql`. A tabela `entidades` guarda uma linha por entidade. A tabela `expectativa_vida` guarda uma observação por entidade e ano e usa o ID da entidade como chave estrangeira.

Carreguei primeiro as entidades e montei um dicionário com seus IDs para preencher a chave estrangeira das observações. Usei `ON CONFLICT DO NOTHING` para ignorar chaves já existentes em uma reexecução. As duas cargas ficam na mesma transação, com `commit` ao concluir e `rollback` se ocorrer uma falha. Também adicionei logs para acompanhar as etapas, da leitura ao encerramento da conexão.

## Resultado

O arquivo bruto e o CSV tratado ficaram com **21.565 registros**. A saída reúne **265 entidades** com observações entre **1543 e 2023**.

| Classificação | Registros |
| --- | ---: |
| `POSSIVEL_ISO` | 19.452 |
| `SEM_CODIGO` | 1.348 |
| `OWID` | 765 |
| `OUTRO` | 0 |

Na execução que acompanhei pelos logs, o pipeline exportou o CSV tratado e chegou ao fim da carga nas duas tabelas. O que aprendi foi a levar as verificações que eu fazia no terminal para dentro do pipeline, para que os dados passem pelas mesmas regras em cada execução.

## Como reproduzir no Windows

1. Crie um banco PostgreSQL e execute `sql/create_table.sql` nele.
2. Copie `credentials.env.example` para `credentials.env` e preencha os dados da conexão.
3. Coloque o CSV de origem em `data/raw/expectativa_de_vida.csv`. Os cabeçalhos esperados no arquivo usado no projeto são `Entity`, `Code`, `Year` e `Life expectancy`.
4. Na raiz do projeto, instale as bibliotecas usadas pelo pipeline e execute o `main.py`.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install pandas "psycopg[binary]" python-dotenv
.\.venv\Scripts\python.exe main.py
```

O resultado em arquivo fica em `data/processed/expectativa_de_vida_tratada.csv`. O histórico da execução fica em `log_pipeline.log`.
