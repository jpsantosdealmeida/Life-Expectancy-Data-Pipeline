import pandas as pd
import logging

logger = logging.getLogger(__name__)

def validar_quantidade_registros(df_original, df_tratado):
    
    quantidade_registros_df_original = len(df_original)
    quantidade_registros_df_tratado = len(df_tratado)
    if quantidade_registros_df_original != quantidade_registros_df_tratado:

        logger.error('Divergência na quantidade de registros. '
            f'Original: {quantidade_registros_df_original} | '
            f'Tratado: {quantidade_registros_df_tratado}.')
        
        raise ValueError( 
            f'Divergência na quantidade de registros. '
            f'Original: {quantidade_registros_df_original} | '
            f'Tratado: {quantidade_registros_df_tratado}.'
        )
    
    logger.info('Quantidade de registros validado. ')
        
    
def validar_dataframe_vazio(df):

    if df.empty:
       
       logger.error('O DataFrame está vazio.')

       raise ValueError(
            'O DataFrame está vazio.'
        )
   
def validar_duplicidades(df):

    if df.duplicated(subset=['Entidade','Ano']).any():

        logger.error('Foram encontrados registros duplicados na combinação das colunas Entidade e Ano.')

        raise ValueError(
            'Foram encontrados registros duplicados '
            'na combinação das colunas Entidade e Ano.'
        )

def validar_valores_nulos(df):

    if df[['Entidade','Ano','Expectativa_Vida','Tipo_Codigo']].isna().any().any():

        logger.error('Foram encontrados valores nulos em colunas obrigatórias.')

        raise ValueError(
            'Foram encontrados valores nulos em colunas obrigatórias.'
        )

def validar_expectativa_vida(df):

    if (df['Expectativa_Vida'] <= 0).any():

        logger.error('Foram encontrados valores menores ou iguais a zero na coluna Expectativa_Vida.')

        raise ValueError(
            'Foram encontrados valores menores ou iguais a zero '
            'na coluna Expectativa_Vida.'
        )


def validar_dados(df_original, df_tratado):
    validar_quantidade_registros(df_original,df_tratado)
    validar_dataframe_vazio(df_tratado)
    validar_duplicidades(df_tratado)
    validar_valores_nulos(df_tratado)
    validar_expectativa_vida(df_tratado)
    logger.info('Função validar dados concluida sem erros')