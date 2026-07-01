import pandas as pd #
import polars as pl
from datetime import datetime
# pip install fastparquet

ENDERECO_DADOS = r"../dados/"

try:
    print('Lendo arquivo Parquet')
    inicio = datetime.now()

    # Leitura Direta
    # df_bolsa_familia = pd.read_parquet(ENDERECO_DADOS + 'bolsa_familia.parquet') # 0:00:26.267231
    df_bolsa_familia = pl.read_parquet(ENDERECO_DADOS + 'bolsa_familia.parquet') # 0:00:08.479943
    # print(df_bolsa_familia.head())

    df_filtrado = df_bolsa_familia.filter(pl.col('VALOR PARCELA') > 2500)
    print(df_filtrado.shape)

    # print(df_bolsa_familia.sort('VALOR PARCELA', descending=True).head(20))

    final = datetime.now()
    print(f"\nTotal do tempo gasto {final - inicio}")

except Exception as e:
    print(f'Erro ao ler arquivo parquet {e}')