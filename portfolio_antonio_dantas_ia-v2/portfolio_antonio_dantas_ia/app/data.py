from __future__ import annotations

from .modelos import (
    EducationItem,
    ExperienceItem,
    PrincipleItem,
    ProfileData,
    Project,
)


def get_profile_data() -> ProfileData:
    projects = [
        Project(
            slug="alerta-clima",
            title="Alerta Clima",
            subtitle="Previsão do tempo e alertas meteorológicos inteligentes via IA",
            category="Agentes & APIs em Tempo Real",
            summary=(
                "Aplicação web que fornece previsão meteorológica atual e dos próximos 7 dias "
                "para qualquer cidade informada pelo usuário via Open-Meteo API, com geocodificação "
                "direta por LLM e alertas contextuais em condições adversas."
            ),
            impact=(
                "Elimina a dependência de APIs pagas de geocodificação e entrega recomendações "
                "meteorológicas instantâneas com arquitetura enxuta, baixo custo operacional e CI/CD."
            ),
            architecture=[
                "Resolução de Lat/Long via LLM (LangChain + OpenAI)",
                "Consulta em tempo real à API pública Open-Meteo",
                "Análise de WMO Weather Code e geração de conselhos contextuais",
                "Backend RESTful em FastAPI + Frontend HTML/CSS/JS (chat guiado por menu)",
                "Deploy automatizado no GCP Cloud Run via GitHub Actions + GHCR + Artifact Registry",
            ],
            stack=[
                "Python 3.13",
                "FastAPI",
                "LangChain",
                "OpenAI",
                "Open-Meteo API",
                "Docker",
                "GitHub Actions",
                "GCP Cloud Run",
                "HTML5/CSS3/JS",
            ],
            demo_url="https://alerta-clima-574973424283.us-central1.run.app/",
            repo_url="https://github.com/ajndantas/I2A2-Grupo_01/blob/master/Insurminds/Desafio%205/alerta_clima/README.md#%EF%B8%8F-alerta-clima",
            image_url="/static/img/alerta-clima.png",
            highlights=[
                "Endpoints /api/v1/city, /api/v1/current, /api/v1/forecast, /api/v1/tips e /api/v1/cities",
                "Dicas categorizadas por IA (temperatura, tempestade, chuva, vento, UV, neblina, frio e inundação)",
                "Sessão via cookies (SessionMiddleware) para manter a cidade ativa durante a navegação",
            ],
            local_run="uvicorn app.main:app --host 0.0.0.0 --port 8003",
            api_notes="Requer API_KEY (opcionalmente API_KEY_OPENROUTER) e aceita cookies de sessão.",
            readme_source="README (3).md — Alerta Clima",
        ),
        Project(
            slug="agente-chatbot-seguro",
            title="Agente Inteligente Chatbot Seguro",
            subtitle="FAQ automatizado para segurados via RAG em base documental",
            category="RAG & Busca Vetorial",
            summary=(
                "Assistente conversacional focado no setor de seguros que responde perguntas frequentes "
                "com base em manuais técnicos, FAQs e termos de apólices indexados localmente."
            ),
            impact=(
                "Reduz carga operacional de suporte e aumenta a rastreabilidade das respostas "
                "por meio de recuperação semântica e prompts restritivos ao contexto."
            ),
            architecture=[
                "Ingestão e chunking de documentos técnicos (PDF, manuais, apólices)",
                "Embeddings locais com HuggingFace (all-MiniLM-L6-v2)",
                "Indexação e recuperação semântica com FAISS",
                "Orquestração RAG e memória conversacional via LangChain + OpenAI",
                "Interface Streamlit containerizada e publicada no GCP Cloud Run",
            ],
            stack=[
                "Python 3.13",
                "LangChain",
                "OpenAI",
                "RAG",
                "FAISS",
                "HuggingFace Embeddings",
                "Streamlit",
                "Docker",
                "GitHub Actions",
                "GCP Cloud Run",
            ],
            demo_url="https://agente-chatbotseguro-574973424283.us-central1.run.app",
            repo_url="https://github.com/ajndantas/I2A2-Grupo_01/tree/master/Insurminds/Desafio%202#-agente-inteligente-chatbot-seguro",
            image_url="/static/img/chatbot-seguro.png",
            highlights=[
                "Download local de embeddings via huggingface_models_download.py para menor latência",
                "Camada de cache e restrição ao contexto documental para mitigar alucinações",
                "Pipeline CI/CD para GHCR e deploy no Cloud Run",
            ],
            local_run="streamlit run app.py",
            api_notes="Requer API_KEY configurada no ambiente/build-arg.",
            readme_source="README (1).md — Agente Inteligente Chatbot Seguro",
        ),
        Project(
            slug="agente-documentos-fiscais",
            title="Agente de Documentos Fiscais (NF-e)",
            subtitle="OCR, visão computacional e LLM para extração e auditoria fiscal",
            category="Visão Computacional & OCR + LLM",
            summary=(
                "Pipeline que combina pré-processamento de imagem, OCR e LLMs para extrair, "
                "estruturar e responder perguntas em linguagem natural sobre notas fiscais (PDF, PNG ou CSV)."
            ),
            impact=(
                "Automatiza leitura e conferência de documentos fiscais complexos, reduzindo "
                "digitação manual e falhas de formatação em fluxos operacionais."
            ),
            architecture=[
                "Detecção real de MIME type via python-magic (libmagic)",
                "Conversão de PDF (pdf2image + Poppler) e pré-processamento com OpenCV",
                "Extração de texto com Tesseract OCR (idioma por)",
                "Estruturação JSON via LangChain + Pydantic parser (via OpenRouter/OpenAI)",
                "Backend FastAPI + persistência SQLAlchemy + Frontend HTML/CSS/JS no Cloud Run",
            ],
            stack=[
                "Python 3.13",
                "FastAPI",
                "Uvicorn",
                "LangChain",
                "OpenAI / OpenRouter",
                "OpenCV",
                "Tesseract OCR",
                "SQLAlchemy",
                "Pandas",
                "Docker",
                "GCP Cloud Run",
            ],
            demo_url="https://agente-nfs-574973424283.us-central1.run.app",
            repo_url="https://github.com/ajndantas/I2A2-Grupo_01/blob/master/Insurminds/Desafio%204/agente_docfiscais/README.md",
            image_url="/static/img/agente-nfe.png",
            highlights=[
                "Saídas estruturadas (text, table, chart, mixed) validadas com Pydantic",
                "Suporte multiplataforma (Windows, Linux, macOS) com Poppler e Tesseract",
                "Arquitetura modular separando rotas, modelos, OCR e agente RAG",
            ],
            local_run="uvicorn app.main:app --host 0.0.0.0 --port 8000",
            api_notes="Requer API_KEY, Tesseract (pacote por), Poppler e libmagic.",
            readme_source="README (2).md — Agente de Documentos Fiscais",
        ),
    ]

    experience = [
        ExperienceItem(
            role="Analista de Sistemas Sênior (Desenvolvimento, Dados & Integrações)",
            company="CNseg",
            period="01/2024 – Atual",
            location="Rio de Janeiro, RJ",
            highlights=[
                "Desenvolvimento de rotinas em Python e PL/SQL para ETL no ecossistema de BI Corporativo (QlikSense) e integração de APIs.",
                "Melhorias, integrações e sustentação evolutiva nos sistemas MXM e PROJURIS com foco em integridade e estabilidade.",
                "Documentação técnica, validação funcional e execução de casos de teste para entregas críticas em produção.",
            ],
        ),
        ExperienceItem(
            role="Especialista de Sistemas",
            company="Open Labs",
            period="11/2021 – 12/2023",
            location="Brasil",
            highlights=[
                "Sustentação, diagnóstico e depuração em ambiente Cloud Azure para o sistema integrado SIGO, com tuning de procedures PL/SQL.",
                "Automação de testes funcionais e de integração em APIs REST e SOAP (Postman, SoapUI) com equipes internacionais.",
                "Integração de componentes e suporte à produção em projetos de grande escala (Fibrasil e I-Systems).",
            ],
        ),
        ExperienceItem(
            role="Analista de Sistemas / Negócios Sênior",
            company="Porto Sudeste",
            period="06/2021 – 11/2021",
            location="Brasil",
            highlights=[
                "Integração técnica, parametrização e sustentação em produção do ERP Microsoft Dynamics Navision com equipes globais.",
            ],
        ),
        ExperienceItem(
            role="Especialista de TI / Analista de Sistemas Sênior",
            company="Oi",
            period="03/2008 – 06/2021",
            location="Brasil",
            highlights=[
                "Integrações corporativas, APIs e automações em Shell Script e PL/SQL sobre bancos Oracle de alto volume.",
                "Atuação técnica na adequação arquitetural e de dados dos sistemas de faturamento e cobrança (Projeto Nono Dígito).",
            ],
        ),
    ]

    education = [
        EducationItem(
            degree="Pós-graduação em Análise e Projeto de Sistemas",
            institution="PUC-Rio",
            year="2010",
        ),
        EducationItem(
            degree="Graduação em Engenharia de Telecomunicações",
            institution="UERJ",
            year="2006",
        ),
    ]

    principles = [
        PrincipleItem(
            title="Produção e Escalabilidade",
            description="Infraestrutura moderna em nuvem com isolamento em containers e deploys resilientes.",
        ),
        PrincipleItem(
            title="Autonomia de Agentes",
            description="Ferramentas onde a IA atua em fluxos reais com validação e rastreabilidade.",
        ),
        PrincipleItem(
            title="Raciocínio Avançado",
            description="Integração de LLMs focada em extração estruturada (JSON/Pydantic) e lógica analítica.",
        ),
    ]

    # RETORNO DE TODOS OS DADOS ACIMA EM UM OBJETO ProfileData
    return ProfileData(
        name="Antonio Dantas",
        full_name="Antonio João Nascimento Dantas",
        headline="Portfólio de Inteligência Artificial",
        #headline="Engenheiro de IA Generativa & Software com 18+ anos em sistemas críticos",
        roles=[
            "Engenheiro de IA Generativa",
            "LLM Engineer",
            "AI Solutions Engineer",
            "Engenheiro de Software",
        ],
        location="Rio de Janeiro, RJ",
        #phone="(21) 9 8801-4099",
        email="antonio.dantas@gmail.com",
        linkedin="https://www.linkedin.com/in/antoniodantasia/",
        #github="https://github.com/ajndantas",
        portfolio_short_url="https://tinyurl.com/antoniodantasia",
        #cv_download_url="/download-cv",
        cv_download_url="https://docs.google.com/document/d/17CrjRCgVTaW6qN3iaqZH9zZIbn570ShU/edit?usp=sharing&ouid=107734536976485800540&rtpof=true&sd=true",
        summary_short=(
            "Engenheiro de IA Generativa & Software com 18+ anos em sistemas críticos"
        ),
        summary=(
            "Engenheiro de Software com mais de 18 anos de atuação técnica em desenvolvimento, "
            "integração de sistemas, bancos de dados e automação, com foco em IA Generativa, "
            "RAG, OCR e aplicações baseadas em LLMs. Experiência prática em containerização "
            "e deploy contínuo na Google Cloud Platform (Python, FastAPI, LangChain, FAISS, Docker, GitHub Actions)."
        ),
        languages=["Inglês Fluente (leitura técnica avançada, escrita e comunicação profissional)"],
        skills={
            "IA Generativa & LLMs": [
                "OpenAI API",
                "Google Gemini",
                "LangChain",
                "RAG",
                "Prompt Engineering",
                "Function Calling",
                "Structured Outputs (Pydantic)",
            ],
            "Backend, Visão & Dados": [
                "Python",
                "FastAPI",
                "Streamlit",
                "Pydantic",
                "Pandas",
                "OpenCV",
                "Tesseract OCR",
                "SQLAlchemy",
                "APIs REST",
            ],
            "Bancos de Dados & Vetores": [
                "FAISS",
                "HuggingFace Embeddings",
                "Oracle SQL",
                "PL/SQL",
                "SQLite",
                "Modelagem de Dados",
            ],
            "Cloud, DevOps & Automação": [
                "Google Cloud Run",
                "Compute Engine",
                "Cloud SQL",
                "Artifact Registry",
                "Docker",
                "GitHub Actions (CI/CD)",
                "Linux",
                "n8n",
            ],
        },
        principles=principles,
        projects=projects,
        experience=experience,
        education=education,
    )
