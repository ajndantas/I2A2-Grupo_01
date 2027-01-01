from __future__ import annotations

from pydantic import BaseModel


class EducationItem(BaseModel):
    degree: str
    institution: str
    year: str
