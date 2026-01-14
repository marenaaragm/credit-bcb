import pandas as pd
import numpy as np

def processar_dados(df):
    if df is None or df.empty:
        return None
    
    df = df.sort_values('data').copy()
    
    df['variacao_abs'] = df['valor'].diff()
    crescimento_medio = df['variacao_abs'].tail(12).mean()
    
    ultimo_valor = df['valor'].iloc[-1]
    df['proj_val'] = ultimo_valor + crescimento_medio
    df['proj_pct'] = (crescimento_medio / ultimo_valor) * 100
    
    df['data_ref'] = df['data'].dt.strftime('%m/%Y')
    return df.fillna(0)