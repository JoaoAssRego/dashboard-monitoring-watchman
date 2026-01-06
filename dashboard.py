## Quantidade de chamados por Locais nos ultimos 12 meses.
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime
import time
# from detail_dashboard import grafico_insumos # Comentado para evitar erro se não existir, mas mantenha se tiver o arquivo

# ============= CONFIGURAÇÃO DA PÁGINA =============
st.set_page_config(
    page_title="Monitor Servidores Vigia",
    page_icon="🖥️",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ============= CSS CUSTOMIZADO PARA TV =============
st.markdown("""
<style>
    /* Remover padding padrão */
    .block-container {
        padding-top: 1rem;
        padding-bottom: 0rem;
        padding-left: 2rem;
        padding-right: 2rem;
    }
    
    /* Ocultar elementos desnecessários */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    
    /* Estilo do título */
    h1 {
        font-size: 2.5rem !important;
        font-weight: 700 !important;
        margin-bottom: 0.5rem !important;
        color: #1f77b4 !important;
    }
    
    /* Estilo dos KPIs */
    [data-testid="stMetricValue"] {
        font-size: 2rem !important;
        font-weight: 700 !important;
    }
    
    [data-testid="stMetricLabel"] {
        font-size: 1.1rem !important;
        font-weight: 600 !important;
    }
    
    /* Aumentar fonte dos gráficos */
    .plotly .gtitle {
        font-size: 18px !important;
    }
    
    /* Estilo para alertas */
    .alerta-critico {
        background-color: #ff4444;
        color: white;
        padding: 10px;
        border-radius: 5px;
        font-size: 1.2rem;
        font-weight: bold;
        text-align: center;
        margin: 10px 0;
    }
    
    .alerta-atencao {
        background-color: #ffaa00;
        color: white;
        padding: 10px;
        border-radius: 5px;
        font-size: 1.2rem;
        font-weight: bold;
        text-align: center;
        margin: 10px 0;
    }
    
    /* Timestamp */
    .timestamp {
        text-align: right;
        color: #666;
        font-size: 0.9rem;
        margin-bottom: 10px;
    }
    
    /* Links dos Títulos */
    a.custom-link {
        text-decoration: none;
        color: inherit !important;
        transition: 0.3s;
    }
    a.custom-link:hover h3 {
        color: #1f77b4 !important;
        text-decoration: underline;
    }
</style>
""", unsafe_allow_html=True)

# ============= FUNÇÕES AUXILIARES =============
@st.cache_data(ttl=300)  # Cache por 5 minutos
def carregar_dados():
    """Carrega todos os arquivos Excel"""
    try:
        # Simulando dados se os arquivos não existirem para o exemplo funcionar
        # Em produção, o código tentará ler os arquivos reais primeiro
        try:
            dados = {
                'uso_disco': pd.read_excel('dados_exemplo/Uso de Disco - exemplo.xlsx'),
                'retencao': pd.read_excel('dados_exemplo/Tempo de Retenção - exemplo.xlsx'),
                'ntp': pd.read_excel('dados_exemplo/ntp_exemplo.xlsx', sheet_name='Clientes Conhecidos'),
                'insumos': pd.read_excel('dados_exemplo/Insumos - exemplo.xlsx', sheet_name='Estoque'),
                'dias_gravacao': pd.read_excel('dados_exemplo/Dias de Gravação - exemplo.xlsx')
            }
            # Converter datas
            for key in ['uso_disco', 'retencao', 'dias_gravacao']:
                if 'Data' in dados[key].columns:
                    dados[key]['Data'] = pd.to_datetime(dados[key]['Data'])
            return dados
        except FileNotFoundError:
            # Fallback apenas para garantir que o código rode sem os excels reais neste exemplo
            st.error("Arquivos Excel não encontrados. Verifique o caminho 'dados/'.")
            return None
            
    except Exception as e:
        st.error(f"❌ Erro ao carregar dados: {e}")
        return None

def criar_link_titulo(texto, parametro_url):
    """Cria um título clicável que redireciona para a porta 8502"""
    # URL base para o aplicativo de detalhes
    base_url = "http://localhost:8502"
    url = f"{base_url}/?tabela={parametro_url}"
    
    html = f"""
    <a href="{url}" target="_blank" class="custom-link">
        <h3 style="font-size: 1.5rem; font-weight: 600; margin-bottom: 1rem;">{texto} 🔗</h3>
    </a>
    """
    st.markdown(html, unsafe_allow_html=True)

# ============= CARREGAR DADOS =============
dados = carregar_dados()

if dados is None:
    st.stop()

# ============= CABEÇALHO =============
col_titulo, col_timestamp = st.columns([3, 1])

with col_titulo:
    st.title("🖥️ Monitor de Servidores - Sistema Vigia")

with col_timestamp:
    st.markdown(f"""
    <div class="timestamp">
        <strong>Última atualização:</strong><br>
        {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}
    </div>
    """, unsafe_allow_html=True)

# ============= SEÇÃO 1: KPIs E ALERTAS CRÍTICOS (TOPO) =============
# Calcular métricas (com verificações de segurança simples)
if 'uso_disco' in dados:
    total_servidores = dados['uso_disco']['Servidor - Nome'].nunique()
    uso_medio = dados['uso_disco']['Uso (%)'].mean()
    servidores_criticos = len(dados['uso_disco'][dados['uso_disco']['Uso (%)'] > 94]['Servidor - Nome'].unique())
else:
    total_servidores, uso_medio, servidores_criticos = 0, 0, 0

retencao_media = dados['retencao']['Dias de Gravação'].mean() if 'retencao' in dados else 0
estoque_baixo = len(dados['insumos'][dados['insumos']['Em estoque'] < 5]) if 'insumos' in dados else 0

# KPIs Principais
col1, col2, col3, col4, col5 = st.columns(5)

with col1:
    st.metric(label="🖥️ SERVIDORES", value=total_servidores)

with col2:
    delta_cor = "inverse" if uso_medio > 90 else "normal"
    st.metric(
        label="💾 USO MÉDIO",
        value=f"{uso_medio:.0f}%",
        delta=f"{'⚠️' if uso_medio > 90 else '✅'}",
        delta_color=delta_cor
    )

with col3:
    st.metric(
        label="🚨 CRÍTICOS",
        value=servidores_criticos,
        delta=f"{'ATENÇÃO!' if servidores_criticos > 0 else 'OK'}",
        delta_color="inverse" if servidores_criticos > 0 else "off"
    )

with col4:
    st.metric(label="📅 RETENÇÃO", value=f"{retencao_media:.0f} dias")

with col5:
    st.metric(
        label="📦 ESTOQUE BAIXO (< 5%)",
        value=estoque_baixo,
        delta=f"{'⚠️' if estoque_baixo > 5 else '✅'}",
        delta_color="inverse" if estoque_baixo > 5 else "off"
    )

# Alertas Críticos
if servidores_criticos > 0 and 'uso_disco' in dados:
    servidores_em_alerta = dados['uso_disco'][dados['uso_disco']['Uso (%)'] > 94]['Servidor - Nome'].unique()
    st.markdown(f"""
    <div class="alerta-critico">
        🚨 ALERTA: {servidores_criticos} servidor(es) com uso acima de 94%: {', '.join(servidores_em_alerta[:3])}
    </div>
    """, unsafe_allow_html=True)

# ============= SEÇÃO 2: VISUALIZAÇÕES PRINCIPAIS (2x2) =============
st.markdown("---")

row1_col1, row1_col2 = st.columns(2)

# GRÁFICO 1: Uso de Disco Top 10 Servidores
with row1_col1:
    # SUBSTITUÍDO st.subheader POR LINK
    criar_link_titulo("💾 Top 10 - Uso de Disco", "uso_disco")
    
    if 'uso_disco' in dados:
        uso_por_servidor = dados['uso_disco'].groupby('Servidor - Nome')['Uso (%)'].mean().reset_index()
        uso_por_servidor = uso_por_servidor.nlargest(10, 'Uso (%)').sort_values('Uso (%)', ascending=True)
        
        cores = ['#d62728' if x > 94 else '#ff7f0e' if x >= 90 else '#2ca02c' for x in uso_por_servidor['Uso (%)']]
        
        fig1 = go.Figure(go.Bar(
            x=uso_por_servidor['Uso (%)'],
            y=uso_por_servidor['Servidor - Nome'],
            orientation='h',
            marker_color=cores,
            text=[f"{x:.0f}%" for x in uso_por_servidor['Uso (%)']],
            textposition='outside',
            textfont=dict(size=14, color='black')
        ))
        fig1.update_layout(
            height=350, margin=dict(l=10, r=10, t=30, b=10),
            xaxis_title="", yaxis_title="", showlegend=False,
            plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)',
            font=dict(size=13)
        )
        fig1.update_xaxes(range=[0, 100], showgrid=True, gridcolor='lightgray')
        st.plotly_chart(fig1, width='stretch')

