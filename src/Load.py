import pandas as pd
import logging

logger = logging.getLogger(__name__)

# Exportando o df para o caminho passado
def exportar_csv(df, caminho):
    caminho.parent.mkdir(parents=True,exist_ok=True)
    df.to_csv(caminho,index=False)
    logger.info(f'DataFrame Exportado para {caminho}')

# Carregar Entidades DB
def carregar_entidades(cursor, dataframe):
    # INSERINDO DADOS NA TABELA ENTIDADES
    for linha in dataframe.itertuples(index=False):
    # TRATANDO VALORES NULOS
        codigo = None if pd.isna(linha.Codigo) else linha.Codigo
        cursor.execute('INSERT INTO ENTIDADES(entidade,codigo_entidade,tipo_codigo) VALUES (%s,%s,%s) ON CONFLICT (entidade) DO NOTHING',(linha.Entidade,codigo,linha.Tipo_Codigo))
    logger.info('Dados tratados inseridos na tabela entidades ')

def obter_entidades(cursor):
    cursor.execute('SELECT entidade, id_entidade FROM ENTIDADES')
    return dict(cursor.fetchall())

def carregar_expectativa_vida(cursor, dataframe, entidades):
    for linha in dataframe.itertuples(index=False):
        id_entidade = entidades[linha.Entidade]
        cursor.execute('INSERT INTO EXPECTATIVA_VIDA(id_entidade,ano,expectativa_vida) VALUES (%s,%s,%s) ON CONFLICT (id_entidade, ano) DO NOTHING',(id_entidade,linha.Ano,linha.Expectativa_Vida))
    logger.info('Dados tratados inseridos na tabela expectativa_vida ')