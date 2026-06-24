import json
import os
import urllib.error

import pytest

from claude_playwright.llm import ClaudeClient, ClaudeAPIError, SYSTEM_PROMPT


class FakeResponse:

    def __init__(self, data, code=200):
        self.data = json.dumps(data).encode("utf-8")
        self.code = code

    def read(self):
        return self.data

    def __enter__(self):
        return self

    def __exit__(self, *args):
        pass


class TestClaudeClient:

    def test_init_without_key(self):
        if "ANTHROPIC_API_KEY" in os.environ:
            del os.environ["ANTHROPIC_API_KEY"]
        with pytest.raises(ValueError, match="API key"):
            ClaudeClient(api_key="")

    def test_init_with_key(self):
        client = ClaudeClient(api_key="sk-test")
        assert client.api_key == "sk-test"

    def test_generate_test(self, mocker):
        client = ClaudeClient(api_key="sk-test")
        expected_code = (
            "from playwright.sync_api import sync_playwright\n"
            "def run_test(browser):\n"
            "    page = browser.new_page()\n"
            "    page.goto('https://example.com')\n"
        )
        response_data = {
            "content": [{"type": "text", "text": expected_code}],
        }

        def fake_urlopen(*args, **kwargs):
            return FakeResponse(response_data)

        mocker.patch(
            "claude_playwright.llm.urllib.request.urlopen",
            side_effect=fake_urlopen,
        )

        result = client.generate_test("go to example.com")
        assert "run_test" in result

    def test_api_error(self, mocker):
        client = ClaudeClient(api_key="sk-test")

        mocker.patch(
            "claude_playwright.llm.urllib.request.urlopen",
            side_effect=urllib.error.URLError("refused"),
        )

        with pytest.raises(ClaudeAPIError):
            client.generate_test("test")

    def test_system_prompt_available(self):
        assert isinstance(SYSTEM_PROMPT, str)
        assert len(SYSTEM_PROMPT) > 50
