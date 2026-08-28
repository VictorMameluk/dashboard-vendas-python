from math import prod
import pandas as pd
# pyre-ignore
import streamlit as st 

# # Criando os dados
# dados = {
#     'produto': ['Camiseta', 'Calça', 'Meia', 'Sapato', 'Boné'],
#     'quantidade': [10, 20, 15, 25, 5],
#     'preco': [100, 200, 150, 250, 50]
# }

#tabela = pd.DataFrame(dados)

# Importando planilha
tabela = pd.read_excel('vendas.xlsx')
tabela['Preco_Total'] = tabela['Preco'] * tabela['Quantidade_Vendida']



st.title("Dashboard de vendas")

# Menu suspenso
produto_escolhido = st.sidebar.multiselect('Selecione um produto:', tabela['Produto'].unique())
mes_escolhido = st.sidebar.multiselect('Selecione um mês:', tabela['Mes'].unique())


if produto_escolhido and mes_escolhido:

    #filtrando a tabela por produto e mes.
    tabela_filtrada = tabela[(tabela['Produto'].isin(produto_escolhido)) & (tabela['Mes'].isin(mes_escolhido))]
    
    #criando arquivo csv para download.
    csv = tabela_filtrada.to_csv(index=False, sep=';', decimal=',').encode('utf-8-sig')
    
    #criando botão de download na barra lateral.
    download_tabela = st.sidebar.download_button(
    label='Download da Tabela',
    data=csv,
    file_name='vendas_filtradas.csv',
    mime='text/csv'
    )
    # Cálculo das Métricas
    faturamento_total = tabela_filtrada['Preco_Total'].sum()
    quantidade_vendida = tabela_filtrada['Quantidade_Vendida'].sum()
    preco_medio = tabela_filtrada['Preco'].mean()

    if quantidade_vendida < 40:
        st.warning('Atenção: Pouca quantidade de vendas!')  
    
    # Exibição das Métricas
    coluna1, coluna2, coluna3 = st.columns(3)
    with coluna1:   
        st.metric('Faturamento total', f"R$ {faturamento_total:.2f}")
    with coluna2:    
        st.metric('Quantidade vendida', quantidade_vendida)
    with coluna3: 
        st.metric('Preço médio', f"R$ {preco_medio:.2f}")
        
    # Mostrando os dados filtrados
    #col_esq, col_dir = st.columns(2)
    aba1, aba2, aba3 = st.tabs(['Tabela de vendas', 'Gráfico de vendas', 'Mapa de vendas'])
    with aba1:
        st.dataframe(tabela_filtrada)
    with aba2:
        tabela_grafico = tabela_filtrada.rename(columns={'Quantidade_Vendida': 'Unidades Vendidas'})
        st.bar_chart(tabela_grafico, x='Produto', y='Unidades Vendidas')
    with aba3:
        tabela_grafico = tabela_filtrada.rename(columns={'Preco_Total': 'Preço Total'})
        st.line_chart(tabela_grafico, x='Mes', y='Preço Total', color='Produto')
        

    






