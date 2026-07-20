import pandas as pd
import plotly.express as px
import streamlit as st

st.title('Análise Exploratória de Dados- Vendas de carros usados nos EUA')

st.write('Este é um aplicativo de ánalise exploratória de dados para um dataset de vendas de carros usados. Contém informações em gráficos e histogramas e dispersão.')

car_data = pd.read_csv('vehicles_us.csv') # lendo os dados

hist_button = st.button('Criar Gráfico Histograma')

if hist_button: # se o botão for clicado
            # escrever uma mensagem
            st.write('Criando um histograma para o conjunto de dados de anúncios de vendas de carros')
            
            # criar um histograma
            fig = px.histogram(car_data, x="odometer")
        
            # exibir um gráfico Plotly interativo
            st.plotly_chart(fig, use_container_width=True)
        

disp_button = st.button('Criar Gráfico de Dispersão') # criar um botão
        
if disp_button: # se o botão for clicado
            # escrever uma mensagem
            st.write('Criando um gráfico de dispersão para o conjunto de dados de anúncios de vendas de carros')
            
            # criar um histograma
            fig = px.scatter(car_data, x="odometer")
        
            # exibir um gráfico Plotly interativo
            st.plotly_chart(fig, use_container_width=True)
        

# criar uma caixa de seleção
build_histogram = st.checkbox('Criar um histograma')

if build_histogram: # se a caixa de seleção for selecionada
           st.write('Criando um histograma para o conjunto de dados de anúncios de vendas de carros')
           fig= px.histogram(car_data,x="odometer")
           st.plotly_chart(fig, use_container_width=True)
           
build_dispersão= st.checkbox('Criar um gráfico de dispersão')

if build_dispersão:
             st.write('Criando um gráfico de dispersão para o conjunto de dados de anúncios de vendas de carros')
             fig = px.scatter(car_data, x="odometer")
             st.plotly_chart(fig, use_container_width=True)
