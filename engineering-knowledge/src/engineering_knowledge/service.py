from __future__ import annotations

import json
import re
import sqlite3
from typing import Any

from .db import connect
from .models import DocumentIn


def upsert_document(document: DocumentIn, db_path=None) -> int:
    payload = document.model_dump()
    metadata_json = json.dumps(payload.pop("metadata"), sort_keys=True)
    with connect(db_path) as db:
        existing = db.execute(
            """SELECT id FROM documents
               WHERE source_type=? AND source_name=? AND path=? AND revision=?""",
            (payload["source_type"], payload["source_name"], payload["path"], payload["revision"]),
        ).fetchone()
        if existing:
            doc_id = int(existing["id"])
            db.execute(
                """UPDATE documents SET title=?, content=?, line_start=?, line_end=?,
                   metadata_json=? WHERE id=?""",
                (payload["title"], payload["content"], payload["line_start"],
                 payload["line_end"], metadata_json, doc_id),
            )
            return doc_id
        cursor = db.execute(
            """INSERT INTO documents
               (source_type, source_name, path, revision, title, content,
                line_start, line_end, metadata_json)
               VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)""",
            (payload["source_type"], payload["source_name"], payload["path"],
             payload["revision"], payload["title"], payload["content"],
             payload["line_start"], payload["line_end"], metadata_json),
        )
        return int(cursor.lastrowid)


def _fts_query(query: str) -> str:
    # Treat user input as terms, not raw FTS syntax.
    terms = re.findall(r"[\w.-]+", query, flags=re.UNICODE)
    return " AND ".join(f'"{term.replace(chr(34), chr(34) * 2)}"' for term in terms)


def search_documents(query: str, limit: int = 10, db_path=None) -> list[dict[str, Any]]:
    expression = _fts_query(query)
    if not expression:
        return []
    limit = max(1, min(limit, 50))
    with connect(db_path) as db:
        rows = db.execute(
            """SELECT d.id, d.source_type, d.source_name, d.path, d.revision,
                      d.title, substr(d.content, 1, 500) AS snippet,
                      d.line_start, d.line_end, d.created_at,
                      bm25(documents_fts) AS score
               FROM documents_fts
               JOIN documents d ON d.id = documents_fts.rowid
               WHERE documents_fts MATCH ?
               ORDER BY score
               LIMIT ?""",
            (expression, limit),
        ).fetchall()
        return [dict(row) for row in rows]


def get_document(document_id: int, db_path=None) -> dict[str, Any] | None:
    with connect(db_path) as db:
        row = db.execute(
            """SELECT id, source_type, source_name, path, revision, title,
                      content, line_start, line_end, metadata_json, created_at
               FROM documents WHERE id=?""",
            (document_id,),
        ).fetchone()
        if row is None:
            return None
        result = dict(row)
        result["metadata"] = json.loads(result.pop("metadata_json"))
        return result
