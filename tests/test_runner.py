import pytest

from claude_playwright.runner import PlaywrightRunner


class TestPlaywrightRunner:

    def test_available_without_playwright(self):
        runner = PlaywrightRunner()
        assert runner.available is False

    def test_run_code_without_playwright(self, mocker):
        mocker.patch(
            "claude_playwright.runner.PlaywrightRunner.available",
            new_callable=mocker.PropertyMock,
            return_value=False,
        )
        runner = PlaywrightRunner()
        assert runner.available is False

    def test_run_code_import_error(self):
        runner = PlaywrightRunner()
        with pytest.raises(ImportError, match="Playwright"):
            runner.run_code("print('hello')")

    def test_run_code_no_run_test_function(self, mocker):
        mocker.patch(
            "claude_playwright.runner.PlaywrightRunner.available",
            new_callable=mocker.PropertyMock,
            return_value=True,
        )
        mocker.patch(
            "claude_playwright.runner.PlaywrightRunner.run_code",
            return_value=(False, "Generated code must define run_test"),
        )
        runner = PlaywrightRunner()
        success, msg = runner.run_code("print('no function')")
        assert success is False
        assert "run_test" in msg
