# Copyright (c) 2025 Alef Santos Viana
"""
Dashboard Interativo de Dados da COVID-19
Versão 2.0.1 - Reestruturada
"""

import streamlit as st
from datetime import datetime
from src.data_loader import DataLoader
from src.utils import calcular_metricas_globais
from src.components import DashboardComponents
from src.config import COR_TEMAS, REGIOES, DEFAULT_COUNTRIES

# Configuração da página
st.set_page_config(
    page_title="Dashboard COVID-19", 
    page_icon="🦠", 
    layout="wide",
    initial_sidebar_state="expanded"
)

# CSS personalizado
st.markdown("""
<style>
    .main-header {
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        padding: 2rem;
        border-radius: 10px;
        margin-bottom: 2rem;
        text-align: center;
        color: white;
    }
    .metric-card {
        background: white;
        padding: 1rem;
        border-radius: 10px;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        border-left: 4px solid #667eea;
    }
</style>
""", unsafe_allow_html=True)

# Header principal
st.markdown(f"""
<div class="main-header">
    <h1>🦠 Dashboard Interativo COVID-19</h1>
    <p style="font-size: 1.2em; margin-top: 1rem;">Monitoramento em tempo real da pandemia mundial</p>
    <p style="font-size: 0.9em; opacity: 0.8;">Dados atualizados automaticamente • Última atualização: {datetime.now().strftime("%d/%m/%Y às %H:%M")}</p>
</div>
""", unsafe_allow_html=True)

