import Link from "next/link";

import { listarProjetos } from "@/lib/api";

type SearchParams = Promise<{
  fonte?: string | string[];
  tipo?: string | string[];
}>;

function toArray(value: string | string[] | undefined): string[] {
  if (!value) return [];
  return Array.isArray(value) ? value : [value];
}

export default async function Page({
  searchParams,
}: {
  searchParams: SearchParams;
}) {
  const sp = await searchParams;
  const fonteSelecionada = toArray(sp.fonte);
  const tipoSelecionado = toArray(sp.tipo);

  let data;
  let erro: string | null = null;
  try {
    data = await listarProjetos({
      fonte: fonteSelecionada,
      tipo: tipoSelecionado,
      limit: 200,
    });
  } catch (e) {
    erro = e instanceof Error ? e.message : "Erro desconhecido";
  }

  return (
    <main className="mx-auto w-full max-w-6xl px-6 py-10">
      <header className="mb-8">
        <h1 className="text-3xl font-semibold tracking-tight">
          Painel de IA na Educação
        </h1>
        <p className="mt-2 text-sm text-neutral-600 dark:text-neutral-400">
          Projetos de Inteligência Artificial aplicados à educação básica e
          superior, coletados de fontes confiáveis.
        </p>
      </header>

      {erro ? (
        <div className="rounded-md border border-red-300 bg-red-50 p-4 text-sm text-red-800 dark:border-red-900 dark:bg-red-950 dark:text-red-200">
          Não foi possível carregar os dados da API ({erro}). Verifique se o
          backend está rodando em{" "}
          <code className="font-mono">
            {process.env.NEXT_PUBLIC_API_URL ?? "http://localhost:8000"}
          </code>
          .
        </div>
      ) : (
        <>
          <section className="mb-6 grid grid-cols-2 gap-4 sm:grid-cols-4">
            <Metric label="Total de projetos" value={data!.total} />
            <Metric label="Fontes ativas" value={data!.fontes.length} />
            <Metric label="Categorias" value={data!.tipos.length} />
            <Metric label="Exibindo" value={data!.items.length} />
          </section>

          <form
            method="GET"
            className="mb-6 grid gap-4 rounded-lg border border-neutral-200 bg-white p-4 sm:grid-cols-[1fr_1fr_auto] dark:border-neutral-800 dark:bg-neutral-900"
          >
            <FilterSelect
              name="fonte"
              label="Fonte"
              options={data!.fontes}
              selected={fonteSelecionada}
            />
            <FilterSelect
              name="tipo"
              label="Tipo"
              options={data!.tipos}
              selected={tipoSelecionado}
            />
            <div className="flex items-end gap-2">
              <button
                type="submit"
                className="rounded-md bg-neutral-900 px-4 py-2 text-sm font-medium text-white hover:bg-neutral-800 dark:bg-white dark:text-neutral-900 dark:hover:bg-neutral-200"
              >
                Aplicar filtros
              </button>
              <Link
                href="/"
                className="rounded-md border border-neutral-300 px-4 py-2 text-sm font-medium hover:bg-neutral-100 dark:border-neutral-700 dark:hover:bg-neutral-800"
              >
                Limpar
              </Link>
            </div>
          </form>

          <section className="overflow-hidden rounded-lg border border-neutral-200 bg-white dark:border-neutral-800 dark:bg-neutral-900">
            {data!.items.length === 0 ? (
              <div className="p-8 text-center text-sm text-neutral-600 dark:text-neutral-400">
                Nenhum projeto encontrado para os filtros aplicados.
              </div>
            ) : (
              <div className="overflow-x-auto">
                <table className="min-w-full divide-y divide-neutral-200 text-sm dark:divide-neutral-800">
                  <thead className="bg-neutral-50 dark:bg-neutral-950">
                    <tr>
                      <Th>Título</Th>
                      <Th>Fonte</Th>
                      <Th>Tipo</Th>
                      <Th>Ano</Th>
                      <Th>Data</Th>
                    </tr>
                  </thead>
                  <tbody className="divide-y divide-neutral-200 dark:divide-neutral-800">
                    {data!.items.map((p) => (
                      <tr
                        key={p.id}
                        className="hover:bg-neutral-50 dark:hover:bg-neutral-800/50"
                      >
                        <td className="px-4 py-3">
                          {p.Link ? (
                            <a
                              href={p.Link}
                              target="_blank"
                              rel="noopener noreferrer"
                              className="font-medium text-blue-700 hover:underline dark:text-blue-400"
                            >
                              {p.Título ?? "(sem título)"}
                            </a>
                          ) : (
                            <span className="font-medium">
                              {p.Título ?? "(sem título)"}
                            </span>
                          )}
                          {p.Autores ? (
                            <div className="text-xs text-neutral-500 dark:text-neutral-400">
                              {p.Autores}
                            </div>
                          ) : null}
                        </td>
                        <td className="px-4 py-3 whitespace-nowrap">
                          {p.Fonte ?? "—"}
                        </td>
                        <td className="px-4 py-3 whitespace-nowrap">
                          {p.Tipo ?? "—"}
                        </td>
                        <td className="px-4 py-3 whitespace-nowrap">
                          {p.Ano ?? "—"}
                        </td>
                        <td className="px-4 py-3 whitespace-nowrap text-neutral-500">
                          {p.Data ?? "—"}
                        </td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>
            )}
          </section>
        </>
      )}
    </main>
  );
}

function Metric({ label, value }: { label: string; value: number }) {
  return (
    <div className="rounded-lg border border-neutral-200 bg-white p-4 dark:border-neutral-800 dark:bg-neutral-900">
      <div className="text-xs font-medium uppercase tracking-wide text-neutral-500 dark:text-neutral-400">
        {label}
      </div>
      <div className="mt-1 text-2xl font-semibold">{value}</div>
    </div>
  );
}

function FilterSelect({
  name,
  label,
  options,
  selected,
}: {
  name: string;
  label: string;
  options: string[];
  selected: string[];
}) {
  return (
    <label className="flex flex-col gap-1 text-sm">
      <span className="font-medium text-neutral-700 dark:text-neutral-300">
        {label}
      </span>
      <select
        name={name}
        multiple
        defaultValue={selected}
        size={Math.min(options.length || 1, 4)}
        className="rounded-md border border-neutral-300 bg-white px-2 py-1 text-sm dark:border-neutral-700 dark:bg-neutral-950"
      >
        {options.map((opt) => (
          <option key={opt} value={opt}>
            {opt}
          </option>
        ))}
      </select>
    </label>
  );
}

function Th({ children }: { children: React.ReactNode }) {
  return (
    <th className="px-4 py-2 text-left text-xs font-semibold uppercase tracking-wide text-neutral-600 dark:text-neutral-400">
      {children}
    </th>
  );
}
