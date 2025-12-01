# AI AppSec Triage

AI-powered validation tool for SAST security findings. Analyzes code context to determine if vulnerabilities are real or false positives.

## Overview

SAST tools generate many false positives. This tool uses AI to validate findings by:
- Analyzing actual source code context
- Applying project-specific security patterns
- Providing confidence scores and detailed reasoning
- Supporting multiple programming languages and frameworks

## Features

- **Multi-Language Support**: Python, Java, TypeScript, React, Android
- **AI Provider**: Google Gemini (extensible to other LLMs)
- **Project Detection**: Auto-detects frameworks (Django, Spring, React, etc.)
- **Vulnerability Types**: SQL Injection, SSRF, Command Injection, XSS, XXE
- **Detailed Reports**: JSON output with confidence scores and remediation guidance

## Installation

```bash
git clone <repository-url>
cd ai-appsec-triage
pip install -r requirements.txt
pip install -e .
```

## Configuration

Create `.env` file with Gemini API key:
```bash
# Primary AI provider
GEMINI_API_KEY=your_gemini_key

# Optional: Other providers (if needed)
# OPENAI_API_KEY=your_openai_key
# ANTHROPIC_API_KEY=your_anthropic_key
```

## Usage

### Basic Command
```bash
ai-appsec-triage --findings findings.json --source-path ./src --output report.json
```

### Real-World Examples

**Python Projects:**
```bash
# Generate findings with Bandit
bandit -r . -f json -o findings.json

# Validate with AI
ai-appsec-triage --findings findings.json --source-path . --output report.json
```

**Java Projects:**
```bash
# Generate findings with Semgrep
semgrep --config=java.lang.security --json --output=findings.json src/

# Validate findings
ai-appsec-triage --findings findings.json --source-path src/ --output report.json
```

**React Projects:**
```bash
# Generate findings
semgrep --config=typescript.lang.security --json --output=findings.json src/

# Validate findings
ai-appsec-triage --findings findings.json --source-path src/ --output report.json
```

## Input Format

SAST findings JSON file:
```json
[
  {
    "id": "SQLI_001",
    "type": "sql_injection",
    "file": "models.py",
    "line": 45,
    "description": "SQL query with string concatenation",
    "severity": "high"
  }
]
```

## Output Format

Validation report:
```json
{
  "summary": {
    "total_findings": 10,
    "true_positives": 3,
    "false_positives": 7,
    "false_positive_rate": 70.0
  },
  "findings": [
    {
      "finding_id": "SQLI_001",
      "is_vulnerable": true,
      "confidence": 0.95,
      "reasoning": "Direct string concatenation allows SQL injection...",
      "severity_score": 8,
      "exploitability": "high"
    }
  ]
}
```

## Architecture

```
src/
├── cli/main.py              # Command-line interface
├── scanner/
│   ├── code_extractor.py    # Extract code context
│   └── project_detector.py  # Detect project type
├── validator/
│   ├── verifier.py          # Main verification logic
│   ├── llm_client.py        # AI provider integration
│   └── prompt_builder.py    # Context-aware prompts
├── reporter/json_reporter.py # Report generation
└── utils/config.py          # Configuration management

prompts/                     # AI prompt templates
sample/                      # Test data
```

## Supported SAST Tools

| Language | Tool | Command |
|----------|------|----------|
| Python | Bandit | `bandit -r . -f json` |
| Python | Semgrep | `semgrep --config=python.lang.security --json` |
| Java | Semgrep | `semgrep --config=java.lang.security --json` |
| TypeScript | Semgrep | `semgrep --config=typescript.lang.security --json` |

## AI Provider

**Primary**: Google Gemini (gemini-2.5-flash)
- Fast processing and cost-effective
- Excellent code understanding
- Optimized for security analysis

**Extensible**: Architecture supports additional LLM providers
- OpenAI GPT-4 (optional)
- Anthropic Claude (optional)
- Custom LLM integrations

## Testing

```bash
# Test with sample data
ai-appsec-triage --findings sample/findings.json --source-path sample --output test.json

# Test Gemini integration
python test_gemini.py
```

## Troubleshooting

**JSON parsing errors**: Tool handles AI response formatting automatically

**API key issues**: Verify key format and permissions in `.env` file

**File not found**: Ensure file paths in findings are relative to source-path

## Requirements

- Python 3.8+
- Google Gemini API key
- SAST findings in JSON format

---

**Note**: This tool validates existing SAST findings. Run a SAST scanner first to generate findings for validation.