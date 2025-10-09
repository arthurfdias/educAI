
# 🧠 Painel de IA na Educação

Este projeto é um painel automatizado que realiza **busca ativa** sobre projetos de Inteligência Artificial aplicados à **educação básica e ensino superior**, coletando dados de fontes confiáveis, classificando os projetos por tipo e armazenando em banco de dados e planilhas.

---

## 🚀 Funcionalidades

- 🔍 Busca automatizada em fontes confiáveis:
  - CAPES
  - MEC
  - UNESCO
  - Universidades
  - Google Acadêmico
  - Sites de edtechs

- 🧠 Classificação automática dos projetos por tipo:
  - Tutoria Inteligente
  - Avaliação Automatizada
  - Ensino Personalizado
  - Gestão Educacional
  - Outros

- 🗃️ Armazenamento dos dados:
  - Banco de dados local SQLite
  - Exportação para Excel (.xlsx)

- 📅 Agendamento automático:
  - Busca diária às **17h** via `APScheduler`

- 📊 Interface interativa com filtros:
  - Fonte
  - Tipo de projeto
  - Nível educacional
  - Data da coleta

---

## 🛠️ Tecnologias Utilizadas

- Python
- Streamlit
- SQLite
- Pandas
- BeautifulSoup
- Scholarly
- APScheduler
- Openpyxl

---

## 📦 Instalação

1. Clone o repositório:
   ```bash
   git clone https://github.com/seu-usuario/painel-ia-educacao.git
   cd painel-ia-educacao
