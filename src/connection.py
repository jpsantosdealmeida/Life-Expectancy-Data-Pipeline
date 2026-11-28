import psycopg
from pathlib import Path
import pandas as pd

# CAMINHO BASE
caminho_base = Path(__file__).cwd()

# CAMINHO CSV
caminho_csv = caminho_base / 'data' / 'processed' / 'expectativa_de_vida_tratada.csv'

# TRANSFORMANDO EM OBJ PANDAS
pd_csv = pd.read_csv(caminho_csv)
pd_csv.columns = pd_csv.columns.str.strip()

# SELECIONANDO COLUNAS E REMOVENDO DUPLICATAS
df_csv_tratado = pd_csv[['Entidade','Codigo','Tipo_Codigo']].drop_duplicates()






conexao = psycopg.connect(
    dbname = 'projeto_expec_vida',
    user = 'postgres',
    password = 'marcos28',
    port='5432'
)

cursor = conexao.cursor()
for linha in df_csv_tratado.itertuples():
    # Tratando os nulos 
    codigo = None if pd.isna(linha.Codigo) else linha.Codigo

    cursor.execute('INSERT INTO ENTIDADES(entidade,codigo_entidade,tipo_codigo) VALUES (%s,%s,%s) ON CONFLICT (entidade) DO NOTHING',(linha.Entidade,codigo,linha.Tipo_Codigo))

conexao.commit()

import psycopg
from pathlib import Path
import pandas as pd

# CAMINHO BASE
caminho_base = Path(__file__).cwd()

# CAMINHO CSV
caminho_csv = caminho_base / 'data' / 'processed' / 'expectativa_de_vida_tratada.csv'

# TRANSFORMANDO EM OBJ PANDAS
pd_csv = pd.read_csv(caminho_csv)
pd_csv.columns = pd_csv.columns.str.strip()

# SELECIONANDO COLUNAS E REMOVENDO DUPLICATAS
df_csv_tratado = pd_csv[['Entidade','Codigo','Tipo_Codigo']].drop_duplicates()






conexao = psycopg.connect(
    dbname = 'projeto_expec_vida',
    user = 'postgres',
    password = 'marcos28',
    port='5432'
)

cursor = conexao.cursor()
for linha in df_csv_tratado.itertuples():
    # Tratando os nulos 
    codigo = None if pd.isna(linha.Codigo) else linha.Codigo
    
    cursor.execute('INSERT INTO ENTIDADES(entidade,codigo_entidade,tipo_codigo) VALUES (%s,%s,%s) ON CONFLICT (entidade) DO NOTHING',(linha.Entidade,codigo,linha.Tipo_Codigo))

conexao.commit()
import psycopg
from pathlib import Path
import pandas as pd

# CAMINHO BASE
caminho_base = Path(__file__).cwd()

# CAMINHO CSV
caminho_csv = caminho_base / 'data' / 'processed' / 'expectativa_de_vida_tratada.csv'

# TRANSFORMANDO EM OBJ PANDAS
pd_csv = pd.read_csv(caminho_csv)
pd_csv.columns = pd_csv.columns.str.strip()

# SELECIONANDO COLUNAS E REMOVENDO DUPLICATAS
df_csv_tratado = pd_csv[['Entidade','Codigo','Tipo_Codigo']].drop_duplicates()






conexao = psycopg.connect(
    dbname = 'projeto_expec_vida',
    user = 'postgres',
    password = 'marcos28',
    port='5432'
)

cursor = conexao.cursor()
for linha in df_csv_tratado.itertuples():
    # Tratando os nulos 
    codigo = None if pd.isna(linha.Codigo) else linha.Codigo
    
    cursor.execute('INSERT INTO ENTIDADES(entidade,codigo_entidade,tipo_codigo) VALUES (%s,%s,%s) ON CONFLICT (entidade) DO NOTHING',(linha.Entidade,codigo,linha.Tipo_Codigo))

conexao.commit()
cursor.close()
conexao.close()