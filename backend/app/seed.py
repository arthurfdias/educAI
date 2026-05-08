from datetime import datetime

from .db import get_conn, init_db

EXEMPLOS = [
    (
        "Sistema de tutoria inteligente para matemática",
        "Silva, J.",
        "2024",
        "CAPES",
        "https://example.com/1",
        "Tutoria Inteligente",
    ),
    (
        "Avaliação automatizada de redações com BERT",
        "Souza, M.",
        "2023",
        "Google Acadêmico",
        "https://example.com/2",
        "Avaliação Automatizada",
    ),
    (
        "Plataforma adaptativa de ensino de programação",
        "Lima, A.",
        "2024",
        "UNESCO",
        "https://example.com/3",
        "Ensino Personalizado",
    ),
    (
        "Painel de gestão escolar com IA preditiva",
        "Costa, R.",
        "2023",
        "MEC",
        "https://example.com/4",
        "Gestão Educacional",
    ),
    (
        "Chatbot tutor para ensino de física",
        "Pereira, L.",
        "2024",
        "Google Acadêmico",
        "https://example.com/5",
        "Tutoria Inteligente",
    ),
    (
        "Recomendação personalizada de exercícios",
        "Almeida, F.",
        "2022",
        "CAPES",
        "https://example.com/6",
        "Ensino Personalizado",
    ),
]


def main() -> None:
    init_db()
    hoje = datetime.today().strftime("%Y-%m-%d")
    rows = [(t, a, ano, fonte, link, hoje, tipo) for t, a, ano, fonte, link, tipo in EXEMPLOS]
    with get_conn() as conn:
        existing = conn.execute("SELECT COUNT(*) FROM projetos").fetchone()[0]
        if existing:
            print(f"DB já tem {existing} projetos — nada a fazer.")
            return
        conn.executemany(
            'INSERT INTO projetos ("Título","Autores","Ano","Fonte","Link","Data","Tipo") '
            "VALUES (?,?,?,?,?,?,?)",
            rows,
        )
        conn.commit()
        total = conn.execute("SELECT COUNT(*) FROM projetos").fetchone()[0]
    print(f"Seed inserido. Total de projetos: {total}.")


if __name__ == "__main__":
    main()
