export type Projeto = {
  id: number;
  Título?: string | null;
  Autores?: string | null;
  Ano?: string | null;
  Fonte?: string | null;
  Link?: string | null;
  Data?: string | null;
  Tipo?: string | null;
};

export type ProjetosResponse = {
  total: number;
  items: Projeto[];
  fontes: string[];
  tipos: string[];
};

const API_URL = process.env.NEXT_PUBLIC_API_URL ?? "http://localhost:8000";

export async function listarProjetos(params: {
  fonte?: string[];
  tipo?: string[];
  limit?: number;
}): Promise<ProjetosResponse> {
  const qs = new URLSearchParams();
  for (const f of params.fonte ?? []) qs.append("fonte", f);
  for (const t of params.tipo ?? []) qs.append("tipo", t);
  if (params.limit) qs.set("limit", String(params.limit));

  const res = await fetch(`${API_URL}/api/projetos?${qs.toString()}`, {
    cache: "no-store",
  });
  if (!res.ok) {
    throw new Error(`API error: ${res.status}`);
  }
  return res.json();
}
