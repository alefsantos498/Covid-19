# 🦠 Dashboard Interativo de Dados da COVID-19

[![Python](https://img.shields.io/badge/Python-3.7+-blue.svg)](https://www.python.org/downloads/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.28+-red.svg)](https://streamlit.io/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Version](https://img.shields.io/badge/Version-2.1.0-orange.svg)]()
[![Tests](https://img.shields.io/badge/Tests-Passing-green.svg)]()

Um dashboard web interativo e moderno que monitora em tempo real a evolução da pandemia de COVID-19 em todo o mundo, oferecendo visualizações avançadas, análises comparativas e insights automatizados com arquitetura profissional.

## 🌟 Funcionalidades Principais

### 🌍 **Visão Global**
- **Mapa Mundial Interativo**: Visualização choropleth com dados de casos por país
- **Métricas Globais**: Total de casos, mortes, recuperados e taxa de mortalidade
- **Top 10 Países**: Ranking dos países mais afetados
- **Cards Visuais**: Métricas apresentadas em cards coloridos e informativos

### 🔍 **Análise por País**
- **Comparador Múltiplo**: Compare até 5 países simultaneamente
- **Análise Individual**: Estatísticas detalhadas por país selecionado
- **Gráficos de Pizza**: Distribuição visual de casos ativos, recuperados e mortes
- **Tabelas Interativas**: Dados detalhados com formatação profissional

### 📈 **Tendências Temporais**
- **Evolução Histórica**: Gráficos de linha mostrando a progressão ao longo do tempo
- **Novos Casos Diários**: Análise de barras dos casos diários
- **Dados Globais e por País**: Flexibilidade para analisar tendências específicas
- **Análise Temporal Completa**: Casos, mortes e recuperados em um só gráfico

### 💉 **Dados de Vacinação**
- **Top 15 Países**: Ranking dos países com mais doses aplicadas
- **Visualização Interativa**: Gráficos de barras com escala de cores
- **Métricas de Vacinação**: Total de doses e países com dados disponíveis
- **Dados em Tempo Real**: Informações atualizadas da API

### 🚨 **Insights e Alertas**
- **Alertas Críticos**: Países com maiores taxas de mortalidade
- **Destaques Positivos**: Países com melhores taxas de recuperação
- **Casos Ativos**: Países com maior número de casos ativos
- **Resumo Global**: Métricas consolidadas mundiais

### 🎨 **Interface Avançada**
- **Temas Personalizáveis**: 5 esquemas de cores diferentes
- **Filtros Regionais**: Análise por regiões geográficas
- **Design Responsivo**: Interface adaptável a diferentes tamanhos de tela
- **CSS Customizado**: Estilização moderna com gradientes e animações

## 🏗️ Arquitetura do Projeto

### Estrutura Modular
O projeto segue uma arquitetura profissional com separação de responsabilidades:

- **`src/config.py`**: Configurações centralizadas (API, temas, regiões)
- **`src/data_loader.py`**: Carregamento de dados com cache e tratamento de erros
- **`src/utils.py`**: Funções utilitárias e cálculos
- **`src/components.py`**: Componentes visuais e gráficos
- **`tests/`**: Testes unitários com cobertura completa

### Qualidade de Código
- ✅ **Type Hints**: Tipagem estática para melhor manutenibilidade
- ✅ **Docstrings**: Documentação completa de funções e classes
- ✅ **Tratamento de Erros**: Manejo robusto de exceções
- ✅ **Testes Unitários**: Cobertura de funções críticas
- ✅ **PEP 8**: Conformidade com padrões Python

## 🛠️ Tecnologias Utilizadas

| Tecnologia | Versão | Descrição |
|------------|--------|----------|
| **Python** | 3.7+ | Linguagem principal |
| **Streamlit** | 1.28+ | Framework para aplicações web |
| **Plotly** | 5.17+ | Biblioteca para gráficos interativos |
| **Pandas** | 2.1+ | Manipulação e análise de dados |
| **NumPy** | 1.26+ | Computação numérica |
| **Requests** | 2.31+ | Requisições HTTP para APIs |
| **Unittest** | Built-in | Framework de testes |

## 🚀 Como Executar

### Pré-requisitos
- Python 3.7 ou superior instalado
- Conexão com a internet (para buscar dados em tempo real)

### Instalação

1. **Clone ou baixe o projeto**
   ```bash
   # Se usando Git
   git clone <url-do-repositorio>
   cd DASHBOARD-COVID19
   ```

2. **Instale as dependências**
   ```bash
   pip install -r requirements.txt
   ```

3. **Execute os testes (opcional)**
   ```bash
   python run_tests.py
   ```

4. **Execute a aplicação**
   ```bash
   streamlit run app.py
   ```

5. **Acesse o dashboard**
   - A aplicação abrirá automaticamente no navegador
   - Caso não abra, acesse: `http://localhost:8501`

### Comandos Alternativos

```bash
# Executar em porta específica
streamlit run app.py --server.port 8502

# Executar sem abrir o navegador automaticamente
streamlit run app.py --server.headless true

# Executar testes com verbosidade
python -m unittest discover tests -v
```

## 📊 Fonte de Dados

Os dados são obtidos em tempo real da **API [disease.sh](https://disease.sh/)**, que agrega informações de fontes confiáveis:

- 🏥 **Johns Hopkins University**
- 🌐 **Worldometers**
- 📈 **Our World in Data**
- 🏛️ **Governos e Ministérios da Saúde**

### Atualização dos Dados
- ⏰ **Cache**: 1 hora (para melhor performance)
- 🔄 **Frequência**: Dados atualizados automaticamente
- 🌍 **Cobertura**: Mais de 200 países e territórios
- 🛡️ **Confiabilidade**: Tratamento robusto de erros de API

## 📁 Estrutura do Projeto
DASHBOARD COVID19/
├── 📄 app.py                    # Aplicação principal Streamlit
├── 📄 requirements.txt          # Dependências do projeto
├── 📄 README.md                # Documentação (este arquivo)
├── 📄 LICENSE                  # Licença MIT
├── 📄 .gitignore              # Arquivos ignorados pelo Git
├── 📄 run_tests.py            # Script para executar testes
├── 📁 .streamlit/             # Configurações do Streamlit
│   └── 📄 config.toml         # Configurações personalizadas
├── 📁 src/                    # Código fonte modular
│   ├── 📄 config.py           # Configurações centralizadas
│   ├── 📄 data_loader.py      # Carregamento de dados
│   ├── 📄 utils.py            # Funções utilitárias
│   └── 📄 components.py       # Componentes visuais
└── 📁 tests/                  # Testes unitários
├── 📄 __init__.py            # Inicializador do pacote
├── 📄 test_data_loader.py # Testes do data_loader
└── 📄 test_utils.py       # Testes das utilidades
├── 📄 test_components.py  # Testes dos componentes

## ⚙️ Configurações Avançadas

### Personalização de Temas
O dashboard oferece 5 temas de cores:
- 🔴 **Vermelho** (Padrão)
- 🔵 **Azul**
- 🟢 **Verde**
- 🟣 **Roxo**
- 🟠 **Laranja**

### Filtros Regionais
- 🌍 **Todos os Países**
- 🇺🇸 **América do Norte**
- 🇧🇷 **América do Sul**
- 🇪🇺 **Europa**
- 🇨🇳 **Ásia**

### Configuração do Streamlit
O arquivo `.streamlit/config.toml` permite personalizar:
- Tema da interface
- Configurações de servidor
- Opções de cache
- Configurações de desenvolvimento

## 🧪 Testes

O projeto inclui testes unitários abrangentes:

```bash
# Executar todos os testes
python run_tests.py

# Executar testes específicos
python -m unittest tests.test_data_loader
python -m unittest tests.test_utils

# Executar com verbosidade
python -m unittest discover tests -v
```

### Cobertura de Testes
- ✅ **DataLoader**: Testes de carregamento de dados e tratamento de erros
- ✅ **Utils**: Testes de funções utilitárias e cálculos
- ✅ **Mocking**: Simulação de respostas da API
- ✅ **Edge Cases**: Tratamento de casos extremos

## 🔧 Solução de Problemas

### Problemas Comuns

1. **Erro de conexão com a API**
   - **Solução**: Verifique sua conexão com a internet
   - **Alternativa**: Aguarde alguns minutos e tente novamente

2. **Dependências não instaladas**
   - **Solução**: Execute `pip install -r requirements.txt`
   - **Dica**: Use um ambiente virtual Python

3. **Porta já em uso**
   - **Solução**: Use uma porta diferente: `streamlit run app.py --server.port 8502`

4. **Erro de importação de módulos**
   - **Solução**: Certifique-se de estar no diretório raiz do projeto
   - **Verificação**: Execute `python -c "import src.config"`

### Performance
- 🚀 **Cache otimizado** para reduzir chamadas à API
- 📊 **Lazy loading** de gráficos pesados
- 🔄 **Tratamento de erros** robusto
- 🧪 **Testes automatizados** para garantir qualidade

## 🛡️ Segurança e Confiabilidade

- ✅ **Validação de dados** de entrada
- 🔒 **Tratamento seguro** de divisões por zero
- 🛡️ **Sanitização** de dados da API
- ⚠️ **Alertas** para dados inconsistentes
- 🧪 **Testes unitários** para garantir robustez
- 📝 **Type hints** para prevenir erros de tipo

## 📈 Versões

### v2.1.0 (Atual) - Versão Profissional
- 🏗️ **Arquitetura modular** com separação de responsabilidades
- 🧪 **Testes unitários** implementados
- 📝 **Documentação completa** com type hints
- 🎨 **Todas as abas funcionais** (Análise, Tendências, Vacinação, Insights)
- 🔧 **Configurações centralizadas**
- 📄 **Licença MIT** e `.gitignore` profissional
- 🚀 **Performance otimizada** com cache inteligente

### v2.0.1 - Versão Corrigida
- 🐛 Correção de bugs de formatação
- 🔧 Melhorias na validação de dados
- 🎨 Interface aprimorada
- 🚀 Performance otimizada

### v1.0.0 - Versão Inicial
- 🌍 Funcionalidades básicas
- 📊 Gráficos simples
- 📱 Interface responsiva

## 🤝 Contribuições

Contribuições são bem-vindas! Para contribuir:

1. Faça um fork do projeto
2. Crie uma branch para sua feature (`git checkout -b feature/AmazingFeature`)
3. Execute os testes (`python run_tests.py`)
4. Commit suas mudanças (`git commit -m 'Add some AmazingFeature'`)
5. Push para a branch (`git push origin feature/AmazingFeature`)
6. Abra um Pull Request

### Diretrizes para Contribuição
- 📝 Mantenha a documentação atualizada
- 🧪 Adicione testes para novas funcionalidades
- 🎨 Siga os padrões de código existentes
- 🔍 Teste thoroughly antes de submeter

## 📝 Licença

Este projeto está licenciado sob a Licença MIT - veja o arquivo [LICENSE](LICENSE) para detalhes.

## 👨‍💻 Autor

**Alef Santos Viana**
- 📧 Email: [alefviana4@gmail.com]
- 💼 LinkedIn: [www.linkedin.com/in/alef-viana-191347355]
- 🐙 GitHub: [https://github.com/alefsantos498]

## 🙏 Agradecimentos

- 🏥 **Johns Hopkins University** pelos dados confiáveis
- 🌐 **disease.sh** pela API gratuita e atualizada
- 🎨 **Streamlit** pelo framework incrível
- 📊 **Plotly** pelas visualizações interativas
- 🧪 **Python Community** pelas bibliotecas de teste
- 🏗️ **Open Source Community** pela inspiração arquitetural

---

<div align="center">

**🦠 Dashboard COVID-19 - Monitoramento Profissional em Tempo Real**

*Desenvolvido com ❤️ e arquitetura profissional para ajudar no acompanhamento da pandemia*

[![Streamlit](https://img.shields.io/badge/Powered%20by-Streamlit-red.svg)](https://streamlit.io/)
[![Python](https://img.shields.io/badge/Made%20with-Python-blue.svg)](https://python.org/)
[![MIT License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Professional](https://img.shields.io/badge/Quality-Professional-gold.svg)]()

</div>

## Copyright

© 2025 Alef Santos Viana - Versão 2.1.0 (Profissional)

Todos os direitos reservados.