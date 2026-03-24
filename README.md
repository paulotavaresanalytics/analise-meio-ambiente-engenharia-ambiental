# Projeto de Análise de Dados Ambientais

Projeto fictício e ilustrativo de análise de dados para uma **empresa brasileira de engenharia ambiental de grande porte**, com foco em indicadores estratégicos de sustentabilidade e monitoramento territorial.

## Tema do projeto
**Meio Ambiente**

## Empresa fictícia
**EcoAxis Engenharia Ambiental S.A.**

A EcoAxis atua em monitoramento ambiental, gestão de impactos, auditorias técnicas e inteligência de dados para grandes operações industriais e urbanas no Brasil.

## Objetivo
Construir um projeto completo de análise de dados com foco em cinco métricas ambientais:

- Emissão de CO₂
- Poluição por cidade
- Desmatamento
- Qualidade da água
- Temperatura

Todos os dados deste repositório são **fictícios**, criados apenas para fins de estudo, portfólio e demonstração técnica no GitHub.

## Estrutura do projeto

```bash
analise-meio-ambiente-engenharia-ambiental/
├── assets/
│   ├── emissao_co2_por_cidade.png
│   ├── qualidade_agua.png
│   └── temperatura_mensal.png
├── data/
│   ├── processed/
│   │   └── indicadores_resumo.csv
│   └── raw/
│       └── dados_ambientais.csv
├── notebooks/
│   └── analise_ambiental.ipynb
├── reports/
│   └── relatorio_executivo.md
├── src/
│   ├── analysis.py
│   └── generate_data.py
├── .gitignore
├── README.md
└── requirements.txt
```

## Base de dados
A base contém registros mensais fictícios de 8 cidades brasileiras ao longo de 12 meses de 2025.

### Variáveis principais
- `mes`: mês de referência
- `cidade`: cidade monitorada
- `uf`: estado
- `emissao_co2_ton`: emissão mensal estimada de CO₂ em toneladas
- `indice_poluicao`: índice sintético de poluição urbana
- `area_desmatada_ha`: área desmatada estimada em hectares
- `qualidade_agua_ica`: índice de qualidade da água
- `temperatura_media_c`: temperatura média mensal em °C

## Principais análises realizadas

### 1. Emissão de CO₂
Avaliação do volume total anual emitido por cidade, identificando locais com maior pressão ambiental associada a atividades urbanas e industriais.

### 2. Poluição por cidade
Comparação do índice médio de poluição entre cidades para identificar áreas críticas e oportunidades de mitigação.

### 3. Desmatamento
Soma anual da área desmatada por cidade, útil para acompanhamento territorial e políticas de preservação.

### 4. Qualidade da água
Análise do ICA médio para identificar possíveis riscos ambientais e necessidade de intervenção em recursos hídricos.

### 5. Temperatura
Monitoramento da temperatura média ao longo do ano para observar padrões sazonais e possíveis efeitos ambientais associados.

## Insights fictícios do projeto
- **Cuiabá** e **Marabá** aparecem entre as cidades com maior risco ambiental agregado.
- **Rio Branco** apresenta melhor desempenho em qualidade média da água.
- **Manaus** e **Belém** concentram volumes relevantes de emissão anual de CO₂.
- Há indícios fictícios de relação entre maior poluição e pior qualidade média da água em algumas localidades.

## Como executar o projeto

### 1. Clone o repositório
```bash
git clone https://github.com/seu-usuario/analise-meio-ambiente-engenharia-ambiental.git
cd analise-meio-ambiente-engenharia-ambiental
```

### 2. Crie um ambiente virtual
```bash
python -m venv .venv
```

### 3. Ative o ambiente
**Windows**
```bash
.venv\Scripts\activate
```

**Linux/macOS**
```bash
source .venv/bin/activate
```

### 4. Instale as dependências
```bash
pip install -r requirements.txt
```

### 5. Execute a análise
```bash
python src/analysis.py
```

## Tecnologias utilizadas
- Python
- Pandas
- NumPy
- Matplotlib
- Jupyter Notebook

## Possíveis melhorias futuras
- Criar dashboard em Power BI ou Streamlit
- Aplicar modelo de previsão para emissão e temperatura
- Inserir geolocalização e mapa temático por cidade
- Adicionar alertas automáticos para risco ambiental
- Simular cenários de redução de impacto

## Observação importante
Este projeto foi desenvolvido com **dados fictícios e ilustrativos**, sem qualquer vínculo com empresas, cidades ou medições reais.

## Autor
Projeto desenvolvido para portfólio profissional em análise de dados.
