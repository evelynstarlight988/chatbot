import os
import openai
import requests
import json
from dotenv import load_dotenv

# 🔐 Load API key dari .env file (optional, aman buat deploy)
load_dotenv()
openai.api_key = os.getenv("OPENAI_API_KEY")

# 🎭 Modifier untuk gaya bahasa (tone)
def apply_tone(prompt, tone):
    tone_instructions = {
        "Formal": "Jawab dengan gaya bahasa formal dan sopan.",
        "Casual": "Jawab dengan gaya santai dan mudah dimengerti.",
        "Humorous": "Jawab dengan gaya lucu dan menghibur.",
        "Professional": "Jawab dengan gaya profesional dan ringkas.",
        "Sarcastic": "Jawab dengan gaya sarkastik tapi tetap informatif."
    }
    instruction = tone_instructions.get(tone, "")
    return f"{instruction}\n\n{prompt}"

# 🌐 Modifier untuk bahasa respon
def apply_language(prompt, language):
    if language == "Indonesia":
        return f"Jawab pertanyaan berikut dalam bahasa Indonesia:\n\n{prompt}"
    elif language == "English":
        return f"Answer the following question in English:\n\n{prompt}"
    elif language == "Chinese":
        return f"请用中文回答以下问题：\n\n{prompt}"
    else:
        return prompt

# 🧾 Modifier untuk format respon
def apply_format(prompt, response_format):
    format_instructions = {
        "Text": "",  # default
        "Bullet Points": "Jawab dalam bentuk poin-poin yang jelas dan terstruktur.",
        "Code": "Jawab dalam format kode atau blok teknis jika memungkinkan."
    }
    instruction = format_instructions.get(response_format, "")
    return f"{instruction}\n\n{prompt}" if instruction else prompt

# 🧠 Query OpenAI backend
def query_openai(prompt, model="gpt-3.5-turbo", temperature=0.7, max_tokens=500):
    try:
        response = openai.ChatCompletion.create(
            model=model,
            messages=[{"role": "user", "content": prompt}],
            temperature=temperature,
            max_tokens=max_tokens
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"⚠️ Error from OpenAI: {str(e)}"

# 🧠 Query Ollama backend (local LLM)
def query_ollama_local(prompt, model="llama2", temperature=0.7, max_tokens=500):
    try:
        response = requests.post(
            "http://localhost:11434/api/generate",
            json={
                "model": model,
                "prompt": prompt,
                "temperature": temperature,
                "max_tokens": max_tokens
            },
            stream=True
        )

        output = ""
        for line in response.iter_lines():
            if line:
                try:
                    data = json.loads(line.decode('utf-8'))
                    output += data.get("response", "") or data.get("output", "")
                except Exception as e:
                    print("Line decode error:", e)
        return output
    except Exception as e:
        return f"⚠️ Error from Ollama: {str(e)}"

# 🔀 Dispatcher untuk backend
def get_response(prompt, backend="OpenAI", model="gpt-3.5-turbo", temperature=0.7, max_tokens=500):
    if backend == "OpenAI":
        return query_openai(prompt, model, temperature, max_tokens)
    elif backend == "Ollama":
        return query_ollama_local(prompt, model, temperature, max_tokens)
    else:
        return "❌ Backend tidak dikenali."