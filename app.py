import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime

# Configuração da Página - Estilo Moderno
st.set_page_config(
    page_title="Academic Performance Analytics",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Estilização Customizada via CSS
st.markdown("""
    <style>
    .main {
        background-color: #0e1117;
    }
    .stMetric {
        background-color: #161b22;
        padding: 15px;
        border-radius: 10px;
        border: 1px solid #30363d;
    }
    </style>
    """, unsafe_allow_html=True)

# --- GERADOR DE DADOS FICTÍCIOS (Para o exemplo) ---
def get_academic_data():
    data = {
        'Semestre': ['2023.1', '2023.1', '2023.1', '2023.2', '2023.2', '2023.2', '2024.1', '2024.1', '2024.1'],
        'Disciplina': ['Algoritmos', 'Cálculo I', 'Banco de Dados', 'Estrutura de Dados', 'Eng. de Software', 'Cálculo II', 'IA Generativa', 'Sistemas Distribuídos', 'Ciência de Dados'],
        'Nota': [9.5, 7.8, 8.8, 9.2, 8.5, 7.5, 10.0, 8.9, 9.8],
        'Horas_Estudo': [40, 60, 35, 50, 30, 55, 45, 40, 60],
        'Categoria': ['Programação', 'Matemática', 'Dados', 'Programação', 'Gestão', 'Matemática', 'IA', 'Sistemas', 'Dados']
    }
    return pd.DataFrame(data)

df = get_academic_data()

# --- SIDEBAR (Filtros) ---
st.sidebar.image("https://cdn-icons-png.flaticon.com/512/3135/3135715.png", width=100)
st.sidebar.title("Painel de Controle")
st.sidebar.markdown("---")

semestres = st.sidebar.multiselect(
    "Filtrar por Semestre:",
    options=df['Semestre'].unique(),
    default=df['Semestre'].unique()
)

categorias = st.sidebar.multiselect(
    "Filtrar por Categoria:",
    options=df['Categoria'].unique(),
    default=df['Categoria'].unique()
)

# Filtragem dos Dados
df_filtered = df[(df['Semestre'].isin(semestres)) & (df['Categoria'].isin(categorias))]

# --- HEADER PRINCIPAL ---
st.title("🎓 Academic Performance Analytics")
st.markdown("Dashboard interativo para monitoramento de desempenho acadêmico e evolução de competências.")

# --- MÉTRICAS DE TOPO ---
col1, col2, col3, col4 = st.columns(4)
with col1:
    st.metric("Média Geral", f"{df_filtered['Nota'].mean():.2f}", delta="0.5")
with col2:
    st.metric("Total de Horas", f"{df_filtered['Horas_Estudo'].sum()}h")
with col3:
    st.metric("Maior Nota", f"{df_filtered['Nota'].max()}")
with col4:
    st.metric("Disciplinas", f"{len(df_filtered)}")

st.markdown("---")

# --- GRÁFICOS ---
c1, c2 = st.columns(2)

with c1:
    st.subheader("📈 Evolução das Notas")
    fig_evolucao = px.line(
        df_filtered, 
        x='Disciplina', 
        y='Nota', 
        color='Semestre',
        markers=True,
        template="plotly_dark",
        color_discrete_sequence=px.colors.qualitative.Safe
    )
    fig_evolucao.update_layout(plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)')
    st.plotly_chart(fig_evolucao, use_container_width=True)

with c2:
    st.subheader("🎯 Desempenho por Categoria")
    # Gráfico de Radar ou Barras para Categorias
    cat_summary = df_filtered.groupby('Categoria')['Nota'].mean().reset_index()
    fig_cat = px.bar(
        cat_summary, 
        x='Categoria', 
        y='Nota',
        color='Nota',
        template="plotly_dark",
        color_continuous_scale='Viridis'
    )
    fig_cat.update_layout(plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)')
    st.plotly_chart(fig_cat, use_container_width=True)

st.markdown("---")

c3, c4 = st.columns([1, 1])

with c3:
    st.subheader("⚖️ Correlação: Horas vs Nota")
    fig_scatter = px.scatter(
        df_filtered, 
        x='Horas_Estudo', 
        y='Nota', 
        size='Nota', 
        color='Categoria',
        hover_name='Disciplina',
        template="plotly_dark"
    )
    st.plotly_chart(fig_scatter, use_container_width=True)

with c4:
    st.subheader("📋 Detalhamento das Disciplinas")
    st.dataframe(
        df_filtered[['Semestre', 'Disciplina', 'Nota', 'Categoria']].sort_values(by='Nota', ascending=False),
        use_container_width=True,
        hide_index=True
    )

# --- RODAPÉ ---
st.markdown("---")
st.markdown(f"**Desenvolvido por Luan Antunes de Lima** | Última atualização: {datetime.now().strftime('%d/%m/%Y')}")
st.info("💡 Este dashboard utiliza Python, Streamlit e Plotly para análise de dados acadêmicos em tempo real.")