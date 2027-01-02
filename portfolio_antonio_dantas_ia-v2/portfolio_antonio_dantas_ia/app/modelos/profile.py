from __future__ import annotations

from typing import Dict, List, Optional
from pydantic import BaseModel, Field

from .education import EducationItem
from .experience import ExperienceItem
from .principle import PrincipleItem
from .project import Project


class ProfileData(BaseModel):
    name: str
    full_name: str
    headline: str
    roles: List[str]
    location: str
    #phone: str
    email: str
    linkedin: str
    #github: str
    portfolio_short_url: str
    cv_download_url: Optional[str]
    summary: str
    summary_short: str
    languages: List[str]
    skills: Dict[str, List[str]]
    principles: List[PrincipleItem] = Field(default_factory=list)
    projects: List[Project] = Field(default_factory=list)
    experience: List[ExperienceItem] = Field(default_factory=list)
    education: List[EducationItem] = Field(default_factory=list)
