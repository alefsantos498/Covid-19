"""
Módulo para carregamento de dados da API COVID-19
"""

import streamlit as st
import pandas as pd
import requests
from typing import Dict, List, Optional
from .config import API_BASE_URL, API_TIMEOUT, CACHE_TTL


class DataLoader:
    """Classe responsável pelo carregamento de dados da API"""
    
    @staticmethod
    @st.cache_data(ttl=CACHE_TTL)
    def carregar_dados_covid() -> pd.DataFrame:
        """Carrega dados gerais da COVID-19"""
        try:
            url = f"{API_BASE_URL}/countries"
            response = requests.get(url, timeout=API_TIMEOUT)
            response.raise_for_status()
            dados = response.json()
            
            if not dados or not isinstance(dados, list):
                raise ValueError("Dados inválidos recebidos da API")
                
            df = pd.json_normalize(dados)
            
            # Validar colunas essenciais
            colunas_necessarias = ['country', 'cases', 'deaths', 'recovered', 'active']
            for coluna in colunas_necessarias:
                if coluna not in df.columns:
                    raise ValueError(f"Coluna essencial '{coluna}' não encontrada nos dados")
                    
            return df
            
        except requests.exceptions.RequestException as e:
            st.error(f"Erro de conexão: {str(e)}")
            return pd.DataFrame()
        except Exception as e:
            st.error(f"Erro ao processar dados: {str(e)}")
            return pd.DataFrame()
    
    @staticmethod
    @st.cache_data(ttl=CACHE_TTL)
    def carregar_dados_historicos(pais: str = 'all') -> Dict:
        """Carrega dados históricos de um país específico"""
        try:
            url = f"{API_BASE_URL}/historical/{pais}?lastdays=all"
            response = requests.get(url, timeout=API_TIMEOUT)
            response.raise_for_status()
            dados = response.json()
            return dados
        except Exception as e:
            st.error(f"Erro ao carregar dados históricos: {str(e)}")
            return {}
    
    @staticmethod
    @st.cache_data(ttl=CACHE_TTL)
    def carregar_dados_vacinacao() -> List[Dict]:
        """Carrega dados de vacinação"""
        try:
            url = f"{API_BASE_URL}/vaccine/coverage/countries?lastdays=all"
            response = requests.get(url, timeout=API_TIMEOUT)
            response.raise_for_status()
            dados = response.json()
            return dados if dados else []
        except Exception as e:
            st.error(f"Erro ao carregar dados de vacinação: {str(e)}")
            return []