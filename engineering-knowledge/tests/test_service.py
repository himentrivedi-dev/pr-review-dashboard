from pathlib import Path

from engineering_knowledge.db import initialize
from engineering_knowledge.models import DocumentIn
from engineering_knowledge.service import get_document, search_documents, upsert_document


def test_document_ingest_search_and_evidence(tmp_path: Path):
    db_path = tmp_path / "test.db"
    initialize(db_path)
    doc = DocumentIn(
        source_type="sample",
        source_name="demo",
        path="docs/design.md",
        revision="abc123",
        title="Request validation",
        content="The API validates incoming requests before calling the domain service.",
        line_start=12,
        line_end=18,
        metadata={"kind": "architecture"},
    )
    doc_id = upsert_document(doc, db_path)
    hits = search_documents("validates incoming requests", db_path=db_path)
    assert len(hits) == 1
    assert hits[0]["id"] == doc_id
    assert hits[0]["path"] == "docs/design.md"
    assert hits[0]["revision"] == "abc123"
    assert hits[0]["line_start"] == 12
    full = get_document(doc_id, db_path)
    assert full is not None
    assert full["metadata"]["kind"] == "architecture"


def test_upsert_same_source_revision_updates_existing_record(tmp_path: Path):
    db_path = tmp_path / "test.db"
    initialize(db_path)
    base = {
        "source_type": "sample", "source_name": "demo",
        "path": "README.md", "revision": "v1",
        "title": "Initial", "content": "First version",
    }
    first = upsert_document(DocumentIn(**base), db_path)
    second = upsert_document(DocumentIn(**{**base, "title": "Updated", "content": "Second version"}), db_path)
    assert first == second
    assert get_document(first, db_path)["title"] == "Updated"