def main():
    """Função principal do dashboard"""
    
    # Sidebar
    with st.sidebar:
        st.markdown("## 🎛️ Controles do Dashboard")
        
        # Seletor de tema
        tema_cores = st.selectbox(
            "🎨 Tema de Cores",
            list(COR_TEMAS.keys())
        )
        cor_selecionada = COR_TEMAS[tema_cores]
        
        # Filtro de região
        st.markdown("### 🌍 Filtros Regionais")
        regiao_selecionada = st.selectbox("Selecione uma região:", list(REGIOES.keys()))
        
        # Botão de atualização
        if st.button("🔄 Atualizar Dados"):
            st.cache_data.clear()
            st.rerun()
    
    # Carregar dados
    try:
        with st.spinner("Carregando dados..."):
            df_covid = DataLoader.carregar_dados_covid()
            
            if df_covid.empty:
                st.error("❌ Não foi possível carregar os dados da COVID-19")
                return
            
            # Calcular métricas
            metricas = calcular_metricas_globais(df_covid)
            
            # Componentes do dashboard
            components = DashboardComponents()
            
            # Layout em abas
            tab1, tab2, tab3, tab4, tab5 = st.tabs([
                "🌍 Visão Global", 
                "🔍 Análise por País", 
                "📈 Tendências", 
                "💉 Vacinação", 
                "🚨 Insights"
            ])
            
            # Aba 1: Visão Global
            with tab1:
                st.header("Visão Global da COVID-19")
                
                # Exibir métricas
                components.exibir_metricas_globais(metricas)
                
                # Mapa mundial
                st.subheader("Mapa de Casos por País")
                fig_mapa = components.criar_mapa_mundial(df_covid, cor_selecionada)
                if fig_mapa:
                    st.plotly_chart(fig_mapa, use_container_width=True)
                else:
                    st.warning("⚠️ Dados do mapa não disponíveis")
                
                # Top 10 países
                st.subheader("Top 10 Países com Mais Casos")
                fig_top10 = components.criar_grafico_top10(df_covid)
                if fig_top10:
                    st.plotly_chart(fig_top10, use_container_width=True)
            
            # Aba 2: Análise por País
            with tab2:
                st.header("🔍 Análise por País")
                
                # Seletor de países
                paises_disponiveis = sorted(df_covid['country'].unique())
                paises_selecionados = st.multiselect(
                    "Selecione países para comparar (máximo 5):",
                    paises_disponiveis,
                    default=['Brazil', 'US', 'India'] if all(p in paises_disponiveis for p in ['Brazil', 'US', 'India']) else paises_disponiveis[:3],
                    max_selections=5
                )
                
                if paises_selecionados:
                    analise = components.criar_analise_pais(df_covid, paises_selecionados)
                    if analise:
                        # Gráfico comparativo
                        st.subheader("Comparação entre Países")
                        st.plotly_chart(analise['comparacao'], use_container_width=True)
                        
                        # Gráfico de pizza (apenas para um país)
                        if analise['pizza']:
                            st.subheader("Distribuição de Casos")
                            st.plotly_chart(analise['pizza'], use_container_width=True)
                        
                        # Tabela de dados
                        st.subheader("Dados Detalhados")
                        st.dataframe(analise['dados'][['country', 'cases', 'deaths', 'recovered', 'active']])
                else:
                    st.warning("Selecione pelo menos um país para análise.")
            
            # Aba 3: Tendências Temporais
            with tab3:
                st.header("📈 Tendências Temporais")
                
                # Seletor de país para tendências
                pais_tendencia = st.selectbox(
                    "Selecione um país para análise temporal:",
                    ['Global'] + sorted(df_covid['country'].unique()),
                    index=0
                )
                
                with st.spinner("Carregando dados históricos..."):
                    if pais_tendencia == 'Global':
                        dados_historicos = DataLoader.carregar_dados_historicos('all')
                    else:
                        dados_historicos = DataLoader.carregar_dados_historicos(pais_tendencia)
                    
                    if dados_historicos:
                        tendencias = components.criar_graficos_tendencias(dados_historicos)
                        if tendencias:
                            st.subheader("Evolução Temporal")
                            st.plotly_chart(tendencias['evolucao'], use_container_width=True)
                            
                            st.subheader("Novos Casos Diários")
                            st.plotly_chart(tendencias['novos_casos'], use_container_width=True)
                        else:
                            st.warning("Dados históricos não disponíveis para este país.")
                    else:
                        st.error("Não foi possível carregar dados históricos.")
            
            # Aba 4: Dados de Vacinação
            with tab4:
                st.header("💉 Dados de Vacinação")
                
                with st.spinner("Carregando dados de vacinação..."):
                    dados_vacinacao = DataLoader.carregar_dados_vacinacao()
                    
                    if dados_vacinacao:
                        vacinacao = components.criar_graficos_vacinacao(dados_vacinacao)
                        if vacinacao:
                            st.subheader("Progresso da Vacinação Mundial")
                            st.plotly_chart(vacinacao['vacinacao'], use_container_width=True)
                            
                            # Métricas de vacinação
                            col1, col2, col3 = st.columns(3)
                            with col1:
                                st.metric("Países com Dados", len(dados_vacinacao))
                            with col2:
                                total_doses = sum([list(p.get('timeline', {}).values())[-1] if p.get('timeline') else 0 for p in dados_vacinacao])
                                st.metric("Total de Doses (Estimado)", f"{total_doses:,.0f}")
                            with col3:
                                st.metric("Última Atualização", datetime.now().strftime("%d/%m/%Y"))
                        else:
                            st.warning("Dados de vacinação não disponíveis.")
                    else:
                        st.error("Não foi possível carregar dados de vacinação.")
            
            # Aba 5: Insights e Alertas
            with tab5:
                st.header("🚨 Insights e Alertas")
                
                insights = components.criar_insights_alertas(df_covid.copy())
                
                if insights:
                    # Alertas críticos
                    st.subheader("⚠️ Países com Maior Taxa de Mortalidade")
                    st.dataframe(
                        insights['mortalidade'].head(10),
                        column_config={
                            "taxa_mortalidade": st.column_config.NumberColumn(
                                "Taxa de Mortalidade (%)",
                                format="%.2f%%"
                            )
                        }
                    )
                    
                    # Destaques positivos
                    st.subheader("✅ Países com Maior Taxa de Recuperação")
                    st.dataframe(
                        insights['recuperacao'].head(10),
                        column_config={
                            "taxa_recuperacao": st.column_config.NumberColumn(
                                "Taxa de Recuperação (%)",
                                format="%.2f%%"
                            )
                        }
                    )
                    
                    # Casos ativos críticos
                    st.subheader("🔥 Países com Mais Casos Ativos")
                    st.dataframe(insights['ativos'].head(10))
                    
                    # Resumo global
                    st.subheader("📊 Resumo Global")
                    col1, col2, col3 = st.columns(3)
                    with col1:
                        st.metric(
                            "Taxa Global de Mortalidade",
                            f"{(df_covid['deaths'].sum() / df_covid['cases'].sum() * 100):.2f}%"
                        )
                    with col2:
                        st.metric(
                            "Taxa Global de Recuperação",
                            f"{(df_covid['recovered'].sum() / df_covid['cases'].sum() * 100):.2f}%"
                        )
                    with col3:
                        st.metric(
                            "Países Afetados",
                            len(df_covid[df_covid['cases'] > 0])
                        )

    except Exception as e:
        st.error(f"Erro inesperado: {str(e)}")

if __name__ == "__main__":
    main()