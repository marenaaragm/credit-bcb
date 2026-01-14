import pandas as pd
import requests
import io

SERIES = {
    "INAD 90 PF": 21082,
    "Saldo Devedor Total": 20539,
    "Saldo Devedor Recursos Livres": 20542,
    "Saldo Devedor Recursos Direcionados": 20593,
    "INAD 90 PJ": 21083,
    "INAD 90 Total": 21082,
    "Taxa Média da Carteira de Crédito": 20716,
    "Spread Bancário Médio": 20783,
    "Endividamento Médio das Famílias": 21037,
    "Saldo Provisionado Total": 12975,
    "Saldo Classificado entre E e H": 21085,
    "Créditos baixados como Prejuízo": 12558,
    "Liberações": 20631,
    "Liberações PF": 20632,
    "Liberações PJ": 20633,
    "Prazo Médio da Carteira": 20683,
    "INAD 15 Total": 21077,
    "Comprometimento da Renda com Consumo": 20401,
    "Comprometimento da Renda com Financiamento Imobiliário": 20402,
    "Endividamento Total X Renda Anual": 21037
}

def buscar_dados(nome_serie):
    codigo = SERIES.get(nome_serie)
    if not codigo:
        return None
        
    url = f"https://api.bcb.gov.br/dados/serie/bcdata.sgs.{codigo}/dados?formato=json"
    headers = {'User-Agent': 'Mozilla/5.0'}
    
    try:
        resposta = requests.get(url, headers=headers, timeout=10)
        # Verifica se a resposta é um JSON válido (começa com '[')
        if resposta.status_code == 200 and resposta.text.strip().startswith('['):
            df = pd.read_json(io.StringIO(resposta.text), orient='records')
            df['data'] = pd.to_datetime(df['data'], dayfirst=True)
            df['valor'] = pd.to_numeric(df['valor'])
            return df
    except Exception:
        return None
    return None