import os
import threading
import time
from collections import deque
from functools import lru_cache
from pathlib import Path

import httpx2
from dotenv import load_dotenv
from google import genai
from google.genai import errors, types
from pydantic import ValidationError

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_MODEL = "gemini-3.5-flash-lite"
TIMEOUT_MS = 60_000
REQUESTS_PER_MINUTE = 14
OUTPUT_ATTEMPTS = 2
RETRY_OPTIONS = types.HttpRetryOptions(attempts=5, initial_delay=5, max_delay=30)

load_dotenv(ROOT / ".env")
client_lock = threading.Lock()
rate_lock = threading.Lock()
request_times = deque()


class LLMError(RuntimeError):
    pass


@lru_cache(maxsize=1)
def create_client():
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise LLMError("GEMINI_API_KEY bulunamadı. .env dosyasını kontrol edin.")
    return genai.Client(
        api_key=api_key,
        http_options=types.HttpOptions(
            timeout=TIMEOUT_MS, retry_options=RETRY_OPTIONS
        ),
    )


def get_client():
    with client_lock:
        return create_client()


def wait_for_slot():
    with rate_lock:
        if len(request_times) == REQUESTS_PER_MINUTE:
            wait = request_times.popleft() + 60 - time.monotonic()
            if wait > 0:
                time.sleep(wait)
        request_times.append(time.monotonic())


def describe_api_error(error):
    if error.code == 429:
        return "Gemini kullanım kotası doldu. Bir süre sonra tekrar deneyin."
    if error.code in (401, 403) or "API key" in str(error):
        return "Gemini API anahtarı geçersiz. .env dosyasını kontrol edin."
    if error.code == 404:
        return "Gemini modeli bulunamadı. GEMINI_MODEL değerini kontrol edin."
    if error.code >= 500:
        return "Gemini şu anda cevap veremiyor. Bir süre sonra tekrar deneyin."
    return f"Gemini isteği kabul etmedi (hata kodu {error.code})."


def generate(prompt, schema=None):
    options = {"temperature": 0}
    if schema:
        options["response_mime_type"] = "application/json"
        options["response_schema"] = schema

    for _ in range(OUTPUT_ATTEMPTS):
        wait_for_slot()
        try:
            response = get_client().models.generate_content(
                model=os.getenv("GEMINI_MODEL") or DEFAULT_MODEL,
                contents=prompt,
                config=types.GenerateContentConfig(**options),
            )
        except errors.APIError as error:
            raise LLMError(describe_api_error(error)) from error
        except httpx2.TransportError as error:
            raise LLMError(
                "Gemini'ye bağlanılamadı. İnternet bağlantınızı kontrol edin."
            ) from error

        if not response.text:
            continue
        if not schema:
            return response.text
        try:
            return schema.model_validate_json(response.text)
        except ValidationError:
            continue

    raise LLMError("Model geçerli bir cevap üretemedi. Tekrar deneyin.")
