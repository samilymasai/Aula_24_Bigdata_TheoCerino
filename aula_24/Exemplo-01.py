import pandas as pd
import polars as pl 
from datetime import datetime # Biblioteca que trabalhou com tempo
# Tempo de Execução: 0:00:19.821892



# Lendo Bolsa Familia
try: 
    ENDERECO_DADOS = r'../dados/'
    hora_inicial = datetime.now()
    print('Carregando...')

    df_ja = pl.read_csv(ENDERECO_DADOS + '202601_NovoBolsaFamilia.csv',separator=';',encoding='iso-8859-1')

    #df_ja = pd.read_csv(ENDERECO_DADOS + '202601_NovoBolsaFamilia.csv',sep=';',encoding='iso-8859-1')
                
    print(df_ja.head())

    hora_final = datetime.now()
    print(f'Tempo de Execução: {hora_final - hora_inicial}')


except Exception as e:
    print(f'Erro ao processar as informações: {e}')