# GRÁFICO 2: Status Geral dos Servidores
with row1_col2:
    # SUBSTITUÍDO st.subheader POR LINK
    criar_link_titulo("📊 Status Geral dos Servidores", "uso_disco") # Usa a mesma base
    
    if 'uso_disco' in dados:
        def categorizar_uso(uso):
            if uso > 94: return 'Crítico (>94%)'
            elif uso >= 90: return 'Atenção (90-94%)'
            else: return 'Normal (≤89%)'
        
        dados_graf2 = dados['uso_disco'].copy()
        dados_graf2['Categoria'] = dados_graf2['Uso (%)'].apply(categorizar_uso)
        dist_uso = dados_graf2.groupby('Categoria')['Servidor - Nome'].nunique().reset_index()
        dist_uso.columns = ['Categoria', 'Quantidade']
        
        cores_categoria = {'Crítico (>94%)': '#d62728', 'Atenção (90-94%)': '#ff7f0e', 'Normal (≤89%)': '#2ca02c'}
        
        fig2 = go.Figure(data=[go.Pie(
            labels=dist_uso['Categoria'], values=dist_uso['Quantidade'], hole=0.5,
            marker_colors=[cores_categoria.get(cat, '#999') for cat in dist_uso['Categoria']],
            textfont=dict(size=16), textposition='inside', textinfo='label+value'
        )])
        
        fig2.update_layout(
            height=350, margin=dict(l=10, r=10, t=30, b=10), showlegend=True,
            legend=dict(orientation="v", yanchor="middle", y=0.5, xanchor="left", x=1.05, font=dict(size=13)),
            plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)'
        )
        st.plotly_chart(fig2, width='stretch')

