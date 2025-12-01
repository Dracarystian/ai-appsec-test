# Architecture Overview

## System Components

### 1. CLI Module (`src/cli/`)
- **main.py**: Entry point for command-line interface
- Handles user input and orchestrates the validation process
- Supports multiple output formats (JSON, HTML)

### 2. Scanner Module (`src/scanner/`)
- **ast_parser.py**: Python AST parsing for code analysis
- **taint_tracker.py**: Data flow and taint propagation tracking
- **code_extractor.py**: Context extraction around vulnerabilities
- **vulnerability_patterns.py**: Known vulnerability pattern definitions
- **project_detector.py**: Automatic project type detection (Python/Java/React/Android)

### 3. Validator Module (`src/validator/`)
- **llm_client.py**: Interface to AI services (OpenAI, Anthropic)
- **prompt_builder.py**: Structured prompt construction for AI analysis
- **verifier.py**: Main vulnerability verification logic
- **severity_scorer.py**: Severity assessment and prioritization

### 4. Reporter Module (`src/reporter/`)
- **json_reporter.py**: JSON format report generation
- **html_reporter.py**: HTML format report generation
- **templates/**: HTML templates for reports

### 5. Utils Module (`src/utils/`)
- **config.py**: Configuration management
- **logger.py**: Logging utilities
- **file_utils.py**: File handling utilities

## Data Flow

1. **Input**: SAST findings JSON + source code directory
2. **Project Detection**: Automatically identify project type and framework
3. **Context Extraction**: Extract code context around each finding
4. **Prompt Building**: Create project-aware prompts with specific security patterns
5. **AI Analysis**: Send structured prompts to LLM for verification
6. **Severity Scoring**: Calculate priority scores based on AI analysis and project context
7. **Report Generation**: Output results in requested format

## AI Integration

The system uses structured prompts that include:
- Vulnerability details from SAST tool
- Code context with line numbers
- Security knowledge (CWE/OWASP patterns)
- Specific analysis requirements

AI responses are parsed and validated to ensure consistent output format.