# PyPad

A Streamlit app for learning Python interactively, powered by a local Ollama model.

<img width="1920" height="1020" alt="image" src="https://github.com/user-attachments/assets/2030d4af-672d-4562-beb9-86118685e064" />


- **`learn_app.py`** — the main app: pick a topic from the sidebar and get a friendly, analogy-driven lesson streamed live from Ollama.
- **`app.py`** — the original code-editor app: run/edit sample code per topic, plus an Ollama-powered "Fix Error" debug assistant.

## Prerequisites

- Python 3.9+
- ~1 GB free disk space (for the Ollama model)

## 1. Install Ollama

**Windows:** download and run the installer from [ollama.com/download](https://ollama.com/download).

**macOS:**
```bash
brew install ollama
```

**Linux:**
```bash
curl -fsSL https://ollama.com/install.sh | sh
```

Verify the install:
```bash
ollama --version
```

## 2. Pull the model

This app uses `qwen2.5:0.5b` (set in `ollamacall.py`):
```bash
ollama pull qwen2.5:0.5b
```

## 3. Run Ollama

On Windows/macOS, the installer sets Ollama up as a background service that starts automatically — check the system tray. If it's not running, start it manually:
```bash
ollama serve
```

This serves the API at `http://localhost:11434`. Leave this running in its own terminal.

Confirm it's reachable:
```bash
curl http://localhost:11434
```

> Note: `ollamacall.py` also tries `http://localhost:11435` as a fallback. You don't need to set this up — it's only used if a second Ollama instance happens to be running on that port.

## 4. Install Python dependencies

From the project folder:
```bash
pip install -r requirements.txt
```

## 5. Run the app

```bash
streamlit run learn_app.py
```

Streamlit will open the app in your browser at `http://localhost:8501` (use `--server.port 8502` if that port is already taken, e.g. by `app.py`).

## Using the app

- On first load, PyPad shows a brief **"Initializing…"** spinner while it warms up the Ollama model in the background — this hides the model's cold-start delay.
- Pick a topic from the sidebar (Variables, Loops, Functions, etc.). The lesson streams in live, written in a friendly tone with an everyday analogy plus a short code example.
- Click **Regenerate** to get a fresh take on the same topic.

### Optional: the code-editor app (`app.py`)

```bash
streamlit run app.py --server.port 8502
```

Each tab covers a Python topic with editable sample code you can run. In the **Debug Assistant** section, click "Load Broken Example" (or run code that errors) to populate an error, then click **Fix Error using Ollama** to get an explanation and corrected code from the local model.

## Troubleshooting

| Problem | Fix |
|---|---|
| `Unable to connect to Ollama` in the app | Make sure `ollama serve` is running and `ollama pull qwen2.5:0.5b` completed. |
| `streamlit: command not found` | Re-run `pip install -r requirements.txt`, or use `python -m streamlit run learn_app.py`. |
| Port 8501 already in use | `streamlit run learn_app.py --server.port 8502` |
