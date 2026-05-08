# Backend — Painel IA na Educação

API FastAPI que expõe os projetos coletados pelo painel.

## Rodando localmente

```bash
cd backend
uv venv
source .venv/bin/activate
uv pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```

A API sobe em `http://localhost:8000`. Documentação interativa em `/docs`.

## Variáveis de ambiente

| Nome | Default | Descrição |
|---|---|---|
| `PAINEL_DB_PATH` | `../projetos_ia.db` | Caminho do SQLite. |

## Endpoints

- `GET /api/health` — healthcheck.
- `GET /api/projetos?fonte=&tipo=&limit=` — lista projetos com filtros e devolve também as opções disponíveis para os filtros.

## Seed de exemplo

Para popular o banco com 6 projetos fictícios e visualizar o painel sem rodar os scrapers:

```bash
python -m app.seed
```

O comando é idempotente: se o banco já tiver dados, nada é inserido.
