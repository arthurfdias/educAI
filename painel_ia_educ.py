# painel_ia_educacao.py

import streamlit as st
import pandas as pd
import sqlite3
import requests
from bs4 import BeautifulSoup
from scholarly import scholarly
from apscheduler.schedulers.background import BackgroundScheduler
from datetime import datetime
import openpyxl

# ---------- FUNÇÕES DE BUSCA ----------

def buscar_google_academico(termo):
    resultados = []
    search_query = scholarly.search_pubs(termo)
    for i in range(5):
        try:
            artigo = next(search_query)
            resultados.append({
                'Título': artigo.get('bib', {}).get('title', ''),
                'Autores': artigo.get('bib', {}).get('author', ''),
                'Ano': artigo.get('bib', {}).get('pub_year', ''),
                'Fonte': 'Google Acadêmico',
                'Link': artigo.get('pub_url', ''),
                'Data': datetime.today().strftime('%Y-%m-%d')
            })
        except StopIteration:
            break
    return resultados

def buscar_unesco():
    url = "https://www.unesco.org/en/artificial-intelligence"
    response = requests.get(url)
    soup = BeautifulSoup(response.text, 'html.parser')
    projetos = []
    for link in soup.find_all('a', href=True):
        if 'education' in link['href']:
            projetos.append({
                'Título': link.text.strip(),
                'Fonte': 'UNESCO',
                'Link': link['href'],
                'Ano': '',
                'Autores': '',
                'Data': datetime.today().strftime('%Y-%m-%d')
            })
    return projetos

# ---------- CLASSIFICAÇÃO ----------

def classificar_projetos(lista):
    for item in lista:
        titulo = item.get("Título", "").lower()
        if "tutor" in titulo:
            item["Tipo"] = "Tutoria Inteligente"
        elif "avaliação" in titulo:
            item["Tipo"] = "Avaliação Automatizada"
        elif "personalização" in titulo or "adaptativo" in titulo:
            item["Tipo"] = "Ensino Personalizado"
        elif "gestão" in titulo:
            item["Tipo"] = "Gestão Educacional"
        else:
            item["Tipo"] = "Outro"
    return lista

# ---------- BANCO DE DADOS ----------

def salvar_dados(lista):
    conn = sqlite3.connect("projetos_ia.db")
    df = pd.DataFrame(lista)
    df.to_sql("projetos", conn, if_exists="append", index=False)
    conn.close()

def carregar_dados():
    conn = sqlite3.connect("projetos_ia.db")
    df = pd.read_sql("SELECT * FROM projetos", conn)
    conn.close()
    return df

# ---------- EXPORTAÇÃO ----------

def exportar_para_excel(df):
    df.to_excel("projetos_ia_educacao.xlsx", index=False)

# ---------- AGENDAMENTO ----------

def tarefa_diaria():
    resultados = []
    resultados += buscar_google_academico("inteligência artificial na educação")
    resultados += buscar_unesco()
    resultados_classificados = classificar_projetos(resultados)
    salvar_dados(resultados_classificados)

scheduler = BackgroundScheduler()
scheduler.add_job(tarefa_diaria, 'cron', hour=17, minute=0)
scheduler.start()

# ---------- INTERFACE STREAMLIT ----------

st.set_page_config(page_title="Painel IA na Educação", layout="wide")
st.title("Painel de Projetos de IA na Educação")

dados = carregar_dados()

# Filtros
filtro_fonte = st.multiselect("Filtrar por Fonte", options=dados['Fonte'].unique())
filtro_tipo = st.multiselect("Filtrar por Tipo de Projeto", options=dados['Tipo'].unique())

# Aplicar filtros
if filtro_fonte:
    dados = dados[dados['Fonte'].isin(filtro_fonte)]
if filtro_tipo:
    dados = dados[dados['Tipo'].isin(filtro_tipo)]

st.dataframe(dados)

if st.button("Exportar para Excel"):
    exportar_para_excel(dados)
    st.success("Arquivo Excel gerado com sucesso!")
