import streamlit as st
import json

with open("playlist.json","r",encoding='utf-8') as arquivo:
    dados = json.load(arquivo)

#-----------------------------------SIDEBAR
st.sidebar.title("mago das playlists")
st.sidebar.image("logo.png")

estilo=st.sidebar.selectbox("escolha um estilo:",dados['estilo'].keys())
artista=st.sidebar.selectbox("escolha:",dados['estilo']['estilo']['artistas'].keys())

#--------------------------------------BODY

st.title(artista)

video,sobre= st.tabs(["video","sobre"])

with video:
    st.video(dados['estilo'][estilo]['artistas'][artista]['musica'])

with sobre:
    nome_arquivo= dados['estilo'][estilo]['artista'][artista]['sobre']

    with open(nome_arquivo, 'r',encoding='utf-8') as arquivo:
        texto=arquivo,read()

st.markdown(texto)










