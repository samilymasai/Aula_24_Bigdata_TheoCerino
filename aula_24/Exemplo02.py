import pandas as pd
import polars as pl 
from datetime import datetime

ENDERECO_DADOS = r'../dados/'
try:
    print('Obtendo os dados...')

    inicio = datetime.now()

    listas_arquivos = ['202601_NovoBolsaFamilia.csv','202602_NovoBolsaFamilia.csv']

    df_bolsa_familia = None

    for arquivo in listas_arquivos:
        print(f'Processando o arquivos: {arquivo}')

        df = pd.read_csv(ENDERECO_DADOS + arquivo, sep=';', encoding='iso-8859-1')
        print(df.head())

        if df_bolsa_familia is None:
           df_bolsa_familia = df
        else:
            df_bolsa_familia = pd.concat([df_bolsa_familia, df])

    del df


    print(df_bolsa_familia.head())
    print(df_bolsa_familia.shape)
    


    final = datetime.now()
    print(f'Tempo de Execução: {final - inicio}')


except Exception as e:
    print(f'Erro devido pro : {e}')