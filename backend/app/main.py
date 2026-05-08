from typing import Optional

from fastapi import FastAPI, Query
from fastapi.middleware.cors import CORSMiddleware

from .db import get_conn, init_db
from .models import Projeto, ProjetosResponse

app = FastAPI(title="Painel IA na Educação", version="0.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.on_event("startup")
def _startup() -> None:
    init_db()


@app.get("/api/health")
def health() -> dict:
    return {"status": "ok"}


@app.get("/api/projetos", response_model=ProjetosResponse)
def listar_projetos(
    fonte: Optional[list[str]] = Query(default=None),
    tipo: Optional[list[str]] = Query(default=None),
    limit: int = Query(default=200, ge=1, le=1000),
) -> ProjetosResponse:
    where: list[str] = []
    params: list = []

    if fonte:
        placeholders = ",".join("?" * len(fonte))
        where.append(f'"Fonte" IN ({placeholders})')
        params.extend(fonte)
    if tipo:
        placeholders = ",".join("?" * len(tipo))
        where.append(f'"Tipo" IN ({placeholders})')
        params.extend(tipo)

    where_sql = f"WHERE {' AND '.join(where)}" if where else ""

    with get_conn() as conn:
        rows = conn.execute(
            f'SELECT * FROM projetos {where_sql} ORDER BY id DESC LIMIT ?',
            (*params, limit),
        ).fetchall()
        total = conn.execute(
            f'SELECT COUNT(*) FROM projetos {where_sql}', params
        ).fetchone()[0]
        fontes = [
            r[0]
            for r in conn.execute(
                'SELECT DISTINCT "Fonte" FROM projetos WHERE "Fonte" IS NOT NULL ORDER BY "Fonte"'
            ).fetchall()
        ]
        tipos = [
            r[0]
            for r in conn.execute(
                'SELECT DISTINCT "Tipo" FROM projetos WHERE "Tipo" IS NOT NULL ORDER BY "Tipo"'
            ).fetchall()
        ]

    items = [Projeto.model_validate(dict(r)) for r in rows]
    return ProjetosResponse(total=total, items=items, fontes=fontes, tipos=tipos)
