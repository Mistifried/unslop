# talks to any openai-compatible endpoint, defaults to local ollama so it's free
import json
import os
import re
import urllib.request

from .prompt import build

BASE_URL = os.environ.get("UNSLOP_BASE_URL", "http://localhost:11434/v1")
MODEL = os.environ.get("UNSLOP_MODEL", "llama3.1")
API_KEY = os.environ.get("UNSLOP_API_KEY", "ollama")
TEMP = 1.0  # higher temp = less predictable words = higher perplexity
TIMEOUT = int(os.environ.get("UNSLOP_TIMEOUT", "900"))  # big local models are slow


def _post(body):
    req = urllib.request.Request(
        BASE_URL.rstrip("/") + "/chat/completions",
        data=json.dumps(body).encode(),
        headers={"Content-Type": "application/json", "Authorization": "Bearer " + API_KEY},
    )
    with urllib.request.urlopen(req, timeout=TIMEOUT) as r:
        return json.load(r)


def rewrite(text, tone, model=MODEL, style="paraphrase"):
    body = {
        "model": model,
        "temperature": TEMP,
        "messages": [
            {"role": "system", "content": build(tone, style)},
            {"role": "user", "content": text},
        ],
    }
    out = _post(body)["choices"][0]["message"]["content"]
    # reasoning models leak their thinking, toss it
    return re.sub(r"<think>.*?</think>", "", out, flags=re.S).strip()
