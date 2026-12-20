"""AI task assistant with a safe local demo mode and optional live AI provider."""
import json
import os
import re
from typing import Any
from urllib.request import Request, urlopen
from urllib.error import URLError, HTTPError


SYSTEM_PROMPT = """You are a task-planning assistant.
Return only a JSON object with exactly these keys:
- summary: a concise summary of the user's task (1 to 300 characters)
- action_items: an array of 1 to 5 short actionable steps
Use only information stated or clearly implied by the user. Do not invent dates,
people, requirements, or facts. Reply in the same language as the user's input.
Do not include Markdown fences or commentary."""

class AIOutputError(ValueError):
    """Raised when an AI response does not match the required output contract."""


def validate_output(data: Any) -> dict:
    """Validate and normalize the structured AI response."""
    if not isinstance(data, dict):
        raise AIOutputError("پاسخ باید یک شیء JSON باشد.")
    if set(data.keys()) != {"summary", "action_items"}:
        raise AIOutputError("ساختار پاسخ معتبر نیست.")
    summary = data["summary"]
    items = data["action_items"]
    if not isinstance(summary, str) or not summary.strip() or len(summary.strip()) > 300:
        raise AIOutputError("خلاصه باید بین ۱ تا ۳۰۰ نویسه باشد.")
    if not isinstance(items, list) or not 1 <= len(items) <= 5:
        raise AIOutputError("تعداد اقدامات باید بین ۱ تا ۵ مورد باشد.")
    cleaned = []
    for item in items:
        if not isinstance(item, str) or not item.strip() or len(item.strip()) > 120:
            raise AIOutputError("هر اقدام باید متن معتبر و حداکثر ۱۲۰ نویسه داشته باشد.")
        cleaned.append(item.strip())
    return {"summary": summary.strip(), "action_items": cleaned}


def build_prompt(task_description: str) -> str:
    return (
        "وظیفه زیر را طبق دستورالعمل سیستم خلاصه کن و اقدامات را استخراج کن. "
        "فقط اطلاعات موجود در متن را استفاده کن.\n\n"
        f"متن وظیفه:\n{task_description.strip()}"
    )


def demo_output(task_description: str) -> dict:
    """Deterministic offline demonstration; this is not a live language model."""
    normalized = re.sub(r"\s+", " ", task_description).strip()
    parts = [
        p.strip(" .،؛:!-")
        for p in re.split(r"[.!?؟؛;\n]+|،\s*(?=و |سپس |بعد )", normalized)
        if p.strip(" .،؛:!-")
    ]
    summary = normalized[:297].rstrip()
    if len(normalized) > 300:
        summary += "..."
    items = parts[:5] or [normalized[:120]]
    items = [item[:120] for item in items]
    return validate_output({"summary": summary, "action_items": items})


def call_live_ai(task_description: str) -> dict:
    """Call an OpenAI-compatible Chat Completions endpoint using environment config."""
    api_key = os.getenv("AI_API_KEY", "").strip()
    if not api_key:
        raise RuntimeError("AI_API_KEY تنظیم نشده است.")
    base_url = os.getenv("AI_BASE_URL", "https://api.openai.com/v1").rstrip("/")
    model = os.getenv("AI_MODEL", "gpt-4o-mini")
    payload = {
        "model": model,
        "temperature": 0.2,
        "response_format": {"type": "json_object"},
        "messages": [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": build_prompt(task_description)},
        ],
    }
    request = Request(
        f"{base_url}/chat/completions",
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
        },
        method="POST",
    )
    try:
        with urlopen(request, timeout=25) as response:
            result = json.loads(response.read().decode("utf-8"))
    except (HTTPError, URLError, TimeoutError, json.JSONDecodeError) as exc:
        raise RuntimeError("ارتباط با سرویس هوش مصنوعی ناموفق بود.") from exc

    try:
        content = result["choices"][0]["message"]["content"]
        parsed = json.loads(content)
    except (KeyError, IndexError, TypeError, json.JSONDecodeError) as exc:
        raise AIOutputError("پاسخ سرویس هوش مصنوعی قابل خواندن نیست.") from exc
    return validate_output(parsed)


def generate_task_assistance(task_description: str) -> dict:
    """Use live AI when configured; otherwise return a clearly marked local demo."""
    if os.getenv("AI_API_KEY", "").strip():
        result = call_live_ai(task_description)
        return {**result, "mode": "live_ai"}
    result = demo_output(task_description)
    return {**result, "mode": "demo"}
