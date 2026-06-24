import argparse
import sys

from claude_playwright.llm import ClaudeClient, ClaudeAPIError
from claude_playwright.runner import PlaywrightRunner


def main():
    parser = argparse.ArgumentParser(
        description="Generate and run Playwright tests from natural language"
    )
    parser.add_argument(
        "description",
        help="Natural language description of the browser test",
    )
    parser.add_argument(
        "--api-key",
        help="Anthropic API key (or set ANTHROPIC_API_KEY env var)",
    )
    parser.add_argument(
        "--model",
        default="claude-sonnet-4-20250514",
        help="Claude model to use",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Print generated code without running",
    )

    args = parser.parse_args()

    try:
        claude = ClaudeClient(api_key=args.api_key, model=args.model)
        code = claude.generate_test(args.description)
    except (ClaudeAPIError, ValueError) as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)

    if args.dry_run:
        print(code)
        return

    runner = PlaywrightRunner()
    if not runner.available:
        print(
            "Playwright not installed. Install with: "
            "pip install claude-playwright[browser]",
            file=sys.stderr,
        )
        sys.exit(1)

    success, message = runner.run_code(code)
    if success:
        print("Test passed")
    else:
        print(f"Test failed: {message}", file=sys.stderr)
        print("\nGenerated code:")
        print(code)
        sys.exit(1)


if __name__ == "__main__":
    main()
