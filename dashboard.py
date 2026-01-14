import streamlit as st
import plotly.express as px
import pandas as pd
from extract import buscar_dados, SERIES
from engine import processar_dados

st.set_page_config(layout="wide", page_title="Crédito BCB")
st.title("Acompanhamento de Indicadores do Banco Central")

tab_comparativo, tab_individual = st.tabs(["Saldo Devedor", "Outros"])

with tab_comparativo:

    saldos = {
        "Total": buscar_dados("Saldo Devedor Total"),
        "Recursos Livres": buscar_dados("Saldo Devedor Recursos Livres"),
        "Recursos Direcionados": buscar_dados("Saldo Devedor Recursos Direcionados")
    }
    
    lista_processada = []
    for nome, df in saldos.items():
        df_proc = processar_dados(df)
        if df_proc is not None:
            df_exibicao = df_proc[df_proc['data'].dt.year >= 2025].copy()
            df_exibicao['Categoria'] = nome
            lista_processada.append(df_exibicao)
    
    if lista_processada:
        df_comparativo = pd.concat(lista_processada)
        
        fig_comp = px.line(
            df_comparativo, x='data', y='valor', color='Categoria',
            markers=True, title="Evolução dos Saldos Devedores (Em Milhões)"
        )
        fig_comp.update_layout(hovermode="x unified", yaxis_tickformat=',.2f', separators=",.")
        st.plotly_chart(fig_comp, use_container_width=True)

        st.subheader("Projeção para o Próximo Mês (Em Milhões)")
        c1, c2, c3 = st.columns(3)
        
        dados_finais = {cat: df_comparativo[df_comparativo['Categoria'] == cat].iloc[-1] 
                        for cat in df_comparativo['Categoria'].unique()}
        
        with c1:
            st.metric("Total Estimado", f"R$ {dados_finais['Total']['proj_val']:,.2f}", f"{dados_finais['Total']['proj_pct']:.2f}%")
        with c2:
            st.metric("Recursos Livres Estimado", f"R$ {dados_finais['Recursos Livres']['proj_val']:,.2f}", f"{dados_finais['Recursos Livres']['proj_pct']:.2f}%")
        with c3:
            st.metric("Recursos Direcionados Estimado", f"R$ {dados_finais['Recursos Direcionados']['proj_val']:,.2f}", f"{dados_finais['Recursos Direcionados']['proj_pct']:.2f}%")

        st.subheader("Dados Tabulados")
        df_tabela = df_comparativo.pivot(index='data_ref', columns='Categoria', values='valor').reset_index()
        df_tabela['ordem'] = pd.to_datetime(df_tabela['data_ref'], format='%m/%Y')
        df_tabela = df_tabela.sort_values('ordem', ascending=False).drop(columns='ordem')

        for col in ["Total", "Recursos Livres", "Recursos Direcionados"]:
            if col in df_tabela.columns:
                df_tabela[col] = df_tabela[col].apply(lambda x: f"{x:,.2f}".replace(",", "X").replace(".", ",").replace("X", "."))

        st.dataframe(df_tabela, hide_index=True, use_container_width=True)