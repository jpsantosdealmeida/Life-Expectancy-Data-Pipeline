from pathlib import Path
from src.extract import extrair_dados
from src.transform import transformar_dados
from src.validate import validar_dados
from src.load import exportar_csv,carregar_entidades,obter_entidades,carregar_expectativa_vida
from src.connection import conexao_database
from os import getenv
from dotenv import load_dotenv
import logging

# Definindo configuração log
logging.basicConfig(filename='log_pipeline.log',filemode='a',encoding='utf=8', level=logging.INFO,
format='%(asctime)s | %(levelname)s | %(name)s | %(message)s')

logger = logging.getLogger(__name__)

def main():
    
    caminho_base = Path(__file__).resolve().parent
    caminho_credenciais = caminho_base / 'credentials.env'
    caminho_csv = caminho_base / 'data' / 'raw' / 'expectativa_de_vida.csv'
    caminho_csv_tratado = caminho_base / 'data' / 'processed' / 'expectativa_de_vida_tratada.csv'

    # Extraindo dados df cru
    df_raw = extrair_dados(caminho_csv)

    # Transformando os dados
    df_tratado = transformar_dados(df_raw)

    # Validando a transformação
    validar_dados(df_raw,df_tratado)

    # Exportando csv
    exportar_csv(df_tratado,caminho_csv_tratado)

    # Definindo df entidades e expectativa_vida

    df_csv_entidades = df_tratado[['Entidade','Codigo','Tipo_Codigo']].drop_duplicates()

    df_csv_expec_vida = df_tratado[['Entidade','Ano','Expectativa_Vida']]

    # Carregando e buscando .env credenciais
    load_dotenv(caminho_credenciais)

    nome_banco = getenv('DB_NAME')
    usuario_banco = getenv('DB_USER')
    senha_banco = getenv('DB_PASSWORD')
    porta_banco = getenv('DB_PORT')
    host_banco = getenv('DB_HOST')

    

    conexao = None
    cursor = None

    try:
        # Conexao Database e Cursor
        conexao = conexao_database(nome_banco,usuario_banco,senha_banco,porta_banco,host_banco)
        cursor = conexao.cursor()

        # Inserindo dados tratados na tabela Entidades
        carregar_entidades(cursor,df_csv_entidades)

        # Buscando dict entidades
        dicionario_entidades = obter_entidades(cursor)

        # Carregando dados trratados na tabela Expectaviva Vida
        carregar_expectativa_vida(cursor,df_csv_expec_vida,dicionario_entidades)

        conexao.commit()
        logger.info('Dados Inseridos nas tabelas Entidades e Expectativa Vida')
    except Exception as erro:
        if conexao:
            conexao.rollback()
            logging.warning('Rollback executado.')

        logger.error(f"Erro na transação, rollback executado: {erro}.")
        raise
    
    finally:

        if cursor is not None:
            cursor.close()
            logger.info('Cursor fechado.')
        if conexao is not None:
            conexao.close()
            logger.info('Conexão encerrada.')


if __name__ == '__main__':
    main()