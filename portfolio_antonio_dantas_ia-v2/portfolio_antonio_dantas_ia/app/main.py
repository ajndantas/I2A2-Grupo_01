from __future__ import annotations

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from .rotas.portfolio import router as portfolio_router

app = FastAPI(
    title="Portfólio IA — Antonio Dantas",
    description="Aplicação web em FastAPI + Jinja2 para divulgação de projetos de IA e trajetória profissional.",
    version="1.1.0",
)

app.mount("/static", StaticFiles(directory="frontend"), name="static")
app.include_router(portfolio_router)


@app.get("/healthz")
async def healthz() -> dict[str, str]:
    return {"status": "ok"}
