from __future__ import annotations

from typing import List, Optional
from pydantic import BaseModel


class Project(BaseModel):
    slug: str
    title: str
    subtitle: str
    category: str
    summary: str
    impact: str
    architecture: List[str]
    stack: List[str]
    demo_url: str
    repo_url: str
    image_url: Optional[str] = None
    highlights: List[str]
    local_run: str
    api_notes: Optional[str] = None
    readme_source: str
