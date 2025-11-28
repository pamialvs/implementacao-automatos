# Arquivo: pages/3_Maquina_Turing.py
import streamlit as st
import os
from automata.tm.dtm import DTM

# Configuração do Path
caminhos = [r'C:\Program Files\Graphviz-14.0.4-win32\bin', r'C:\Program Files (x86)\Graphviz-14.0.4-win32\bin']
for c in caminhos:
    if os.path.exists(c): os.environ["PATH"] += os.pathsep + c

st.header("3. Máquina de Turing (MT)")

st.sidebar.header("Configuração")
estados = st.sidebar.text_input("Estados", "q0 q1").split()
input_sym = st.sidebar.text_input("Alfabeto Entrada", "0 1").split()
tape_sym = st.sidebar.text_input("Alfabeto Fita", "0 1 .").split()
branco = st.sidebar.text_input("Símbolo Branco", ".")
inicial = st.sidebar.text_input("Inicial", "q0")
finais = st.sidebar.text_input("Aceitação", "q1").split()

st.sidebar.caption("Regra: estado,leitura,prox_estado,escrita,direcao(L/R/N)")
regras_txt = st.sidebar.text_area("Regras", "q0,1,q0,1,R\nq0,.,q0,0,R\nq0,0,q1,.,N")

try:
    transicoes = {}
    for e in estados: 
        if e not in finais: transicoes[e] = {}

    for linha in regras_txt.strip().split('\n'):
        if linha:
            # q0, 1, q0, 1, R
            origem, leu, prox, escreve, move = linha.split(',')
            
            # DTM espera: transitions[origem][leu] = (prox, escreve, move)
            transicoes[origem.strip()][leu.strip()] = (prox.strip(), escreve.strip(), move.strip())

    dtm = DTM(
        states=set(estados),
        input_symbols=set(input_sym),
        tape_symbols=set(tape_sym),
        transitions=transicoes,
        initial_state=inicial,
        blank_symbol=branco,
        final_states=set(finais)
    )

    st.success("MT Criada com Sucesso!")
    
    # Simulação Visual
    st.subheader("Simulação de Fita")
    fita_input = st.text_input("Entrada da Fita:", "001")
    
    if st.button("Executar MT"):
        try:
            # Mostra o passo a passo (Limitado para não travar em loop infinito)
            gen = dtm.read_input_stepwise(fita_input)
            
            historico = []
            for config in gen:
                historico.append(config)
                if len(historico) > 100:
                    st.warning("Simulação interrompida (mais de 100 passos). Possível Loop.")
                    break
            
            # Mostra o resultado final
            ultima_config = historico[-1]
            fita_str = "".join(ultima_config.tape)
            head = ultima_config.state
            
            st.info(f"Estado Final: {head}")
            st.text(f"Fita Final: {fita_str}")
            
            if dtm.accepts_input(fita_input):
                st.success("✅ CADEIA ACEITA")
            else:
                st.error("❌ CADEIA REJEITADA")
                
        except Exception as e:
            st.error(f"Rejeitada/Travou: {e}")

except Exception as e:
    st.error(f"Erro na definição da MT: {e}")