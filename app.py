import streamlit as st
import os

caminhos_graphviz = [
    r'C:\Program Files\Graphviz-14.0.4-win32\bin',
    r'C:\Program Files (x86)\Graphviz-14.0.4-win32\bin'
]
for caminho in caminhos_graphviz:
    if os.path.exists(caminho):
        os.environ["PATH"] += os.pathsep + caminho
        break

st.set_page_config(page_title="Trabalho de Linguagens Formais", page_icon="🤖")

st.title("🤖 Simulador de Autômatos e MT")

st.markdown("""
### Bem-vindo ao Projeto!

Utilize o **menu lateral** (à esquerda) para navegar entre os exercícios:

1.  **AFD:** Autômato Finito Determinístico (Criação e Simulação).
2.  **AFN + Conversão:** Criação de AFN, Visualização e Conversão para AFD.
3.  **Máquina de Turing:** Simulação de fita infinita.

**Bibliotecas utilizadas:** `streamlit`, `automata-lib`, `graphviz`.
""")

st.info("👈 Selecione uma opção no menu ao lado para começar.")