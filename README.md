# GPT Voice Assistant

A voice assistant that records speech, sends the transcription to an OpenAI-compatible chat API, and reads the response aloud.

## Requirements

- Python 3.10 or newer
- A working microphone and speakers
- Either Ollama running locally, or another OpenAI-compatible API

## Setup

```bash
python -m venv .venv

# Windows PowerShell
.venv\Scripts\Activate.ps1

python -m pip install -r requirements.txt
```

Copy `.env.example` to `.env` and update the values if needed. The default configuration uses Ollama at `http://localhost:11434/v1` with the `llama3.1` model.

For OpenAI, set `OPENAI_BASE_URL=https://api.openai.com/v1`, provide your own `OPENAI_API_KEY` in `.env`, and choose an available `OPENAI_MODEL`.

Run the assistant with:

```bash
python gpt_voice_assistant.py
```

Press `Ctrl+C` to stop it.

## Security

Never commit `.env` or an API key. The repository's previous Git history contained a credential, so create a new repository history before the first push. Revoke and replace that old key in the OpenAI dashboard immediately.
# gpt_voice_assistant
