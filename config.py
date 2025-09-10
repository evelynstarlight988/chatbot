# 📌 Model list untuk dropdown UI
OPENAI_MODELS = ["gpt-3.5-turbo", "gpt-4"]
OLLAMA_MODELS = ["llama2", "mistral", "gemma"]

MODEL_LIST = OPENAI_MODELS + OLLAMA_MODELS

# Default backend dan model
DEFAULT_BACKEND = "OpenAI"
DEFAULT_MODEL_OPENAI = "gpt-3.5-turbo"
DEFAULT_MODEL_OLLAMA = "llama2"

# Endpoint lokal Ollama
OLLAMA_ENDPOINT = "http://localhost:11434/api/generate"