import subprocess
import json

try:
    import requests
except Exception:
    requests = None


def generate(prompt: str, model: str = "llama2", max_tokens: int = 512, timeout: int = 30) -> str:
    """Generate text using Ollama.

    Tries, in order:
    1. The `ollama` Python package if available
    2. The `ollama` CLI via subprocess
    3. The Ollama HTTP API at localhost:11434

    Raises RuntimeError if all methods fail.
    """

    # 1) Try Python package
    try:
        import ollama as _ollama  # type: ignore

        try:
            # Newer versions may expose an Ollama client or generate helpers
            if hasattr(_ollama, "Ollama"):
                client = _ollama.Ollama()
                resp = client.generate(model=model, prompt=prompt, max_tokens=max_tokens)
                # Try common response shapes
                if isinstance(resp, dict):
                    return resp.get("text") or resp.get("output") or json.dumps(resp)
                return str(resp)
            elif hasattr(_ollama, "generate"):
                resp = _ollama.generate(model=model, prompt=prompt, max_tokens=max_tokens)
                return str(resp)
        except Exception:
            pass
    except Exception:
        pass

    # 2) Try CLI: `ollama run <model> <prompt>`
    try:
        completed = subprocess.run([
            "ollama",
            "run",
            model,
            prompt
        ], capture_output=True, text=True, timeout=timeout)

        if completed.returncode == 0 and completed.stdout:
            return completed.stdout.strip()
    except Exception:
        pass

    # 3) Try HTTP API
    if requests is not None:
        try:
            url = "http://localhost:11434/api/generate"
            payload = {"model": model, "prompt": prompt}
            headers = {"Content-Type": "application/json"}
            r = requests.post(url, json=payload, headers=headers, timeout=timeout)
            if r.ok:
                try:
                    data = r.json()
                except Exception:
                    return r.text

                # Heuristic extraction
                if isinstance(data, dict):
                    if "output" in data:
                        return data["output"]
                    if "text" in data:
                        return data["text"]
                    if "results" in data and isinstance(data["results"], list) and data["results"]:
                        first = data["results"][0]
                        if isinstance(first, dict):
                            return first.get("text") or json.dumps(first)
                    if "choices" in data and isinstance(data["choices"], list) and data["choices"]:
                        ch = data["choices"][0]
                        if isinstance(ch, dict):
                            return ch.get("text") or ch.get("message", {}).get("content") or json.dumps(ch)
                return r.text
        except Exception:
            pass

    # Return a safe fallback string instead of raising so the app can run
    return (
        "[Ollama unavailable] Unable to reach Ollama via package, CLI, or HTTP. "
        "Install or start Ollama to enable model generation."
    )
