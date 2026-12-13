from __future__ import annotations

import os
from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException, Query

from .db import initialize
from .models import DocumentIn
from .service import get_document, search_documents, upsert_document


@asynccontextmanager
async def lifespan(_: FastAPI):
    initialize()
    yield


app = FastAPI(
    title="Engineering Knowledge Core",
    version="0.1.0",
    description="Local-first engineering knowledge search with traceable source evidence.",
    lifespan=lifespan,
)


@app.get("/health")
def health() -> dict:
    return {"status": "ok", "storage": "sqlite", "search": "fts5"}


@app.post("/documents", status_code=201)
def add_document(document: DocumentIn) -> dict:
    if document.line_start and document.line_end and document.line_end < document.line_start:
        raise HTTPException(status_code=422, detail="line_end must be greater than or equal to line_start")
    document_id = upsert_document(document)
    return {"id": document_id, "status": "indexed", "evidence": {
        "source_type": document.source_type,
        "source_name": document.source_name,
        "path": document.path,
        "revision": document.revision,
        "line_start": document.line_start,
        "line_end": document.line_end,
    }}


@app.get("/search")
def search(q: str = Query(min_length=1), limit: int = Query(default=10, ge=1, le=50)) -> dict:
    return {"query": q, "mode": "lexical", "results": search_documents(q, limit)}


@app.get("/documents/{document_id}")
def document_detail(document_id: int) -> dict:
    document = get_document(document_id)
    if document is None:
        raise HTTPException(status_code=404, detail="Document not found")
    return document