# Linha 2
row2_col1, row2_col2 = st.columns(2)

# GRÁFICO 3: Dias de Retenção
with row2_col1:
    # SUBSTITUÍDO st.subheader POR LINK
    criar_link_titulo("📹 Dias de Retenção por Servidor", "retencao")
    
    if 'retencao' in dados:
        retencao_por_servidor = dados['retencao'].groupby('Servidor - Nome')['Dias de Gravação'].mean().reset_index()
        retencao_por_servidor = retencao_por_servidor.nsmallest(10,'Dias de Gravação')
        
        fig3 = px.bar(
            retencao_por_servidor, x='Servidor - Nome', y='Dias de Gravação',
            color='Dias de Gravação', color_continuous_scale='Blues', text='Dias de Gravação'
        )
        fig3.update_traces(texttemplate='%{text:.0f}', textposition='outside', textfont=dict(size=14))
        fig3.update_layout(
            height=350, margin=dict(l=10, r=10, t=30, b=10),
            xaxis_title="", yaxis_title="Dias", showlegend=False,
            plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)', font=dict(size=12)
        )
        fig3.update_xaxes(tickangle=45)
        st.plotly_chart(fig3, width='stretch')

# GRÁFICO 4: Top Insumos em Uso
with row2_col2:
    # SUBSTITUÍDO st.subheader POR LINK
    criar_link_titulo("📦 Top 10 - Insumos com pouco estoque", "insumos")
    
    if 'insumos' in dados:
        top_insumos = dados['insumos'].nsmallest(10, 'Em estoque')
        
        fig4 = go.Figure()
        fig4.add_trace(go.Bar(
            name='Em Uso', x=top_insumos['Nome'], y=top_insumos['Em uso'],
            marker_color='#ff7f0e', text=top_insumos['Em uso'],
            textposition='outside', textfont=dict(size=12)
        ))
        fig4.add_trace(go.Bar(
            name='Em Estoque', x=top_insumos['Nome'], y=top_insumos['Em estoque'],
            marker_color='#2ca02c', text=top_insumos['Em estoque'],
            textposition='inside', textfont=dict(size=12, color='white')
        ))
        
        fig4.update_layout(
            barmode='stack', height=350, margin=dict(l=10, r=10, t=30, b=10),
            xaxis_title="", yaxis_title="Quantidade", showlegend=True,
            legend=dict(orientation="h", yanchor="top", y=1.15, xanchor="center", x=0.5, font=dict(size=13)),
            plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)', font=dict(size=11)
        )
        fig4.update_xaxes(tickangle=45)
        st.plotly_chart(fig4, width='stretch')

# ============= RODAPÉ COM INFORMAÇÕES RESUMIDAS =============
st.markdown("---")

# ============= AUTO-REFRESH (OPCIONAL) =============
st.markdown("""
<meta http-equiv="refresh" content="300">
""", unsafe_allow_html=True)