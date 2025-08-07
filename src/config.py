"""
Configuração do Dashboard COVID-19
Versão 2.0.1 - Corrigida
"""

# Configurações da API
API_BASE_URL = "https://disease.sh/v3/covid-19"
API_TIMEOUT = 10
CACHE_TTL = 3600  # 1 hora

# Configurações do Dashboard
DEFAULT_COUNTRIES = ["Brazil", "US", "India"]
MAX_COUNTRIES_COMPARE = 5
MAX_POPULATION_FILTERS = {
    "Todas as populações": 0,
    "Mais de 1M habitantes": 1_000_000,
    "Mais de 10M habitantes": 10_000_000,
    "Mais de 50M habitantes": 50_000_000
}

# Temas de cores
COR_TEMAS = {
    "Vermelho (Padrão)": "Reds",
    "Azul": "Blues", 
    "Verde": "Greens",
    "Roxo": "Purples",
    "Laranja": "Oranges"
}

# Regiões
REGIOES = {
    "Todos os Países": None,
    "América do Norte": ["US", "Canada", "Mexico"],
    "América do Sul": ["Brazil", "Argentina", "Chile", "Colombia"],
    "Europa": ["Germany", "France", "Italy", "Spain", "UK"],
    "Ásia": ["China", "India", "Japan", "South Korea"]
}

# Configurações de estilo
CORES_METRICAS = {
    "casos": "#e74c3c",
    "mortes": "#34495e",
    "recuperados": "#27ae60",
    "taxa_mortalidade": "#f39c12"
}