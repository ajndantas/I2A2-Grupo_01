from __future__ import annotations

from typing import List
from pydantic import BaseModel


class ExperienceItem(BaseModel):
    role: str
    company: str
    period: str
    location: str
    highlights: List[str]
