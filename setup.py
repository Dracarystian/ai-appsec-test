#!/usr/bin/env python3
"""Setup script for AI AppSec Triage."""

from setuptools import setup, find_packages

setup(
    name="ai-appsec-triage",
    version="0.1.0",
    description="AI-assisted automated validation service for SAST vulnerability findings",
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    entry_points={
        "console_scripts": [
            "ai-appsec-triage=cli.main:main",
        ],
    },
    install_requires=[
        "click>=8.0.0",
        "openai>=1.0.0",
        "anthropic>=0.7.0",
        "google-generativeai>=0.3.0",
        "python-dotenv>=1.0.0",
    ],
    python_requires=">=3.8",
)