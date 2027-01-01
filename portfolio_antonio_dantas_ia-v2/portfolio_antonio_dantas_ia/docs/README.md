# 🚀 Portfólio de Inteligência Artificial

Bem-vindo(a)! Sou Antonio Dantas, Analista de Sistemas Sênior focado no desenvolvimento de **aplicações práticas de IA, Engenharia de Dados e Automação de Workflows**. Aqui você encontrará soluções prontas para produção que unem **LLMs, Sistemas de Agentes e Visão Computacional** para resolver desafios reais de negócios.

Querendo entrar em contato, fique à vontade para se conectar comigo no Linkedin.

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Conectar-blue?style=for-the-badge&logo=linkedin)](https://www.linkedin.com/in/antoniodantasia/)

---

## 🛠️ Projetos em Destaque

| Projeto                                        | Solução Prática                                                                                                                     | Stack Principal                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           | Links                                                                                                                                                                                                              |
| :--------------------------------------------- | :------------------------------------------------------------------------------------------------------------------------------------- | :---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **🌦️ Alerta Clima**                    | **Previsão meteorológica e alertas inteligentes via IA, e por meio de consumo de API**, para cidades informadas pelo usuário | ![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white) ![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=flat-square&logo=fastapi&logoColor=white) ![LangChain](https://img.shields.io/badge/LangChain-1C3C3A?style=flat-square&logo=langchain&logoColor=white) ![OpenAI](https://img.shields.io/badge/OpenAI-412991?style=flat-square&logo=openai&logoColor=white) ![Docker](https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white) ![Google Cloud](https://img.shields.io/badge/Google_Cloud-4285F4?style=flat-square&logo=google-cloud&logoColor=white) ![GitHub Actions](https://img.shields.io/badge/GitHub_Actions-2088FF?style=flat-square&logo=github-actions&logoColor=white) , `Open-Meteo API`, `HTML5/CSS3/JS`                                                                                                                                                                 | [Demonstração](https://alerta-clima-574973424283.us-central1.run.app/) \| [Código](<https://github.com/ajndantas/I2A2-Grupo_01/blob/master/Insurminds/Desafio%205/alerta_clima/README.md#%EF%B8%8F-alerta-clima>) |
| **🤖 Agente Inteligente Chatbot Seguro** | **FAQ automatizado** para segurados **via RAG** com documentos técnicos de apólices e manuais.                           | ![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white) ![LangChain](https://img.shields.io/badge/LangChain-1C3C3A?style=flat-square&logo=langchain&logoColor=white) ![OpenAI](https://img.shields.io/badge/OpenAI-412991?style=flat-square&logo=openai&logoColor=white) ![RAG](https://img.shields.io/badge/RAG-black?style=flat&logo=databricks&logoColor=white) ![FAISS](https://img.shields.io/badge/FAISS-blue?style=flat&logo=meta&logoColor=white) ![Docker](https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white) ![Google Cloud](https://img.shields.io/badge/Google_Cloud-4285F4?style=flat-square&logo=google-cloud&logoColor=white) ![GitHub Actions](https://img.shields.io/badge/GitHub_Actions-2088FF?style=flat-square&logo=github-actions&logoColor=white) ![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=flat-square&logo=streamlit&logoColor=white)`HuggingFace` | [Demonstração](https://agente-chatbotseguro-574973424283.us-central1.run.app) \| [Código](<https://github.com/ajndantas/I2A2-Grupo_01/tree/master/Insurminds/Desafio%202#-agente-inteligente-chatbot-seguro>)     |
| **🧾 Agente de Documentos Fiscais**      | **OCR e LLM para extração e consulta de NF-e** via linguagem natural.                                                          | ![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white) ![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=flat-square&logo=fastapi&logoColor=white) ![LangChain](https://img.shields.io/badge/LangChain-1C3C3A?style=flat-square&logo=langchain&logoColor=white) ![OpenAI](https://img.shields.io/badge/OpenAI-412991?style=flat-square&logo=openai&logoColor=white) ![Docker](https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white) ![Google Cloud](https://img.shields.io/badge/Google_Cloud-4285F4?style=flat-square&logo=google-cloud&logoColor=white) ![GitHub Actions](https://img.shields.io/badge/GitHub_Actions-2088FF?style=flat-square&logo=github-actions&logoColor=white) `Tesseract OCR, HTML5/CSS3/JS`                                                                                                                                                                       | [Demonstração](https://agente-nfs-574973424283.us-central1.run.app) \| [Código](<https://github.com/ajndantas/I2A2-Grupo_01/blob/master/Insurminds/Desafio%204/agente_docfiscais/README.md>)                      |

---

## 🌦️ Alerta Clima — Previsão do Tempo e Alertas Inteligentes

Aplicação web que fornece **previsão meteorológica atual e dos próximos 7 dias, por meio de consumo de API**, para qualquer cidade informada pelo usuário. O sistema utiliza Inteligência Artificial para geocodificação direta e para a geração automatizada de **alertas inteligentes e conselhos contextuais** diante de condições climáticas adversas (tempestades, chuvas fortes, nevoeiro, neve, etc).

* **🎯 Impacto:** Fornecimento instantâneo de dados meteorológicos com recomendações personalizadas geradas por IA, eliminando a dependência de APIs pagas de geocodificação e auxiliando na tomada de decisão rápida e prevenção de riscos.
* **🏗️ Arquitetura:** Resolução de Lat/Long via LLM -> Consulta em tempo real à API pública Open-Meteo -> Análise de WMO Weather Code e geração de conselhos/dicas via LangChain -> Backend RESTful em FastAPI -> Interface web interativa (Chat) -> Deploy automatizado na GCP Cloud Run via CI/CD (GitHub Actions + GHCR + Artifact Registry).
* **🧠 Tecnologias:** ![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white) ![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=flat-square&logo=fastapi&logoColor=white) ![LangChain](https://img.shields.io/badge/LangChain-1C3C3A?style=flat-square&logo=langchain&logoColor=white) ![OpenAI](https://img.shields.io/badge/OpenAI-412991?style=flat-square&logo=openai&logoColor=white) ![Docker](https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white) ![Google Cloud](https://img.shields.io/badge/Google_Cloud-4285F4?style=flat-square&logo=google-cloud&logoColor=white) ![GitHub Actions](https://img.shields.io/badge/GitHub_Actions-2088FF?style=flat-square&logo=github-actions&logoColor=white) , `Open-Meteo API`, `HTML5/CSS3/JS`.

🌐 **[Acesse a Demonstração Ativa](https://alerta-clima-574973424283.us-central1.run.app/)** | 📂 **[Repositório do Código](<https://github.com/ajndantas/I2A2-Grupo_01/blob/master/Insurminds/Desafio%205/alerta_clima/README.md#%EF%B8%8F-alerta-clima>)**

![1796742856584](image/README/1796742856584.png)

---

## 🤖 Agente Inteligente Chatbot Seguro

Aplicação de FAQ inteligente voltada para segurados, que responde perguntas frequentes de forma instantânea utilizando **Inteligência Contextual (RAG)**. O sistema consulta documentos técnicos locais — como manuais e termos de apólices — para garantir que a IA forneça informações baseadas em dados reais.

* **🎯 Impacto:** Automação do atendimento a segurados com respostas contextualizadas e precisas, reduzindo a carga operacional de suporte e aumentando a qualidade das respostas através de base documental verificada.
* **🏗️ Arquitetura:** Ingestão de documentos (PDF/manuais) -> Embeddings locais (HuggingFace `all-MiniLM-L6-v2`) -> Orquestração RAG (LangChain + FAISS) -> Interface Streamlit -> Deploy containerizado na Cloud Run.
* **🧠 Tecnologias:** ![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white) ![LangChain](https://img.shields.io/badge/LangChain-1C3C3A?style=flat-square&logo=langchain&logoColor=white) ![OpenAI](https://img.shields.io/badge/OpenAI-412991?style=flat-square&logo=openai&logoColor=white) ![RAG](https://img.shields.io/badge/RAG-black?style=flat&logo=databricks&logoColor=white) ![FAISS](https://img.shields.io/badge/FAISS-blue?style=flat&logo=meta&logoColor=white) ![Docker](https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white) ![Google Cloud](https://img.shields.io/badge/Google_Cloud-4285F4?style=flat-square&logo=google-cloud&logoColor=white) ![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=flat-square&logo=streamlit&logoColor=white) , `HuggingFace`.

🌐 **[Acesse a Demonstração Ativa](https://agente-chatbotseguro-574973424283.us-central1.run.app)** | 📂 **[Repositório do Código](<https://github.com/ajndantas/I2A2-Grupo_01/tree/master/Insurminds/Desafio%202#-agente-inteligente-chatbot-seguro>)**

![1796744270066](image/README/1796744270066.png)

---

## 🧾 Agente de Documentos Fiscais (NF-e)

Aplicação inteligente que combina **OCR e Modelos de Linguagem (LLMs)** para interpretar e estruturar dados de notas fiscais complexas disponibilizadas em formato PDF, imagem ou CSV. O sistema permite auditorias rápidas através de perguntas em linguagem natural diretamente sobre os dados extraídos.

* **🎯 Impacto:** Redução do tempo de conferência manual de notas fiscais através de extração automatizada de dados com alta tolerância a falhas de formatação.
* **🏗️ Arquitetura:** Pipeline de ingestão -> Extração de texto (Tesseract/OpenCV) -> Orquestração de contexto RAG (LangChain) -> Deploy em container gerenciado.
* **🧠 Tecnologias:** ![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white) ![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=flat-square&logo=fastapi&logoColor=white) ![LangChain](https://img.shields.io/badge/LangChain-1C3C3A?style=flat-square&logo=langchain&logoColor=white) ![OpenAI](https://img.shields.io/badge/OpenAI-412991?style=flat-square&logo=openai&logoColor=white) ![Docker](https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white) ![Google Cloud](https://img.shields.io/badge/Google_Cloud-4285F4?style=flat-square&logo=google-cloud&logoColor=white) `HTML5/CSS3/JS`,`HTML5/CSS3/JS, Tesseract OCR`, `Pandas`.

🌐 **[Acesse a Demonstração Ativa](https://agente-nfs-574973424283.us-central1.run.app)** | 📂 **[Repositório do Código](<https://github.com/ajndantas/I2A2-Grupo_01/blob/master/Insurminds/Desafio%204/agente_docfiscais/README.md>)**

![1796742754472](image/README/1796742754472.png)

---

## 🧠 Diretrizes do Portfólio

O desenvolvimento destes projetos é focado em engenharia rigorosa para resolver gargalos corporativos de dados:

- **Produção e Escalabilidade:** Infraestrutura moderna em nuvem com isolamento em containers e deploys resilientes.
- **Autonomia de Agentes:** Implementação de ferramentas onde a IA atua ativamente na tomada de decisão sobre os fluxos de dados.
- **Raciocínio Avançado:** Integração de modelos de fronteira focados em extração estruturada (JSON Output) e lógica analítica complexa.

---

*Construído com Python, Inteligência Artificial e foco em automação avançada. ☕*
