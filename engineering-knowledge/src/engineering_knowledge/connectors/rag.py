from __future__ import annotations

import os
from typing import Any

import httpx


class RagHttpAdapter:
    """Optional adapter boundary for an existing RAG API.

    Expected default contract:
      POST {base_url}{search_path}
      Authorization: Bearer <token> (when configured)
      JSON body: {"query": "...", "top_k": 5}
      JSON response: {"results": [...]}

    This is a generic contract only. Confirm the actual service's OpenAPI schema
    and adjust this adapter before enabling it. No endpoint is called automatically.
    """

    def __init__(
        self,
        base_url: str | None = None,
        search_path: str | None = None,
        bearer_token: str | None = None,
        timeout: float = 30.0,
    ) -> None:
        self.base_url = (base_url or os.getenv("EXISTING_RAG_BASE_URL", "")).rstrip("/")
        self.search_path = search_path or os.getenv("EXISTING_RAG_SEARCH_PATH", "/query")
        self.bearer_token = bearer_token or os.getenv("EXISTING_RAG_BEARER_TOKEN", "")
        if not self.base_url:
            raise ValueError("EXISTING_RAG_BASE_URL is required")
        headers = {"Accept": "application/json"}
        if self.bearer_token:
            headers["Authorization"] = f"Bearer {self.bearer_token}"
        self.client = httpx.Client(timeout=timeout, headers=headers)

    def search(self, query: str, top_k: int = 5) -> list[dict[str, Any]]:
        response = self.client.post(
            f"{self.base_url}/{self.search_path.lstrip('/')}",
            json={"query": query, "top_k": max(1, min(top_k, 50))},
        )
        response.raise_for_status()
        payload = response.json()
        results = payload.get("results")
        if not isinstance(results, list):
            raise ValueError("RAG response must contain a list field named 'results'")
        return results

    def close(self) -> None:
        self.client.close()
