import streamlit as st
import pandas as pd


st.set_page_config(page_title="Veiculos", layout="wide")




# Cabeçario=====================
st.header("O Cabeçario")

#Barra Lateral=================
st.sidebar.header("Controlers")

#opção da side barr
opcao = st.sidebar.radio("Forma de visualização: ", ["Tabela", "Gráficos"])

if opcao == "Tabela":
    st.header("Tabela")
    
elif opcao =="Gráficos":
    st.header("Gráficos")