import pytest


class TestCli:

    def test_description_required(self, mocker):
        mocker.patch("sys.argv", ["claude-playwright"])
        from claude_playwright.cli import main
        with pytest.raises(SystemExit) as exc:
            main()
        assert exc.value.code != 0
