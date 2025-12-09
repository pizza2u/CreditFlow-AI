import streamlit as st
import json
from credit_agent import CreditAnalysisAgent

# Configuração da Página
st.set_page_config(page_title="CreditFlow AI", layout="wide", page_icon="🏦")

# Título e Header
st.title("🏦 CreditFlow AI: Automação de Duplicata Escritural")
st.markdown("""
Esta ferramenta automatiza a triagem de crédito para lidar com alto volume de duplicatas.
Ela combina **Cálculo Financeiro (Python)** com **Análise de Risco (IA Generativa)**.
""")

# Sidebar para Configurações
with st.sidebar:
    st.header("Configurações")
    api_key = st.text_input("OpenAI API Key (Opcional)", type="password")
    st.info("Se deixar em branco, o sistema rodará em modo 'Demo/Mock'.")
    
    st.markdown("---")
    st.markdown("**Stack:** Python, Pandas, OpenAI, Streamlit")

# Dados Padrão (JSON de Exemplo) para facilitar o teste
default_json = """
{
    "company_name": "Têxtil Silva S.A.",
    "industry": "Indústria Têxtil",
    "financials": {
        "ativo_circulante": 1500000.00,
        "passivo_circulante": 1100000.00,
        "disponivel": 200000.00,
        "divida_total": 4500000.00,
        "patrimonio_liquido": 5000000.00,
        "receita_liquida": 12000000.00,
        "ebitda": 1800000.00
    },
    "operation": {
        "valor_solicitado": 250000.00
    }
}
"""

# Área Principal
col1, col2 = st.columns([1, 1])

with col1:
    st.subheader("📥 Entrada de Dados (JSON)")
    json_input = st.text_area("Cole o JSON da Duplicata + Balanço aqui:", value=default_json.strip(), height=400)
    analyze_btn = st.button("🔍 Analisar Risco", type="primary")

with col2:
    st.subheader("📊 Parecer do Agente")
    
    if analyze_btn:
        try:
            # 1. Parse do JSON
            data = json.loads(json_input)
            
            # 2. Instancia o Agente e Roda
            with st.spinner('O Agente está calculando índices e redigindo o memo...'):
                agent = CreditAnalysisAgent(data, api_key)
                kpis, report = agent.analyze()
            
            # 3. Exibe Métricas (Dashboard)
            m1, m2, m3 = st.columns(3)
            m1.metric("Liquidez Corrente", kpis['liquidez_corrente'], delta_color="normal")
            m2.metric("Alavancagem (x)", kpis['alavancagem'], delta="-High Risk" if kpis['alavancagem'] > 3.5 else "normal")
            m3.metric("Exp. Patrimônio", f"{kpis['exposicao_pl']}%")
            
            # 4. Exibe o Relatório Texto
            st.success("Análise Concluída!")
            st.markdown("### Memo de Crédito")
            
            # --- CORREÇÃO AQUI: Removi a cor de fundo fixa ---
            st.markdown(f"""
            <div style="padding:20px; border-radius:10px; border-left: 5px solid #ff4b4b;">
            {report}
            </div>
            """, unsafe_allow_html=True)
            # --- FIM DA CORREÇÃO ---
            
        except json.JSONDecodeError:
            st.error("Erro no JSON: Verifique a formatação da entrada.")
        except Exception as e:
            st.error(f"Ocorreu um erro inesperado: {e}")

    else:
        st.info("Aguardando input para iniciar análise...")