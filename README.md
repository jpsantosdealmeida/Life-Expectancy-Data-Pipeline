<div align="center">

# Life Expectancy Data Pipeline

**Pipeline ETL para processamento de dados históricos sobre expectativa de vida.**

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-4169E1?style=for-the-badge&logo=postgresql&logoColor=white)

[Visão geral](#visão-geral) • [Arquitetura](#arquitetura-do-pipeline) • [Qualidade](#qualidade-dos-dados) • [Modelagem](#modelagem-relacional) • [Execução](#como-executar)

</div>

---

## Visão geral

Desenvolvi este projeto durante meus estudos em Engenharia de Dados, utilizando a série histórica de expectativa de vida do [Our World in Data](https://ourworldindata.org/grapher/life-expectancy).

O objetivo foi construir um pipeline completo, desde a exploração dos dados brutos até o armazenamento em um banco relacional, priorizando qualidade, integridade e separação de responsabilidades.

<div align="center">

| Registros processados | Entidades | Período | Cenários de validação |
| :---: | :---: | :---: | :---: |
| **21.565** | **265** | **1543–2023** | **12** |

</div>

## Arquitetura do pipeline

```mermaid
flowchart TD
    A[CSV original - OWID] --> B[Extract]
    B --> C[Transform]
    C --> D[Validate]
    D --> E[CSV processado]
    E --> F[Load]
    F --> G[(PostgreSQL)]
    D -. Falha na validação .-> H[Interrupção do pipeline]
    F -. Falha na carga .-> I[Rollback]
```

| Etapa | Responsabilidade |
| :--- | :--- |
| **Extract** | Leitura do CSV original com Pandas. |
| **Transform** | Padronização das colunas, limpeza e classificação dos códigos. |
| **Validate** | Verificação da qualidade e integridade dos dados. |
| **Load** | Exportação do CSV tratado e carga relacional no PostgreSQL. |
| **Main** | Orquestração das etapas e controle das transações. |

## Exploração e transformação

Antes de implementar o pipeline, explorei os dados com Pandas para entender a cobertura histórica, os valores ausentes e o significado de cada observação.

Adotei a combinação **entidade + ano** como unidade de análise. Preservei os valores extremos e as lacunas históricas da fonte, sem preencher artificialmente os anos ausentes.

Durante a limpeza, identifiquei códigos preenchidos apenas com espaços. Após a padronização, esses valores passaram a ser tratados como ausentes.

### Classificação dos códigos

| Classificação | Regra | Registros |
| :--- | :--- | ---: |
| `POSSIVEL_ISO` | Código formado por três letras | 19.452 |
| `SEM_CODIGO` | Código ausente | 1.348 |
| `OWID` | Código iniciado por `OWID_` | 765 |
| `OUTRO` | Demais formatos | 0 |
| **Total** | | **21.565** |

> A classificação `POSSIVEL_ISO` verifica somente o formato do código, não sua validade oficial no padrão ISO.

## Qualidade dos dados

As verificações inicialmente realizadas no terminal foram convertidas em funções de validação reutilizáveis.

| Validação | Regra |
| :--- | :--- |
| DataFrame vazio | Não permitido |
| Quantidade de registros | Preservada após a transformação |
| Duplicidades | Combinação entidade + ano deve ser única |
| Campos obrigatórios | Entidade, ano, expectativa de vida e tipo de código não podem ser nulos |
| Código ausente | Permitido |
| Expectativa de vida | Deve ser maior que zero |

A pasta `tests/` contém 12 arquivos CSV preparados para exercitar cenários válidos e inválidos, incluindo perda de registros e múltiplas falhas.

## Modelagem relacional

Os dados foram organizados em duas tabelas, separando o cadastro das entidades das observações históricas.

<div align="center">
  <img src="sql/Diagrama%20Projeto.png" alt="Diagrama relacional das tabelas entidades e expectativa de vida" width="760">
</div>

| Tabela | Responsabilidade |
| :--- | :--- |
| `entidades` | Cadastro único das entidades e classificação dos códigos. |
| `expectativa_vida` | Observações históricas por entidade e ano. |

### Decisões técnicas

- **Integridade referencial:** chave estrangeira para relacionar as observações às entidades.
- **Chave primária composta:** impede registros repetidos para uma mesma entidade e ano.
- **Dicionário de IDs:** permite localizar o identificador da entidade sem percorrer repetidamente uma lista.
- **Reexecução:** `ON CONFLICT DO NOTHING` evita inserir novamente chaves existentes.
- **Transações:** as duas cargas compartilham a mesma transação, com `commit` ao concluir e `rollback` em caso de falha.
- **Logging:** registro das etapas e das falhas durante a execução.

## Estrutura do projeto

```text
.
├── data/
│   ├── raw/
│   │   └── expectativa_de_vida.csv
│   └── processed/
│       └── expectativa_de_vida_tratada.csv
├── src/
│   ├── connection.py
│   ├── extract.py
│   ├── transform.py
│   ├── validate.py
│   └── load.py
├── sql/
│   ├── create_table.sql
│   └── Diagrama Projeto.png
├── tests/                      # 12 cenários em CSV
├── main.py
├── credentials.env.example
├── requirements.txt
├── .gitignore
└── README.md
```

## Como executar

### 1. Preparar o ambiente (Windows)

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install pandas "psycopg[binary]" python-dotenv
```

### 2. Configurar o PostgreSQL

Crie um banco de dados e execute o script [`sql/create_table.sql`](sql/create_table.sql).

Copie o arquivo de configuração:

```powershell
Copy-Item credentials.env.example credentials.env
```

Preencha `credentials.env` com os dados da sua conexão. Não versione suas credenciais.

### 3. Preparar os dados

O CSV original deve estar em `data/raw/expectativa_de_vida.csv`, com os cabeçalhos `Entity`, `Code`, `Year` e `Life expectancy`.

### 4. Executar o pipeline

```powershell
.\.venv\Scripts\python.exe main.py
```

### Saídas

| Destino | Resultado |
| :--- | :--- |
| `data/processed/expectativa_de_vida_tratada.csv` | Dados tratados e validados |
| PostgreSQL | Dados organizados nas duas tabelas relacionais |
| `log_pipeline.log` | Histórico da execução |

## Aprendizados

O principal aprendizado foi transformar uma exploração de dados em um processo automatizado e reutilizável.

Durante o desenvolvimento, aprofundei meus conhecimentos em modularização, tratamento de exceções, qualidade de dados, modelagem relacional e controle de transações.

Mais do que utilizar Python e SQL, passei a entender melhor as decisões envolvidas na construção de um pipeline de dados e a importância de incorporar as verificações de qualidade ao próprio código.

---

**Fonte dos dados:** [Our World in Data — Life expectancy](https://ourworldindata.org/grapher/life-expectancy).
