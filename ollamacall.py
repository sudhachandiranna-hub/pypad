import json

import requests

MODEL_NAME = "qwen2.5:0.5b"
OLLAMA_URLS = [
    "http://localhost:11434/api/generate",
    "http://localhost:11435/api/generate",
]


def stream_topic_lesson(topic: str):
    """Yield a friendly, analogy-driven Python lesson for `topic`, chunk by chunk."""
    prompt = f"""You are a warm, encouraging Python teacher explaining ideas to a total beginner.

Teach the topic: "{topic}"

Rules:
- Open with one simple, everyday analogy that captures the core idea (no code yet).
- Keep the tone friendly and conversational, like explaining to a curious friend.
- Then include one short, beginner-friendly Python code example that matches the analogy.
- End with a single-sentence takeaway.
- Use markdown: a short heading, the analogy as a paragraph, a fenced ```python code block, then the takeaway.
- Keep the whole lesson under 200 words.
"""
    payload = {
        "model": MODEL_NAME,
        "prompt": prompt,
        "stream": True,
        "options": {"temperature": 0.5, "top_k": 40, "top_p": 0.9},
    }

    last_error = None
    for url in OLLAMA_URLS:
        try:
            with requests.post(url, json=payload, stream=True, timeout=120) as response:
                response.raise_for_status()
                for line in response.iter_lines():
                    if not line:
                        continue
                    chunk = json.loads(line)
                    if chunk.get("response"):
                        yield chunk["response"]
                    if chunk.get("done"):
                        return
                return
        except Exception as e:
            last_error = f"{url}: {e}"

    yield (
        "\n\n⚠️ Unable to connect to Ollama. Tried the following endpoints: "
        f"{', '.join(OLLAMA_URLS)}. Last error: {last_error}"
    )


def warm_up_model() -> bool:
    """Send a tiny throwaway request so the model is already loaded in memory
    before the user's real prompt, hiding Ollama's cold-start lag."""
    payload = {"model": MODEL_NAME, "prompt": "hi", "stream": False}
    for url in OLLAMA_URLS:
        try:
            requests.post(url, json=payload, timeout=120)
            return True
        except Exception:
            continue
    return False


def debug_python_error(code: str, error_message: str) -> str:
    prompt = f"""
You are a Python debugging assistant.
Code: {code}
Error: {error_message}
Your task:
Explain the error.
Identify the cause.
Provide corrected code.
Keep explanation short.
Format:
Error Explanation
...
Corrected Code
...
Why It Works
..."""
    payload = {
        "model": MODEL_NAME,
        "prompt": prompt,
        "stream": False,
    }

    last_error = None
    for url in OLLAMA_URLS:
        try:
            response = requests.post(url, json=payload, timeout=120)
            response.raise_for_status()
            return response.json().get("response", "No response returned from Ollama.")
        except Exception as e:
            last_error = f"{url}: {e}"

    return (
        "Unable to connect to Ollama. Tried the following endpoints: "
        f"{', '.join(OLLAMA_URLS)}. Last error: {last_error}"
    )
