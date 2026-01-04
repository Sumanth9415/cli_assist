from setuptools import setup, find_packages

setup(
    name="ai-cli",
    version="1.0",
    packages=find_packages(),
    entry_points={
        "console_scripts": [
            "ai-cli=ai_cli.main:main"
        ]
    },
)
