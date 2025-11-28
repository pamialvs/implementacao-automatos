# Arquivo: pages/1_AFD.py
import streamlit as st
import os
from automata.fa.dfa import DFA
import graphviz

# --- CONFIGURAÇÃO DO PATH DO GRAPHVIZ ---
caminhos = [r'C:\Program Files\Graphviz-14.0.4-win32\bin', r'C:\Program Files (x86)\Graphviz-14.0.4-win32\bin']
for c in caminhos:
    if os.path.exists(c): os.environ["PATH"] += os.pathsep + c

# --- FUNÇÃO MÁGICA DE DESENHO (SOLUÇÃO DO ERRO) ---
def desenhar_automato(automato, label=""):
    # Cria um gráfico novo usando a biblioteca simples
    dot = graphviz.Digraph(comment=label)
    dot.attr(rankdir='LR')

    # 1. Estados
    for estado in automato.states:
        if estado in automato.final_states:
            dot.node(estado, shape='doublecircle')
        else:
            dot.node(estado, shape='circle')

    # 2. Estado Inicial
    dot.node('start', shape='none', label='')
    dot.edge('start', automato.initial_state)

    # 3. Transições
    for origem, transicoes in automato.transitions.items():
        for simbolo, destino in transicoes.items():
            # No AFD o destino é um estado único (string)
            dot.edge(origem, destino, label=simbolo)
            
    return dot

st.header("1. Autômato Finito Determinístico (AFD)")

st.sidebar.header("Configuração")
estados = st.sidebar.text_input("Estados (ex: q0 q1)", "q0 q1").split()
alfabeto = st.sidebar.text_input("Alfabeto (ex: a b)", "a b").split()
inicial = st.sidebar.text_input("Estado Inicial", "q0")
finais = st.sidebar.text_input("Estados Finais", "q1").split()

st.sidebar.subheader("Transições")
texto_regras = st.sidebar.text_area("Regras (uma por linha)", "\nq1,a,q0\nq1,b,q1")

try:
    transicoes = {}
    for estado in estados: transicoes[estado] = {}
    
    for linha in texto_regras.strip().split('\n'):
        if linha:
            origem, simb, dest = linha.split(',')
            transicoes[origem.strip()][simb.strip()] = dest.strip()

    # Cria o AFD
    dfa = DFA(
        states=set(estados),
        input_symbols=set(alfabeto),
        transitions=transicoes,
        initial_state=inicial,
        final_states=set(finais)
    )

    st.subheader("Diagrama do Autômato")
    
    # --- AQUI MUDOU: Usamos nossa função em vez de .show_diagram() ---
    grafico = desenhar_automato(dfa, "Meu AFD")
    st.graphviz_chart(grafico)
    # ----------------------------------------------------------------

    st.divider()
    st.subheader("Simulador")
    teste = st.text_input("Digite uma palavra para testar:")
    if teste:
        if dfa.accepts_input(teste):
            st.success(f"A cadeia '{teste}' foi **ACEITA**!")
        else:
            st.error(f"A cadeia '{teste}' foi **REJEITADA**!")

except Exception as e:
    st.error(f"Erro: {e}")