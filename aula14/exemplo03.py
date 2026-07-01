# import pandas as pd 
import polars as pl
import matplotlib.pyplot as pyl
import numpy as np
from datetime import datetime
# pip install fastparquet

ENDERECO_DADOS = r"../dados/"

try:
    print('Lendo arquivo Parquet')
    inicio = datetime.now()

    # Leitura Preguiçosa
    df_plano_execucao = pl.scan_parquet(ENDERECO_DADOS + 'bolsa_familia.parquet') # 0:00:08.479943

    df_bolsa_familia = df_plano_execucao.collect()
    print(df_bolsa_familia.head(10))

    # df_filtrado = df_bolsa_familia.filter(pl.col('VALOR PARCELA') > 2500)
    # print(df_filtrado.shape)

    # print(df_bolsa_familia.sort('VALOR PARCELA', descending=True).head(20))

    
    print(f"\nTotal do tempo gasto {final - inicio}")

except Exception as e:
    print(f'Erro ao ler arquivo parquet {e}')


try:
    array_valor_parcela = np.array(df_bolsa_familia('VALOR PARCELA'))

except Exception as e:
    print(f'Erro ao obter o Array {e}')




try:
    plt.boxplot(array_valor_parcela, vert=False)
    plt.title('Distribuição Bolsa Familia')

    final = datetime.now()
    print(f"\nTotal do tempo gasto {final - inicio}")
    plt.show()

except Exception as e:
    print(f'Erro ao Plotar o Gráfico {e}')