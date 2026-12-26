"""Defaults and configuration shared by CLI commands."""

from dataclasses import dataclass
import os
from pathlib import Path

CATALOG_NAME = "ollama-launch-models.json"
DEFAULT_OLLAMA_URL = "http://127.0.0.1:11434"
DEFAULT_MAX_CONTEXT = 32768
DEFAULT_RETAIN = 3


@dataclass(frozen=True)
class Config:
    catalog: Path
    ollama_url: str
    max_context: int

    @classmethod
    def from_options(
        cls, catalog=None, ollama_url=None, max_context=None, *, use_ollama=True
    ):
        codex_home = Path(os.environ.get("CODEX_HOME") or Path.home() / ".codex")
        catalog = Path(
            catalog or os.environ.get("MODELSYNC_CATALOG") or codex_home / CATALOG_NAME
        ).expanduser()
        ollama_url = ollama_url or os.environ.get("OLLAMA_HOST") or DEFAULT_OLLAMA_URL
        if use_ollama and max_context is None:
            max_context = os.environ.get("MODELSYNC_MAX_CONTEXT", DEFAULT_MAX_CONTEXT)
        max_context = int(max_context if max_context is not None else DEFAULT_MAX_CONTEXT)
        if max_context < 1:
            raise ValueError("maximum context must be a positive integer")
        return cls(catalog, ollama_url, max_context)
