# 🖥️ Dashboard de Monitoramento - Sistema Vigia

Dashboard interativo desenvolvido em Python com Streamlit para monitoramento em tempo real de servidores de vigilância, gestão de insumos e análise de infraestrutura.

![Python](https://img.shields.io/badge/python-3.8+-blue.svg)
![Streamlit](https://img.shields.io/badge/streamlit-1.31+-red.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)

## 📋 Índice

- [Visão Geral](#visão-geral)
- [Funcionalidades](#funcionalidades)
- [Pré-requisitos](#pré-requisitos)
- [Instalação](#instalação)
- [Como Usar](#como-usar)
- [Estrutura de Dados](#estrutura-de-dados)
- [Estrutura do Projeto](#estrutura-do-projeto)
- [Capturas de Tela](#capturas-de-tela)
- [Contribuindo](#contribuindo)
- [Licença](#licença)

## 🎯 Visão Geral

Sistema de dashboard desenvolvido para monitoramento centralizado de:
- **Uso de disco** dos servidores
- **Tempo de retenção** de gravações
- **Gestão de insumos** e estoque
- **Monitoramento de clientes NTP**
- **Análise de dias de gravação**

Ideal para equipes de infraestrutura que precisam de visibilidade em tempo real sobre o status dos sistemas.

## ✨ Funcionalidades

### 📊 Visualizações Principais
- **KPIs em Tempo Real**: Métricas principais sempre visíveis
- **Alertas Automáticos**: Notificações visuais para situações críticas
- **Gráficos Interativos**: Visualizações com Plotly para análise detalhada
- **Tabelas Filtráveis**: Busca e filtros para análise específica

### 🔍 Módulos de Monitoramento

#### 💾 Uso de Disco
- Top 10 servidores por utilização
- Código de cores por criticidade (>94% vermelho, 90-94% laranja, <90% verde)
- Filtros por servidor e criticidade
- Detalhes de filesystem, espaço ocupado e disponível

#### 📹 Retenção de Gravações
- Análise de dias de retenção por servidor
- Alertas para servidores com menos de 15 dias
- Visualização de tendências

#### 📦 Gestão de Insumos
- Controle de estoque em tempo real
- Alertas de itens com estoque baixo (<10 unidades)
- Visualização de itens em uso vs estoque

### 🎨 Características do Design
- **Layout Responsivo**: Otimizado para telas widescreen e TVs
- **Auto-refresh**: Atualização automática a cada 5 minutos
- **Interface Limpa**: Foco em informações críticas
- **Modo TV**: Interface sem distrações para monitores dedicados

## 🔧 Pré-requisitos

- Python 3.8 ou superior
- pip (gerenciador de pacotes Python)

## 📥 Instalação

### 1. Clone o repositório

```bash
git clone https://github.com/seu-usuario/dashboard-monitoramento-vigia.git
cd dashboard-monitoramento-vigia
```

### 2. Crie um ambiente virtual (recomendado)

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python3 -m venv venv
source venv/bin/activate
```

### 3. Instale as dependências

```bash
pip install -r requirements.txt
```

## 🚀 Como Usar

### Execução Básica

```bash
streamlit run dashboard.py
```

O dashboard abrirá automaticamente em `http://localhost:8501`

### Configuração dos Dados

1. Coloque seus arquivos Excel na raiz do projeto:
   - `Uso de Disco  Outubro 2025.xlsx`
   - `Tempo de Retenção  Outubro 2025.xlsx`
   - `ntp_10_2025.xlsx`
   - `Insumos  Outubro 2025.xlsx`
   - `Dias de Gravação  Outubro 2025.xlsx`

2. Ou utilize os dados de exemplo fornecidos em `dados_exemplo/`

### Modo TV (Tela Cheia)

Para exibir em uma TV ou monitor dedicado:

1. Abra o dashboard no navegador
2. Pressione **F11** para entrar em modo tela cheia
3. O dashboard será atualizado automaticamente a cada 5 minutos

## 📊 Estrutura de Dados

### Uso de Disco
```
Colunas obrigatórias:
- Data (datetime)
- Servidor - IP (string)
- Servidor - Nome (string)
- Filesystem (string)
- Tamanho (GB) (float)
- Ocupado (GB) (float)
- Disponível (GB) (float)
- Uso (%) (int)
```

### Tempo de Retenção
```
Colunas obrigatórias:
- Data (datetime)
- Servidor - IP (string)
- Servidor - Nome (string)
- Dias de Gravação (int)
```

### Insumos
```
Colunas obrigatórias:
- ID (int)
- Nome (string)
- Em estoque (int)
- Em uso (int)
- Total (int)
```

### NTP (Clientes Conhecidos)
```
Colunas obrigatórias:
- Clients (string - IP)
- Datas dinâmicas (formato DD/MM/AA)
```

### Dias de Gravação
```
Colunas obrigatórias:
- Data (datetime)
- Servidor - IP (string)
- Servidor - Nome (string)
- ID do Monitor (int)
- Dia Mais Antigo (datetime)
- Dia Mais Recente (datetime)
- Total de Dias (int)
```

## 📁 Estrutura do Projeto

```
dashboard-monitoramento-vigia/
│
├── dashboard.py                 # Arquivo principal do dashboard
├── requirements.txt             # Dependências do projeto
├── README.md                    # Documentação
├── LICENSE                      # Licença do projeto
│
├── dados_exemplo/              # Exemplos de arquivos Excel
│   ├── Uso de Disco - Exemplo.xlsx
│   ├── Tempo de Retenção - Exemplo.xlsx
│   ├── ntp_exemplo.xlsx
│   ├── Insumos - Exemplo.xlsx
│   └── Dias de Gravação - Exemplo.xlsx
│
├── screenshots/                # Capturas de tela
│   ├── dashboard_principal.png
│   ├── uso_disco.png
│   └── gestao_insumos.png
│
└── .gitignore                  # Arquivos ignorados pelo git
```

## 🛠️ Tecnologias Utilizadas

- **[Python](https://www.python.org/)** - Linguagem de programação
- **[Streamlit](https://streamlit.io/)** - Framework para dashboards
- **[Pandas](https://pandas.pydata.org/)** - Manipulação de dados
- **[Plotly](https://plotly.com/)** - Visualizações interativas
- **[OpenPyXL](https://openpyxl.readthedocs.io/)** - Leitura de arquivos Excel

## 📈 Roadmap

- [ ] Exportação de relatórios em PDF
- [ ] Integração com banco de dados
- [ ] Sistema de notificações por email
- [ ] API REST para integração com outros sistemas
- [ ] Dashboard mobile
- [ ] Histórico de métricas
- [ ] Previsão de capacidade com ML

## 🤝 Contribuindo

Contribuições são bem-vindas! Para contribuir:

1. Faça um Fork do projeto
2. Crie uma branch para sua feature (`git checkout -b feature/NovaFuncionalidade`)
3. Commit suas mudanças (`git commit -m 'Adiciona nova funcionalidade'`)
4. Push para a branch (`git push origin feature/NovaFuncionalidade`)
5. Abra um Pull Request

## 📝 Licença

Este projeto está sob a licença MIT. Veja o arquivo [LICENSE](LICENSE) para mais detalhes.

## 👥 Autores

- **João Pedro de Assunção Rego** - *Desenvolvimento inicial* - [@JoaoAssRego](https://github.com/JoaoAssRego)

## 🙏 Agradecimentos

- Equipe de infraestrutura pela especificação dos requisitos
- Comunidade Streamlit pelos exemplos e documentação
- Todos os contribuidores do projeto

---

⭐ **Se este projeto foi útil, considere dar uma estrela!**

📧 **Dúvidas?** Abra uma [issue](https://github.com/JoaoAssRego/dashboard-monitoramento-vigia/issues)