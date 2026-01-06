import streamlit as st
import pandas as pd

# ============= CONFIGURAÇÃO DA PÁGINA DE DETALHES =============
st.set_page_config(
    page_title="Detalhes - Monitor Vigia",
    page_icon="📋",
    layout="wide"
)

# Estilo simples para a tabela
st.markdown("""
<style>
    h1 { color: #1f77b4; }
    .dataframe { width: 100% !important; }
</style>
""", unsafe_allow_html=True)

# ============= FUNÇÃO DE CARREGAMENTO (Mesma do app principal) =============
@st.cache_data(ttl=300)
def carregar_dados():
    try:
        dados = {
            'uso_disco': pd.read_excel('dados/Uso de Disco - Outubro 2025.xlsx'),
            'retencao': pd.read_excel('dados/Tempo de Retenção - Outubro 2025.xlsx'),
            'ntp': pd.read_excel('dados/ntp_10_2025.xlsx', sheet_name='Clientes Conhecidos'),
            'insumos': pd.read_excel('dados/Insumos - Outubro 2025.xlsx', sheet_name='Estoque'),
            'dias_gravacao': pd.read_excel('dados/Dias de Gravação - Outubro 2025.xlsx')
        }
        
        return dados
    except Exception as e:
        st.error(f"Erro ao carregar dados locais: {e}")
        return {}

dados = carregar_dados()

# ============= LÓGICA DE EXIBIÇÃO =============
# Recupera o parâmetro da URL (ex: localhost:8502/?tabela=insumos)
query_params = st.query_params
tabela_selecionada = query_params.get("tabela", None)

if tabela_selecionada and tabela_selecionada in dados:
    df = dados[tabela_selecionada]
    
    # Títulos dinâmicos
    titulos = {
        'uso_disco': "💾 Detalhes: Uso de Disco dos Servidores",
        'retencao': "📹 Detalhes: Dias de Retenção e Gravação",
        'insumos': "📦 Detalhes: Estoque de Insumos",
        'ntp': "🕒 Detalhes: Servidores NTP"
    }
    
    st.title(titulos.get(tabela_selecionada, "Detalhes da Tabela"))
    st.markdown(f"**Total de registros:** {len(df)}")
    
    # Filtros interativos para a tabela de detalhes
    st.markdown("### 🔍 Filtros")
    col_filtro1, col_filtro2 = st.columns(2)
    
    filtro_coluna = col_filtro1.selectbox("Filtrar por coluna:", df.columns)
    termo_busca = col_filtro2.text_input(f"Buscar em '{filtro_coluna}':")
    
    df_exibicao = df.copy()
    if termo_busca:
        # Busca case-insensitive
        df_exibicao = df_exibicao[df_exibicao[filtro_coluna].astype(str).str.contains(termo_busca, case=False, na=False)]

    st.dataframe(
        df_exibicao,
        use_container_width=True,
        hide_index=True,
        height=600  # Tabela mais alta para visualização detalhada
    )
    
else:
    st.warning("⚠️ Nenhuma tabela específica foi selecionada ou os dados não foram encontrados.")
    st.info("Volte ao dashboard principal e clique em um título de gráfico.")
    
    # Mostrar opções disponíveis caso entre direto
    st.markdown("---")
    st.markdown("**Dados disponíveis:**")
    for key in dados.keys():
        st.write(f"- {key}")
