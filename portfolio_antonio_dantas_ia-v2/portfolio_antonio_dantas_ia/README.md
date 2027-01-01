# Portfólio Web — Antonio Dantas (Engenharia de IA & LLMs)

Aplicação web em **FastAPI + Jinja2 + HTML/CSS/JS** estruturada para apresentar projetos de IA generativa, RAG, OCR e trajetória profissional de **Antonio João Nascimento Dantas**.

## Execução local

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```

Acesse `http://127.0.0.1:8000`.
