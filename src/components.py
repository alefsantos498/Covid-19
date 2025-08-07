"""
Componentes visuais do Dashboard
"""

import streamlit as st
import plotly.express as px
import plotly.graph_objects as go
import pandas as pd
from typing import List, Dict
from .utils import criar_card_metrica
from .config import CORES_METRICAS


class DashboardComponents:
    """Classe com componentes visuais do dashboard"""
    
    @staticmethod
    def exibir_metricas_globais(metricas: Dict) -> None:
        """Exibe métricas globais em cards"""
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.markdown(
                criar_card_metrica(
                    "Total de Casos", 
                    metricas['total_casos'], 
                    cor=CORES_METRICAS['casos']
                ), 
                unsafe_allow_html=True
            )
        with col2:
            st.markdown(
                criar_card_metrica(
                    "Total de Mortes", 
                    metricas['total_mortes'], 
                    cor=CORES_METRICAS['mortes']
                ), 
                unsafe_allow_html=True
            )
        with col3:
            st.markdown(
                criar_card_metrica(
                    "Recuperados", 
                    metricas['total_recuperados'], 
                    cor=CORES_METRICAS['recuperados']
                ), 
                unsafe_allow_html=True
            )
        with col4:
            st.markdown(
                criar_card_metrica(
                    "Taxa de Mortalidade", 
                    f"{metricas['taxa_mortalidade']:.2f}%", 
                    cor=CORES_METRICAS['taxa_mortalidade']
                ), 
                unsafe_allow_html=True
            )
    
    @staticmethod
    def criar_mapa_mundial(df: pd.DataFrame, cor_tema: str) -> go.Figure:
        """Cria mapa mundial de casos"""
        if 'countryInfo.iso3' not in df.columns or 'cases' not in df.columns:
            return None
            
        fig = px.choropleth(
            df,
            locations="countryInfo.iso3",
            color="cases",
            hover_name="country",
            color_continuous_scale=cor_tema,
            projection="natural earth",
            title="🗺️ Distribuição Global de Casos COVID-19",
            hover_data={
                "cases": True,
                "deaths": True, 
                "recovered": True,
                "active": True,
                "casesPerOneMillion": ":.1f" if "casesPerOneMillion" in df.columns else False
            },
            labels={
                "cases": "Casos Totais",
                "deaths": "Mortes",
                "recovered": "Recuperados",
                "active": "Casos Ativos",
                "casesPerOneMillion": "Casos por Milhão"
            }
        )
        
        fig.update_layout(
            height=600,
            margin={"r":0,"t":50,"l":0,"b":0},
            title_font_size=20,
            title_x=0.5,
            geo=dict(
                showframe=False,
                showcoastlines=True,
                projection_type='natural earth'
            )
        )
        
        return fig
    
    @staticmethod
    def criar_grafico_top10(df: pd.DataFrame) -> go.Figure:
        """Cria gráfico dos top 10 países"""
        if 'cases' not in df.columns or 'country' not in df.columns:
            return None
            
        top10_casos = df.sort_values('cases', ascending=False).head(10)
        
        fig = px.bar(
            top10_casos,
            x='country',
            y='cases',
            color='cases',
            color_continuous_scale='Reds',
            labels={'cases': 'Total de Casos', 'country': 'País'},
            title="Top 10 Países com Mais Casos de COVID-19"
        )
        
        return fig

    @staticmethod
    def criar_analise_pais(df: pd.DataFrame, paises_selecionados: List[str]) -> Dict:
        """Cria análise comparativa entre países"""
        if not paises_selecionados:
            return None
            
        df_filtrado = df[df['country'].isin(paises_selecionados)]
        
        # Gráfico de barras comparativo
        fig_comparacao = px.bar(
            df_filtrado,
            x='country',
            y=['cases', 'deaths', 'recovered'],
            title="Comparação entre Países Selecionados",
            labels={'value': 'Quantidade', 'country': 'País'},
            barmode='group'
        )
        
        # Gráfico de pizza para um país específico
        if len(paises_selecionados) == 1:
            pais_data = df_filtrado.iloc[0]
            fig_pizza = px.pie(
                values=[pais_data['active'], pais_data['recovered'], pais_data['deaths']],
                names=['Casos Ativos', 'Recuperados', 'Mortes'],
                title=f"Distribuição de Casos - {pais_data['country']}",
                color_discrete_sequence=['#ff9999', '#66b3ff', '#99ff99']
            )
        else:
            fig_pizza = None
            
        return {
            'comparacao': fig_comparacao,
            'pizza': fig_pizza,
            'dados': df_filtrado
        }
    
    @staticmethod
    def criar_graficos_tendencias(dados_historicos: Dict) -> Dict:
        """Cria gráficos de tendências temporais"""
        if not dados_historicos or 'timeline' not in dados_historicos:
            return None
            
        timeline = dados_historicos['timeline']
        
        # Preparar dados para gráficos
        datas = list(timeline['cases'].keys())
        casos = list(timeline['cases'].values())
        mortes = list(timeline['deaths'].values())
        recuperados = list(timeline['recovered'].values())
        
        # Gráfico de evolução temporal
        fig_evolucao = go.Figure()
        fig_evolucao.add_trace(go.Scatter(x=datas, y=casos, mode='lines', name='Casos', line=dict(color='red')))
        fig_evolucao.add_trace(go.Scatter(x=datas, y=mortes, mode='lines', name='Mortes', line=dict(color='black')))
        fig_evolucao.add_trace(go.Scatter(x=datas, y=recuperados, mode='lines', name='Recuperados', line=dict(color='green')))
        
        fig_evolucao.update_layout(
            title="Evolução Temporal da COVID-19",
            xaxis_title="Data",
            yaxis_title="Quantidade",
            hovermode='x unified'
        )
        
        # Calcular novos casos diários
        novos_casos = [casos[i] - casos[i-1] if i > 0 else 0 for i in range(len(casos))]
        
        fig_novos_casos = px.bar(
            x=datas,
            y=novos_casos,
            title="Novos Casos Diários",
            labels={'x': 'Data', 'y': 'Novos Casos'}
        )
        
        return {
            'evolucao': fig_evolucao,
            'novos_casos': fig_novos_casos
        }
    
    @staticmethod
    def criar_graficos_vacinacao(dados_vacinacao: List[Dict]) -> Dict:
        """Cria gráficos de vacinação"""
        if not dados_vacinacao:
            return None
            
        # Processar dados de vacinação
        paises_vacinacao = []
        for pais_data in dados_vacinacao[:20]:  # Top 20 países
            if 'timeline' in pais_data and pais_data['timeline']:
                timeline = pais_data['timeline']
                datas = list(timeline.keys())
                doses = list(timeline.values())
                
                paises_vacinacao.append({
                    'country': pais_data['country'],
                    'total_doses': doses[-1] if doses else 0
                })
        
        if not paises_vacinacao:
            return None
            
        df_vacinacao = pd.DataFrame(paises_vacinacao)
        df_vacinacao = df_vacinacao.sort_values('total_doses', ascending=False).head(15)
        
        fig_vacinacao = px.bar(
            df_vacinacao,
            x='country',
            y='total_doses',
            title="Top 15 Países - Total de Doses Aplicadas",
            labels={'total_doses': 'Total de Doses', 'country': 'País'},
            color='total_doses',
            color_continuous_scale='Greens'
        )
        
        fig_vacinacao.update_xaxes(tickangle=45)
        
        return {'vacinacao': fig_vacinacao}
    
    @staticmethod
    def criar_insights_alertas(df: pd.DataFrame) -> Dict:
        """Cria insights e alertas automáticos"""
        # Países com maior taxa de mortalidade
        df['taxa_mortalidade'] = (df['deaths'] / df['cases'] * 100).fillna(0)
        top_mortalidade = df.nlargest(10, 'taxa_mortalidade')
        
        # Países com maior taxa de recuperação
        df['taxa_recuperacao'] = (df['recovered'] / df['cases'] * 100).fillna(0)
        top_recuperacao = df.nlargest(10, 'taxa_recuperacao')
        
        # Países com mais casos ativos
        top_ativos = df.nlargest(10, 'active')
        
        return {
            'mortalidade': top_mortalidade[['country', 'taxa_mortalidade', 'deaths', 'cases']],
            'recuperacao': top_recuperacao[['country', 'taxa_recuperacao', 'recovered', 'cases']],
            'ativos': top_ativos[['country', 'active', 'cases']]
        }