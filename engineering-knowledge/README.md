# Engineering Knowledge Core (public starter)

A small, local-first foundation for collecting engineering documents and retrieving traceable evidence during pull-request review.

This directory is intentionally generic. It contains no company repository names, private endpoints, credentials, internal source code, or customer data.

## What works in v1

- FastAPI service for adding documents and searching indexed knowledge.
- SQLite storage with full-text search (FTS5).
- Evidence records retain source type, source name, path, revision, and optional line range.
- Read-only Bitbucket Cloud connector primitives (repository listing, recursive source-file listing, file retrieval).
- An optional HTTP adapter boundary for an existing RAG service; its request/response contract must be configured to match the real service.
- Local tests and a no-Docker setup.

## What is deliberately not claimed

- No live Bitbucket account has been connected.
- No existing RAG service has been connected.
- No production repositories have been ingested.
- SQLite FTS is lexical search, not vector/semantic retrieval.
- This is a knowledge retrieval foundation, not an autonomous PR reviewer.

## Quick start

Python 3.11+ is recommended.

```bash
cd engineering-knowledge
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
uvicorn engineering_knowledge.api:app --reload
```

Open `http://127.0.0.1:8000/docs`.

Set `EKI_DB_PATH` to change the SQLite file location. The default is `./data/knowledge.db`.

## Add a document

```bash
curl -X POST http://127.0.0.1:8000/documents \
  -H 'Content-Type: application/json' \
  -d '{
    "source_type": "sample",
    "source_name": "demo-project",
    "path": "docs/architecture.md",
    "revision": "demo-v1",
    "title": "Architecture overview",
    "content": "The API layer validates requests before calling domain services.",
    "line_start": 1,
    "line_end": 1
  }'
```

Search:

```bash
curl 'http://127.0.0.1:8000/search?q=API%20layer'
```

Every search hit includes a stable document id and source locator. Treat results as evidence pointers, not proof that a claim is correct.

## Bitbucket connector configuration

The connector is read-only and uses a Bitbucket Cloud API token with repository read permission. Set:

- `BITBUCKET_WORKSPACE`
- `BITBUCKET_USERNAME`
- `BITBUCKET_API_TOKEN`

Never commit real values. See `.env.example`. The connector exposes primitives; ingestion orchestration and organization-specific repository selection are intentionally left to runtime configuration.

## Existing RAG integration

The `RagHttpAdapter` is an optional boundary, not a preconfigured integration. Supply the actual endpoint and bearer token at runtime and ensure the remote service accepts the documented JSON contract in `connectors/rag.py`. Adapt that thin class if the existing service has a different contract. Do not duplicate or re-index an existing vector store without first understanding its API and ownership model.

## Run tests

```bash
pytest
```

## Next validation gates

1. Run locally and verify the sample document/search flow.
2. Provide a test Bitbucket workspace/repository and a read-only API token; verify pagination and file retrieval.
3. Provide the existing RAG API OpenAPI specification or request/response examples; implement and test the exact adapter contract.
4. Evaluate retrieval quality against a curated set of real engineering questions before connecting this to PR review.
5. Keep production credentials and internal data in a private runtime, never in this public repository.
