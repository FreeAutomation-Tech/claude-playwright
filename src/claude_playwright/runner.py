class PlaywrightRunner:

    def __init__(self):
        self._playwright = None

    def run_code(self, code):
        try:
            from playwright.sync_api import sync_playwright
        except ImportError:
            raise ImportError(
                "Playwright is not installed. "
                "Run: pip install claude-playwright[browser]"
            )

        namespace = {"sync_playwright": sync_playwright}
        try:
            exec(code, namespace)
        except Exception as e:
            return False, str(e)

        run_test = namespace.get("run_test")
        if not run_test:
            return False, "Generated code must define run_test(browser)"

        with sync_playwright() as p:
            browser = p.chromium.launch(headless=True)
            try:
                run_test(browser)
                return True, "Test passed"
            except Exception as e:
                return False, str(e)
            finally:
                browser.close()

    @property
    def available(self):
        try:
            import playwright  # noqa: F401
            return True
        except ImportError:
            return False
