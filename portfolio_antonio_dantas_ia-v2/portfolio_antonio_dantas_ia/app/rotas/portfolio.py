from __future__ import annotations

from pathlib import Path
from fastapi import APIRouter, HTTPException, Request
from fastapi.responses import FileResponse, HTMLResponse, JSONResponse
from fastapi.templating import Jinja2Templates

from ..data import get_profile_data

router = APIRouter()

templates = Jinja2Templates(directory="templates")

CV_PATH = Path("frontend/docs/CV_Antonio_Dantas.docx")


@router.get("/", response_class=HTMLResponse)
async def home(request: Request) -> HTMLResponse:
    profile = get_profile_data()
    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={
            "page_title": f"{profile.name} — Portfólio de IA & Engenharia",
            "profile": profile,
            "active_page": "home",
        },
    )


@router.get("/projetos/{slug}", response_class=HTMLResponse)
async def project_detail(request: Request, slug: str) -> HTMLResponse:
    profile = get_profile_data()
    project = next((p for p in profile.projects if p.slug == slug), None)
    if project is None:
        raise HTTPException(status_code=404, detail="Projeto não encontrado")

    return templates.TemplateResponse(
        request=request,
        name="project_detail.html",
        context={
            "page_title": f"{project.title} — {profile.name}",
            "profile": profile,
            "project": project,
            "active_page": "projects",
        },
    )


@router.get("/curriculo", response_class=HTMLResponse)
async def resume(request: Request) -> HTMLResponse:
    profile = get_profile_data()
    return templates.TemplateResponse(
        request=request,
        name="resume.html",
        context={
            "page_title": f"Currículo — {profile.name}",
            "profile": profile,
            "active_page": "resume",
        },
    )


@router.get("/download-cv")
async def download_cv() -> FileResponse:
    if not CV_PATH.exists():
        raise HTTPException(
            status_code=404,
            detail="Arquivo de currículo não encontrado em frontend/docs/CV_Antonio_Dantas.docx.",
        )
    return FileResponse(
        path=CV_PATH,
        filename="CV_Antonio_Dantas.docx",
        media_type="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
    )


@router.get("/api/v1/profile")
async def api_profile() -> JSONResponse:
    profile = get_profile_data()
    return JSONResponse(content=profile.model_dump())


@router.get("/api/v1/projects")
async def api_projects(stack: str | None = None) -> JSONResponse:
    profile = get_profile_data()
    projects = profile.projects
    if stack:
        needle = stack.strip().lower()
        projects = [
            p for p in projects if any(needle in item.lower() for item in p.stack)
        ]
    return JSONResponse(content=[p.model_dump() for p in projects])
