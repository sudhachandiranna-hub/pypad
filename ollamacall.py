import requests

MODEL_NAME = "qwen2.5:0.5b"
OLLAMA_URLS = [
    "http://localhost:11434/api/generate",
    "http://localhost:11435/api/generate",
]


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
