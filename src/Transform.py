import pandas as pd
import logging

logger = logging.getLogger(__name__)

# Funções Transformações
def classificacao_codigo(codigo):
    if pd.isna(codigo):
        return 'SEM_CODIGO'

    codigo = codigo.strip()

    if codigo.startswith('OWID_'):
        return 'OWID'
    elif codigo.isalpha() and len(codigo) == 3:
        return 'POSSIVEL_ISO'
    else:
        return 'OUTRO'
    
def transformar_dados(dataframe_original):

    dataframe_copia = dataframe_original.copy(deep=True)
    # Limpando espaços nos nomes das colunas
    dataframe_copia.columns = dataframe_copia.columns.str.strip()

    # Alterando nomes das colunas
    dataframe_copia = dataframe_copia.rename(
    columns={
        "Entity": "Entidade",
        "Code": "Codigo",
        "Year": "Ano",
        "Life expectancy": "Expectativa_Vida"
            }
        )

    # Limpando espaços nos valores das colunas
    dataframe_copia['Entidade'] = dataframe_copia['Entidade'].str.strip()
    dataframe_copia['Codigo'] = dataframe_copia['Codigo'].str.strip()

    # Convertendo códigos vazios em valores ausentes
    dataframe_copia['Codigo'] = dataframe_copia['Codigo'].replace('', None)

    # Classificando os códigos
    dataframe_copia['Tipo_Codigo'] = dataframe_copia['Codigo'].apply(classificacao_codigo)
    dataframe_copia['Tipo_Codigo'] = dataframe_copia['Codigo'].apply(classificacao_codigo)

    logger.info('DataFrame transformado.')
    return dataframe_copia









