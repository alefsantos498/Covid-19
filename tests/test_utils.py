"""
Testes para funções utilitárias
"""

import unittest
import pandas as pd
from src.utils import divisao_segura, calcular_metricas_globais, formatar_numero


class TestUtils(unittest.TestCase):
    """Testes para funções utilitárias"""
    
    def test_divisao_segura_normal(self):
        """Testa divisão normal"""
        resultado = divisao_segura(10, 2)
        self.assertEqual(resultado, 5.0)
    
    def test_divisao_segura_por_zero(self):
        """Testa divisão por zero"""
        resultado = divisao_segura(10, 0)
        self.assertEqual(resultado, 0)
    
    def test_divisao_segura_nan(self):
        """Testa divisão com NaN"""
        resultado = divisao_segura(pd.NA, 5)
        self.assertEqual(resultado, 0)
    
    def test_formatar_numero_inteiro(self):
        """Testa formatação de número inteiro"""
        resultado = formatar_numero(1000)
        self.assertEqual(resultado, "1,000")
    
    def test_formatar_numero_float(self):
        """Testa formatação de número float"""
        resultado = formatar_numero(1000.5)
        self.assertEqual(resultado, "1,000.5")
    
    def test_calcular_metricas_globais(self):
        """Testa cálculo de métricas globais"""
        df = pd.DataFrame({
            'cases': [1000, 2000],
            'deaths': [50, 100],
            'recovered': [900, 1800]
        })
        
        metricas = calcular_metricas_globais(df)
        
        self.assertEqual(metricas['total_casos'], 3000)
        self.assertEqual(metricas['total_mortes'], 150)
        self.assertEqual(metricas['total_recuperados'], 2700)
        self.assertEqual(metricas['taxa_mortalidade'], 5.0)


if __name__ == '__main__':
    unittest.main()