from __future__ import annotations

from pydantic import BaseModel


class PrincipleItem(BaseModel):
    title: str
    description: str
