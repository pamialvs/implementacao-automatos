# Arquivo: pages/2_AFN_Conversao.py
import streamlit as st
import os
from automata.fa.nfa import NFA
from automata.fa.dfa import DFA
import graphviz

# Configuração Path
caminhos = [r'C:\Program Files\Graphviz-14.0.4-win32\bin', r'C:\Program Files (x86)\Graphviz-14.0.4-win32\bin']
for c in caminhos:
    if os.path.exists(c): os.environ["PATH"] += os.pathsep + c

# --- FUNÇÃO DE DESENHO PARA AFN/AFD ---
def desenhar_qualquer_automato(automato):
    dot = graphviz.Digraph()
    dot.attr(rankdir='LR')

    for estado in automato.states:
        shape = 'doublecircle' if estado in automato.final_states else 'circle'
        # Convertemos o nome do estado para string (importante na conversão AFD)
        nome_estado = str(estado)
        dot.node(nome_estado, shape=shape)

    dot.node('start', shape='none', label='')
    dot.edge('start', str(automato.initial_state))

    for origem, transicoes in automato.transitions.items():
        for simbolo, destino in transicoes.items():
            label = 'ε' if simbolo == '' else simbolo
            
            # Se for AFN, destino é um conjunto {q1, q2}
            if isinstance(destino, set):
                for d in destino:
                    dot.edge(str(origem), str(d), label=label)
            # Se for AFD, destino é um item só
            else:
                dot.edge(str(origem), str(destino), label=label)
    return dot
# --------------------------------------

st.header("2. AFN e Conversão para AFD")

st.sidebar.header("Configuração AFN")
estados = st.sidebar.text_input("Estados", "q0 q1 q2").split()
alfabeto = st.sidebar.text_input("Alfabeto", "0 1").split()
inicial = st.sidebar.text_input("Inicial", "q0")
finais = st.sidebar.text_input("Finais", "q2").split()
regras_txt = st.sidebar.text_area("Regras", "q0,0,q0 q1\nq0,1,q0\nq1,1,q2")

try:
    transicoes = {}
    for e in estados: transicoes[e] = {}

    for linha in regras_txt.strip().split('\n'):
        if linha:
            partes = linha.split(',')
            origem = partes[0].strip()
            simb = partes[1].strip()
            destinos = set(partes[2].split())
            if simb == 'lambda' or simb == '&': simb = ''
            transicoes[origem][simb] = destinos

    nfa = NFA(
        states=set(estados),
        input_symbols=set(alfabeto),
        transitions=transicoes,
        initial_state=inicial,
        final_states=set(finais)
    )
    
    col1, col2 = st.columns(2)
    with col1:
        st.subheader("AFN Original")
        # Usando nossa função
        st.graphviz_chart(desenhar_qualquer_automato(nfa))

    # Conversão
    dfa_convertido = DFA.from_nfa(nfa)
    
    with col2:
        st.subheader("AFD Convertido")
        # Usando nossa função
        st.graphviz_chart(desenhar_qualquer_automato(dfa_convertido))

    st.divider()
    palavra = st.text_input("Testar palavra:")
    if palavra:
        res_nfa = nfa.accepts_input(palavra)
        res_afd = dfa_convertido.accepts_input(palavra)
        st.write(f"AFN: {res_nfa} | AFD: {res_afd}")

except Exception as e:
    st.error(f"Erro: {e}")