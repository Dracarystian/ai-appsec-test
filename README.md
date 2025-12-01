# AI AppSec Triage

AI-assisted automated validation service for SAST vulnerability findings in Python web applications.

## Features

- **Project-Aware Analysis**: Automatically detects project type (Python Backend, Java Backend, React Frontend, Android Mobile)
- **Context-Specific Prompts**: Tailored AI prompts based on project type and framework
- **Multi-AI Support**: OpenAI GPT-4, Anthropic Claude, Google Gemini
- **Vulnerability Focus**: SQL Injection, SSRF, Command Injection with framework-specific patterns
- **Smart Severity Scoring**: AI-powered prioritization with project context
- **Multiple Output Formats**: JSON and HTML reports

## Installation

```bash
pip install -r requirements.txt
pip install -e .
```

## Usage

```bash
ai-appsec-triage --findings findings.json --source-path ./vulnerable_app --output report.json
```

## Architecture

- **CLI**: Command-line interface
- **Scanner**: Static code analysis and context extraction
- **Validator**: AI-powered vulnerability verification
- **Reporter**: Report generation in multiple formats