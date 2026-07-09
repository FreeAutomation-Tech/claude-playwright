# claude-playwright

Generate and run Playwright browser tests from natural language using Claude.

## Installation

```bash
pip install claude-playwright
pip install claude-playwright[browser]  # includes Playwright
```

## Usage

```bash
export ANTHROPIC_API_KEY="sk-ant-..."

claude-playwright "Go to google.com, search for 'python', and verify results"
```

### Dry run (just see the generated code)

```bash
claude-playwright --dry-run "Click login, fill in credentials, assert dashboard"
```

## Options

| Flag | Default | Description |
|------|---------|-------------|
| `--api-key` | `ANTHROPIC_API_KEY` env var | Anthropic API key |
| `--model` | `claude-sonnet-4-20250514` | Claude model |
| `--dry-run` | false | Print generated code without running |

## How it works

1. Claude generates Playwright Python code from your natural language description
2. The code is executed in a headless Chromium browser
3. Test results are reported as pass/fail

## Disclaimer

Provided for educational and research purposes.
---
*If you find this useful, please consider giving it a star ⭐ — it helps others discover it too!*

*Thank you for your support! 🙏*

[![Buy Me a Coffee](https://img.buymeacoffee.com/button-api/?text=Buy%20me%20a%20coffee&emoji=&slug=FreeAutomationTech&button_colour=FFDD00&font_colour=000000&font=Cookie&outline_colour=000000&coffee_colour=ffffff)](https://www.buymeacoffee.com/FreeAutomationTech)
