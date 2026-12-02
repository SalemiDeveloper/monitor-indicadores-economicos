
# Monitor de Indicadores Econômicos

Pipeline de Engenharia de Dados desenvolvido em Python para coleta, validação, transformação, armazenamento e análise de indicadores econômicos brasileiros disponibilizados pelo Banco Central do Brasil.

## Objetivo

O projeto tem como objetivo praticar conceitos de Engenharia de Dados por meio da construção de um pipeline ETL, trabalhando com dados econômicos reais e transformando-os em informações que facilitam a análise e o acompanhamento dos indicadores.

## Indicadores monitorados

Os dados são obtidos por meio da API do Banco Central do Brasil (SGS).

| Indicador | Código SGS | Periodicidade |
|---|---:|---|
| Selic | 11 | Diária |
| IPCA | 433 | Mensal |
| CDI | 12 | Diária |

## Tecnologias utilizadas

- Python
- SQLite
- Matplotlib
- API REST do Banco Central do Brasil
- Unittest

## Arquitetura

O projeto segue um fluxo ETL dividido em seis etapas:

1. **Extração:** coleta dos indicadores econômicos por meio da API do Banco Central.
2. **Validação:** verifica datas, valores, duplicidades e consistência dos registros.
3. **Transformação:** padroniza os dados para armazenamento e análise.
4. **Carga:** armazena os registros em um banco SQLite.
5. **Análise:** realiza cálculos e comparações entre os indicadores.
6. **Visualização:** gera gráficos para facilitar a interpretação dos dados.

## Estrutura do projeto

```text
monitor-indicadores-economicos/
├── data/
│   ├── raw/
│   └── processed/
│       └── charts/
├── database/
├── logs/
├── src/
│   ├── analytics/
│   ├── config/
│   ├── database/
│   ├── extract/
│   ├── transform/
│   ├── utils/
│   ├── validation/
│   ├── run_extraction.py
│   ├── run_validation.py
│   ├── run_transform.py
│   ├── run_load.py
│   ├── run_analytics.py
│   ├── run_charts.py
│   └── run_pipeline.py
├── tests/
├── .gitignore
├── requirements.txt
└── README.md
```

## Como executar

### Pré-requisitos

- Python 3.15 ou compatível com as funcionalidades utilizadas.
- Git (opcional).

### 1. Clonar o repositório

```bash
git clone https://github.com/SalemiDeveloper/monitor-indicadores-economicos.git
cd monitor-indicadores-economicos
```

### 2. Criar ambiente virtual

```bash
python -m venv .venv
```

Ativar no Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Instalar dependências

```bash
pip install -r requirements.txt
```

### 4. Executar o pipeline

Na raiz do projeto:

```bash
python -m src.run_pipeline
```

Os dados serão coletados, processados, armazenados e analisados automaticamente.

### 5. Executar os testes

```bash
python -m unittest discover -s tests -p "test_*.py" -v
```

## Visualizações

Os gráficos gerados pelo pipeline são armazenados em:

```text
data/processed/charts/
```

Gráficos disponíveis:

- Evolução da Selic.
- Evolução do IPCA.
- Comparação entre Selic e CDI.

## Fonte dos dados

Banco Central do Brasil — Sistema Gerenciador de Séries Temporais (SGS).

https://www3.bcb.gov.br/sgspub/

API de dados:

https://api.bcb.gov.br/

## Aprendizados

Durante o desenvolvimento, foram trabalhados conceitos de:

- Construção de pipelines ETL.
- Consumo de APIs REST.
- Validação e qualidade de dados.
- Manipulação e transformação de dados.
- Persistência de dados com SQLite.
- Consultas SQL.
- Análise de séries temporais.
- Visualização de dados.
- Logging e tratamento de erros.
- Testes automatizados.

## Autor

Desenvolvido como projeto prático de estudos em Engenharia de Dados e Inteligência Artificial.
