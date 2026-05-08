# Agência de Agentes — Painel de IA na Educação

Conjunto de subagentes especializados (formato Claude Code) para o projeto `painel_ia_educ.py`. Cada arquivo `.md` neste diretório define um agente com seu prompt de sistema e o conjunto de ferramentas permitidas.

## Agentes

| Arquivo | Papel |
|---|---|
| `scraper.md` | Coletores das fontes (CAPES, MEC, UNESCO, universidades, Google Acadêmico, edtechs). |
| `classifier.md` | Classificação dos projetos nas categorias canônicas. |
| `data-engineer.md` | Schema SQLite, migrações, índices e exportação Excel. |
| `dashboard.md` | Interface Streamlit, filtros, gráficos e UX. |
| `scheduler.md` | Agendamento APScheduler (busca diária às 17h) e operação. |
| `qa-tester.md` | Testes pytest do pipeline completo. |

## Como instalar como subagentes do Claude Code

```bash
mkdir -p ~/.claude/agents
cp agency-agentes/*.md ~/.claude/agents/
```

Depois disso, no Claude Code, os agentes aparecerão pelo nome (ex.: `scraper`, `classifier`) e poderão ser acionados explicitamente ou automaticamente conforme a descrição de cada um.
