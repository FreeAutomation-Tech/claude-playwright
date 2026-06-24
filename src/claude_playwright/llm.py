import json
import os
import urllib.request
import urllib.error


ANTHROPIC_API_URL = "https://api.anthropic.com/v1/messages"
DEFAULT_MODEL = "claude-sonnet-4-20250514"
DEFAULT_MAX_TOKENS = 4096

SYSTEM_PROMPT = (
    "You are a browser test automation expert. "
    "Given a natural language description of a browser test, "
    "generate Playwright Python code that implements it. "
    "Return ONLY the Python code, no explanations. "
    "Use the synchronous Playwright API. "
    "Start with: from playwright.sync_api import sync_playwright\n"
    "Wrap everything in a function called run_test(browser) "
    "that takes a browser instance. "
    "Use expect() for assertions. "
    "Include proper waits and error handling."
)


class ClaudeAPIError(Exception):
    pass


class ClaudeClient:

    def __init__(self, api_key=None, model=DEFAULT_MODEL,
                 max_tokens=DEFAULT_MAX_TOKENS):
        self.api_key = api_key or os.environ.get("ANTHROPIC_API_KEY", "")
        if not self.api_key:
            raise ValueError(
                "Anthropic API key required. Set ANTHROPIC_API_KEY "
                "env var or pass --api-key"
            )
        self.model = model
        self.max_tokens = max_tokens

    def generate_test(self, description):
        payload = {
            "model": self.model,
            "max_tokens": self.max_tokens,
            "system": SYSTEM_PROMPT,
            "messages": [
                {"role": "user", "content": description},
            ],
        }
        data = json.dumps(payload).encode("utf-8")
        req = urllib.request.Request(
            ANTHROPIC_API_URL,
            data=data,
            headers={
                "x-api-key": self.api_key,
                "anthropic-version": "2023-06-01",
                "content-type": "application/json",
            },
        )
        try:
            resp = urllib.request.urlopen(req)
            body = resp.read().decode("utf-8")
            result = json.loads(body)
            blocks = result.get("content", [])
            texts = [
                b["text"] for b in blocks if b.get("type") == "text"
            ]
            return "\n".join(texts)
        except urllib.error.HTTPError as e:
            body = e.read().decode("utf-8", errors="replace")
            raise ClaudeAPIError(
                f"Anthropic API error {e.code}: {body}"
            ) from e
        except urllib.error.URLError as e:
            raise ClaudeAPIError(f"Request failed: {e.reason}") from e
