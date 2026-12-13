from __future__ import annotations

import os
from typing import Any
from urllib.parse import quote

import httpx


class BitbucketCloudReadOnly:
    """Minimal Bitbucket Cloud API client using repository-read credentials.

    The client never writes to Bitbucket. It lists repositories, traverses source
    directories, and downloads file contents. Keep tokens in environment variables.
    """

    def __init__(
        self,
        workspace: str | None = None,
        username: str | None = None,
        api_token: str | None = None,
        base_url: str = "https://api.bitbucket.org/2.0",
        timeout: float = 30.0,
    ) -> None:
        self.workspace = workspace or os.getenv("BITBUCKET_WORKSPACE", "")
        self.username = username or os.getenv("BITBUCKET_USERNAME", "")
        self.api_token = api_token or os.getenv("BITBUCKET_API_TOKEN", "")
        if not all((self.workspace, self.username, self.api_token)):
            raise ValueError("Set BITBUCKET_WORKSPACE, BITBUCKET_USERNAME and BITBUCKET_API_TOKEN")
        self.base_url = base_url.rstrip("/")
        self.client = httpx.Client(
            auth=(self.username, self.api_token),
            timeout=timeout,
            headers={"Accept": "application/json"},
        )

    def close(self) -> None:
        self.client.close()

    def _json_pages(self, url: str):
        while url:
            response = self.client.get(url)
            response.raise_for_status()
            payload = response.json()
            yield from payload.get("values", [])
            url = payload.get("next")

    def list_repositories(self) -> list[dict[str, Any]]:
        url = f"{self.base_url}/repositories/{quote(self.workspace, safe='')}?pagelen=100"
        return [
            {"name": item.get("name"), "slug": item.get("slug"),
             "mainbranch": item.get("mainbranch", {}).get("name"),
             "is_private": item.get("is_private")}
            for item in self._json_pages(url)
        ]

    def list_source_files(self, repository_slug: str, revision: str = "HEAD") -> list[str]:
        repo = quote(repository_slug, safe="")
        ref = quote(revision, safe="")
        pending = [""]
        files: list[str] = []
        while pending:
            directory = pending.pop()
            suffix = f"/{quote(directory, safe='/')}" if directory else "/"
            url = f"{self.base_url}/repositories/{quote(self.workspace, safe='')}/{repo}/src/{ref}{suffix}?pagelen=100"
            for item in self._json_pages(url):
                path = item.get("path")
                if not path:
                    continue
                if item.get("type") == "commit_directory":
                    pending.append(path)
                elif item.get("type") == "commit_file":
                    files.append(path)
        return sorted(files)

    def fetch_file(self, repository_slug: str, path: str, revision: str = "HEAD") -> str:
        url = (
            f"{self.base_url}/repositories/{quote(self.workspace, safe='')}/"
            f"{quote(repository_slug, safe='')}/src/{quote(revision, safe='')}/"
            f"{quote(path, safe='/')}"
        )
        response = self.client.get(url, headers={"Accept": "text/plain"})
        response.raise_for_status()
        return response.text
