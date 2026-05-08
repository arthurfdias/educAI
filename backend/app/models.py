from typing import Optional

from pydantic import BaseModel, Field


class Projeto(BaseModel):
    id: int
    titulo: Optional[str] = Field(default=None, alias="Título")
    autores: Optional[str] = Field(default=None, alias="Autores")
    ano: Optional[str] = Field(default=None, alias="Ano")
    fonte: Optional[str] = Field(default=None, alias="Fonte")
    link: Optional[str] = Field(default=None, alias="Link")
    data: Optional[str] = Field(default=None, alias="Data")
    tipo: Optional[str] = Field(default=None, alias="Tipo")

    model_config = {"populate_by_name": True}


class ProjetosResponse(BaseModel):
    total: int
    items: list[Projeto]
    fontes: list[str]
    tipos: list[str]
