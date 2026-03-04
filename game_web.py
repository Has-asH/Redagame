import streamlit as st
import json
import random

# Configuração da Página
st.set_page_config(page_title="Jogo de Redação", page_icon="📝")

# Estilo CSS para ficar parecido com o app Desktop
st.markdown("""
    <style>
    .stApp {
        background-color: #003366;
        color: white;
    }
    .stMarkdown, .stHeader {
        color: white !important;
    }
    div[data-testid="stMultiSelect"] label {
        color: white !important;
    }
    </style>
    """, unsafe_allow_html=True)

def carregar_redacoes():
    with open("redacoes.json", "r", encoding="utf-8") as f:
        return json.load(f)

# Inicialização do Estado (Session State)
if 'redacoes' not in st.session_state:
    st.session_state.redacoes = carregar_redacoes()
if 'indice_atual' not in st.session_state:
    st.session_state.indice_atual = 0
if 'frases_embaralhadas' not in st.session_state:
    st.session_state.frases_embaralhadas = []
if 'jogo_iniciado' not in st.session_state:
    st.session_state.jogo_iniciado = False

# Título
st.title("📝 Organize a Redação")
st.markdown("### Selecione as frases na ordem **CORRETA**")

# Lógica do Jogo
if st.session_state.indice_atual < len(st.session_state.redacoes):
    dados = st.session_state.redacoes[st.session_state.indice_atual]
    frases_corretas = dados["frases"]
    
    # Preparar frases embaralhadas (apenas uma vez por redação)
    if not st.session_state.frases_embaralhadas:
        # Copia e embaralha (mantendo título fixo se quiser, mas aqui vamos embaralhar tudo exceto o titulo para simplificar a UI web)
        lista_temp = frases_corretas[:]
        titulo = lista_temp[0]
        resto = lista_temp[1:]
        random.shuffle(resto)
        st.session_state.frases_embaralhadas = [titulo] + resto

    # Mostrar Título Fixo
    st.info(f"Tema: {frases_corretas[0]}")

    # Interface de Seleção (Multiselect funciona bem para ordenar)
    st.write("Vá selecionando as frases abaixo na ordem que você acha correta (elas aparecerão na lista):")
    
    # O usuário escolhe a ordem
    escolha_usuario = st.multiselect(
        "Monte o texto:",
        options=st.session_state.frases_embaralhadas,
        default=[]
    )

    # Botão Verificar
    if st.button("Verificar Ordem"):
        if len(escolha_usuario) != len(frases_corretas):
            st.warning("Você precisa selecionar todas as frases antes de verificar!")
        elif escolha_usuario == frases_corretas:
            st.success("Parabéns! A ordem está correta! 🎉")
            st.balloons()
            
            # Botão Próxima
            if st.button("Ir para Próxima Redação"):
                st.session_state.indice_atual += 1
                st.session_state.frases_embaralhadas = [] # Limpa para embaralhar a próxima
                st.rerun()
        else:
            st.error("A ordem está incorreta. Tente novamente.")
            
            # Dica visual simples (comparar posições)
            st.markdown("---")
            st.markdown("### Sua organização atual:")
            for i, frase in enumerate(escolha_usuario):
                if i < len(frases_corretas) and frase == frases_corretas[i]:
                    st.markdown(f"✅ {i+1}. {frase}")
                else:
                    st.markdown(f"❌ {i+1}. {frase}")

else:
    st.success("Você concluiu todas as redações!")
    if st.button("Reiniciar Jogo"):
        st.session_state.indice_atual = 0
        st.session_state.frases_embaralhadas = []
        st.rerun()

# Rodapé
st.markdown("---")
st.caption("Versão Web para Ngrok")