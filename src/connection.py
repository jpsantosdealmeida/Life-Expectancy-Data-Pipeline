import psycopg
import logging

logger = logging.getLogger(__name__)

# Retornar conexao banco de dados
def conexao_database(dbname,user,password,port,host):
    
    conexao = psycopg.connect(
            dbname = dbname,
            user = user,
            password = password,
            port = port,
            host = host)

    
    if conexao:
        logger.info('Conexão iniciada com sucesso.')
        return conexao


