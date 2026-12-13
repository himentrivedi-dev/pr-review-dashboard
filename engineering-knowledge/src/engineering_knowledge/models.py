from __future__ import annotations

from pydantic import BaseModel, Field, ConfigDict


class DocumentIn(BaseModel):
    model_config = ConfigDict(extra="forbid")
    source_type: str = Field(min_length=1, max_length=80)
    source_name: str = Field(min_length=1, max_length=200)
    path: str = Field(min_length=1, max_length=1000)
    revision: str = Field(min_length=1, max_length=200)
    title: str = Field(min_length=1, max_length=1000)
    content: str = Field(min_length=1)
    line_start: int | None = Field(default=None, ge=1)
    line_end: int | None = Field(default=None, ge=1)
    metadata: dict = Field(default_factory=dict)


class SearchHit(BaseModel):
    id: int
    source_type: str
    source_name: str
    path: str
    revision: str
    title: str
    snippet: str
    line_start: int | None = None
    line_end: int | None = None
    created_at: str
    score: float | None = None
