from setuptools import setup, find_packages

setup(
    name="claude-playwright",
    version="0.1.0",
    packages=find_packages("src"),
    package_dir={"": "src"},
    entry_points={
        "console_scripts": [
            "claude-playwright=claude_playwright.cli:main",
        ],
    },
    python_requires=">=3.9",
    install_requires=[],
    extras_require={
        "browser": ["playwright"],
    },
)
