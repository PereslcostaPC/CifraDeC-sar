from Codificador import codificar
from QuebraCifra import quebracifra
import streamlit as st

st.title("Cifra de César - Português BR")

if "codificado" not in st.session_state:
    st.session_state.codificado = ""
if "decodificado" not in st.session_state:
    st.session_state.decodificado = ""

# --- SEÇÃO CODIFICAR ---
texto = st.text_area("Digite o texto a ser codificado", height=150)

usar_aleatorio = st.checkbox("Usar deslocamento aleatório", value=True)
deslocamento = None
if not usar_aleatorio:
    deslocamento = st.number_input("Deslocamento", min_value=1, max_value=37, value=3, step=1)

if st.button("Codificar"):
    if texto:
        st.session_state.codificado = codificar(texto, desloc=deslocamento)
    else:
        st.warning("Digite um texto a ser codificado")

st.text_area("Texto codificado", value=st.session_state.codificado, height=150)

st.divider()

# --- SEÇÃO DECODIFICAR ---
text = st.text_area("Digite o texto a ser decodificado", height=150)

if st.button("Decodificar"):
    if text:
        st.session_state.decodificado = quebracifra(text)
    else:
        st.warning("Digite um texto a ser decodificado")

st.text_area("Texto decodificado", value=st.session_state.decodificado, height=150)