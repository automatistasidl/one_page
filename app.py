from datetime import datetime

import streamlit as st
import pandas as pd
import datetime

# 1. CONFIGURAÇÃO DA PÁGINA
st.set_page_config(layout="wide", page_title="Sistema de Produção", page_icon="🏭")

# Configurações iniciais de dados
productions = ['INBOUND', 'PACKING', 'SORTING', 'PICKING']
hours = ['22:00', '23:00', '00:00', '01:00', '02:00', '03:00', '04:00', '05:00']

if 'data' not in st.session_state:
    st.session_state.data = {prod: {hour: 0 for hour in hours} for prod in productions}

# --- ESTILOS CSS ---
st.markdown("""
<style>
    .block-container { padding-top: 1.5rem; }
    .main-title {
        color: #ffffff;
        background: linear-gradient(90deg, #fffff 0%, #182848 100%);
        padding: 20px;
        font-weight: 700;
        text-align: center;
        border-radius: 10px;
        margin-bottom: 25px;
        box-shadow: 0 4px 15px rgba(0,0,0,0.1);
    }
    .custom-card {
        background-color: #f8fbff;
        padding: 15px;
        border-radius: 10px;
        border: 1px solid #dbe9fb;
        margin-bottom: 15px;
    }
    .section-header {
        color: #ffffff;
        background-color: #4a90e2;
        padding: 8px;
        border-radius: 5px;
        font-weight: 600;
        margin-bottom: 15px;
        text-align: center;
    }
</style>
""", unsafe_allow_html=True)

# --- MENU LATERAL (SIDEBAR) ---
with st.sidebar:
    st.image("https://cdn-icons-png.flaticon.com/512/4042/4042171.png", width=80) # Ícone ilustrativo
    st.title("Menu de Controle")
    
    st.markdown("### 📝 Novo Lançamento")
    with st.form("cadastro_sidebar"):
        prod_input = st.selectbox("Setor", productions)
        hour_input = st.selectbox("Horário", hours)
        qty_input = st.number_input("Quantidade", min_value=0, step=1)
        
        submitted = st.form_submit_button("Confirmar Cadastro", use_container_width=True)
        
        if submitted:
            st.session_state.data[prod_input][hour_input] = qty_input
            st.success(f"Registrado!")

    st.markdown("---")
    st.markdown("### ⚙️ Opções")
    if st.button("Limpar Todos os Dados", type="secondary", use_container_width=True):
        st.session_state.data = {prod: {hour: 0 for hour in hours} for prod in productions}
        st.rerun()

# --- CONTEÚDO PRINCIPAL ---
st.markdown('<h1 class="main-title">Sistema de Cadastro de Produção</h1>', unsafe_allow_html=True)

col_tabela, col_resumo = st.columns([2.5, 1], gap='large')

with col_tabela:
    st.markdown('<div class="section-header">Tabela de Monitoramento em Tempo Real</div>', unsafe_allow_html=True)
    
    # Criar DataFrame e transpor
    df = pd.DataFrame(st.session_state.data).T
    
    # Exibir Tabela Interativa
    st.dataframe(df, use_container_width=True, height=350)
    
    # Botão de Download
    csv = df.to_csv().encode('utf-8')
    st.download_button(
        label="📥 Baixar Relatório (CSV)",
        data=csv,
        file_name='producao_diaria.csv',
        mime='text/csv',
    )

with col_resumo:
    st.markdown('<div class="section-header">ONE PAGE</div>', unsafe_allow_html=True)
    # Pega a hora atual e formata
    hora_atual = datetime.datetime.now().strftime('%d/%m/%Y %H:%M:%S')
    st.write(f"Hora atual: {hora_atual}")
    
    for p in productions:
        total = sum(st.session_state.data[p].values())
        
        # Estilizando as métricas dentro de cards
        st.markdown(f"""
        <div class="custom-card">
            <small style="color: #666;">Setor: {p}</small>
            <h2 style="margin:0; color: #1f3d7a;">{total} <span style="font-size: 14px; font-weight: normal;">unidades</span></h2>
        </div>
        """, unsafe_allow_html=True)

# Rodapé formatado
st.markdown("---")
st.caption("🚀 Sistema Interno de Produção | Versão 2.0")