import pandas as pd
from pathlib import Path
import logging

logger = logging.getLogger(__name__)

# 1. Leitura dos dados
def extrair_dados(caminho):
    try:
        if caminho.is_file():
            csv = pd.read_csv(caminho)
            logger.info('Leitura dos dados executadas')
            return csv
        else:
            logger.error('Arquivo não encontrado')
            raise FileNotFoundError('Arquivo não encontrado')

        
    except pd.errors.EmptyDataError:
        logger.error('Arquivo vazio.')
        raise
    except pd.errors.ParserError:
        logger.error('Arquivo não pode ser interpretado.')
        raise