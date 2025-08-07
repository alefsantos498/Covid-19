"""
Funções utilitárias para o Dashboard COVID-19
"""

import pandas as pd
from typing import Union
from .config import CORES_METRICAS


def divisao_segura(numerador: Union[int, float], denominador: Union[int, float]) -> float:
    """Realiza divisão segura evitando divisão por zero"""
    if denominador == 0 or pd.isna(denominador) or pd.isna(numerador):
        return 0
    return numerador / denominador


def criar_card_metrica(titulo: str, valor: Union[int, float, str], 
                      delta: Union[int, float, str] = None, 
                      cor: str = "#667eea") -> str:
    """Cria card de métrica personalizado"""
    delta_html = ""
    if delta:
        cor_delta = "green" if (isinstance(delta, (int, float)) and delta > 0) else "red"
        if isinstance(delta, (int, float)):
            delta_html = f'<p style="color: {cor_delta}; font-size: 0.8em; margin: 0;">📈 {delta:+,}</p>'
        else:
            delta_html = f'<p style="color: {cor_delta}; font-size: 0.8em; margin: 0;">📈 {delta}</p>'
    
    # Verificar se o valor é numérico antes de aplicar formatação
    if isinstance(valor, (int, float)):
        valor_formatado = f"{valor:,}"
    else:
        valor_formatado = str(valor)
    
    return f"""
    <div style="
        background: white;
        padding: 1.5rem;
        border-radius: 15px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
        border-left: 5px solid {cor};
        text-align: center;
        margin: 0.5rem 0;
    ">
        <h3 style="color: #333; margin: 0; font-size: 0.9em;">{titulo}</h3>
        <h1 style="color: {cor}; margin: 0.5rem 0; font-size: 2em;">{valor_formatado}</h1>
        {delta_html}
    </div>
    """


def formatar_numero(numero: Union[int, float]) -> str:
    """Formata números para exibição"""
    if isinstance(numero, (int, float)):
        return f"{numero:,}"
    return str(numero)


def calcular_metricas_globais(df: pd.DataFrame) -> dict:
    """Calcula métricas globais do DataFrame"""
    return {
        'total_casos': int(df['cases'].sum()) if 'cases' in df.columns else 0,
        'total_mortes': int(df['deaths'].sum()) if 'deaths' in df.columns else 0,
        'total_recuperados': int(df['recovered'].sum()) if 'recovered' in df.columns else 0,
        'taxa_mortalidade': divisao_segura(df['deaths'].sum(), df['cases'].sum()) * 100
    }