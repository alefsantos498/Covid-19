"""
Testes para o módulo data_loader
"""

import unittest
from unittest.mock import patch, Mock
import pandas as pd
import requests
from src.data_loader import DataLoader


class TestDataLoader(unittest.TestCase):
    """Testes para a classe DataLoader"""
    
    @patch('src.data_loader.requests.get')
    def test_carregar_dados_covid_sucesso(self, mock_get):
        """Testa carregamento bem-sucedido de dados COVID"""
        # Mock da resposta da API
        mock_response = Mock()
        mock_response.json.return_value = [
            {
                'country': 'Brazil',
                'cases': 1000,
                'deaths': 50,
                'recovered': 900,
                'active': 50
            }
        ]
        mock_response.raise_for_status.return_value = None
        mock_get.return_value = mock_response
        
        # Executar teste
        df = DataLoader.carregar_dados_covid()
        
        # Verificações
        self.assertFalse(df.empty)
        self.assertIn('country', df.columns)
        self.assertIn('cases', df.columns)
        self.assertEqual(df.iloc[0]['country'], 'Brazil')
    
    @patch('src.data_loader.requests.get')
    def test_carregar_dados_covid_erro_conexao(self, mock_get):
        """Testa tratamento de erro de conexão"""
        # Mock de erro de conexão
        mock_get.side_effect = requests.exceptions.ConnectionError("Erro de conexão")
        
        # Executar teste
        df = DataLoader.carregar_dados_covid()
        
        # Verificar que retorna DataFrame vazio
        self.assertTrue(df.empty)
    
    @patch('src.data_loader.requests.get')
    def test_carregar_dados_historicos_sucesso(self, mock_get):
        """Testa carregamento de dados históricos"""
        # Mock da resposta
        mock_response = Mock()
        mock_response.json.return_value = {
            'timeline': {
                'cases': {'1/1/21': 100, '1/2/21': 150},
                'deaths': {'1/1/21': 5, '1/2/21': 8}
            }
        }
        mock_response.raise_for_status.return_value = None
        mock_get.return_value = mock_response
        
        # Executar teste
        dados = DataLoader.carregar_dados_historicos('Brazil')
        
        # Verificações
        self.assertIn('timeline', dados)
        self.assertIn('cases', dados['timeline'])


if __name__ == '__main__':
    unittest.main()