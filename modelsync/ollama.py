"""Read installed models and model metadata from the Ollama API."""

from dataclasses import dataclass
from http.client import HTTPException
import json
from urllib.parse import urlsplit
from urllib.request import Request, urlopen

from .config import DEFAULT_MAX_CONTEXT


class OllamaError(RuntimeError):
    """Ollama could not provide the requested information."""


@dataclass(frozen=True)
class ModelInfo:
    capabilities: frozenset
    context_window: int
    cloud: bool


class OllamaClient:
    def __init__(self, url, timeout=15):
        if "://" not in url:
            url = "http://" + url
        parsed = urlsplit(url)
        if (
            parsed.scheme not in {"http", "https"}
            or not parsed.hostname
            or parsed.username is not None
            or parsed.query
            or parsed.fragment
        ):
            raise ValueError("Ollama URL must be an HTTP or HTTPS server URL")
        self.url = url.rstrip("/")
        self.timeout = timeout

    def _request(self, endpoint, payload=None):
        data = json.dumps(payload).encode("utf-8") if payload is not None else None
        request = Request(
            self.url + endpoint, data=data, headers={"Content-Type": "application/json"}
        )
        try:
            with urlopen(request, timeout=self.timeout) as response:
                result = json.load(response)
        except (OSError, HTTPException, ValueError) as exc:
            raise OllamaError(f"{endpoint} at {self.url}: {exc}") from exc
        if not isinstance(result, dict) or "error" in result:
            raise OllamaError(f"{endpoint} at {self.url}: invalid or error response")
        return result

    def installed(self):
        models = self._request("/api/tags").get("models")
        if not isinstance(models, list):
            raise OllamaError("/api/tags: expected a models list")
        installed = {}
        for model in models:
            if not isinstance(model, dict):
                raise OllamaError("/api/tags: invalid model record")
            name = model.get("name") or model.get("model")
            if not isinstance(name, str) or not name.strip():
                raise OllamaError("/api/tags: model record has no name")
            installed[name] = installed.get(name, False) or _remote(model)
        return installed

    def show(self, name, max_context, remote=False):
        result = self._request("/api/show", {"model": name})
        capabilities = result.get("capabilities")
        if not isinstance(capabilities, list) or any(
            not isinstance(capability, str) for capability in capabilities
        ):
            raise OllamaError("/api/show: expected a capabilities list")
        metadata = result.get("model_info") or {}
        if not isinstance(metadata, dict):
            raise OllamaError("/api/show: invalid model_info")

        def valid_context(key):
            return type(metadata.get(key)) is int and metadata[key] > 0

        architecture = metadata.get("general.architecture")
        context_key = f"{architecture}.context_length"
        if architecture and valid_context(context_key):
            context = metadata[context_key]
        else:
            context = max(
                (metadata[key] for key in metadata
                 if key.endswith(".context_length") and valid_context(key)),
                default=DEFAULT_MAX_CONTEXT,
            )
        tag = name.rsplit("/", 1)[-1].partition(":")[2].lower()
        cloud = remote or _remote(result) or tag == "cloud" or tag.endswith("-cloud")
        return ModelInfo(frozenset(capabilities), min(context, max_context), cloud)


def _remote(record):
    return bool(record.get("remote_model") or record.get("remote_host"))
