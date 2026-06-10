import sys
from pathlib import Path

# Ensure project root is on sys.path so `core` imports work when running the script
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from core import ollama_client


def main():
    prompt = "Write a single-sentence confirmation message: Ollama integration test successful."
    try:
        out = ollama_client.generate(prompt, model="llama2", max_tokens=60, timeout=10)
        print("Ollama output:\n", out)
    except Exception as e:
        print("Ollama generation failed:", repr(e))


if __name__ == "__main__":
    main()
