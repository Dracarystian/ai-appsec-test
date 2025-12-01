# Prompt Engineering Strategy

## Prompt Structure

### 1. Context Setting
- Establish the AI as a security expert
- Define the specific vulnerability type being analyzed
- Set clear expectations for analysis depth

### 2. Information Provision
- **Vulnerability Report**: Type, file, line, description from SAST tool
- **Code Context**: Surrounding code with line numbers
- **Security Knowledge**: Relevant CWE/OWASP patterns

### 3. Analysis Requirements
Clear instructions for the AI to:
1. Determine TRUE POSITIVE vs FALSE POSITIVE
2. Provide detailed reasoning with code references
3. Identify specific vulnerability patterns
4. Assess exploitability and impact
5. Assign severity score (1-10)

### 4. Output Format
Structured JSON response with:
- `is_vulnerable`: boolean
- `confidence`: float (0-1)
- `reasoning`: detailed explanation
- `severity_score`: int (1-10)
- `exploitability`: low|medium|high
- `impact`: low|medium|high|critical

## Vulnerability-Specific Prompts

### SQL Injection
- Focus on query construction methods
- Identify parameterization vs concatenation
- Check for input sanitization

### SSRF (Server-Side Request Forgery)
- Analyze URL validation mechanisms
- Check for whitelisting/blacklisting
- Identify internal network access risks

### Command Injection
- Examine command construction
- Look for shell escaping mechanisms
- Identify dangerous functions (os.system, subprocess with shell=True)

## Prompt Optimization

### Best Practices
1. **Specificity**: Include exact code snippets and line numbers
2. **Context**: Provide sufficient surrounding code for understanding
3. **Examples**: Reference known vulnerability patterns
4. **Constraints**: Set clear boundaries for analysis scope

### Validation Techniques
- Request structured JSON output
- Include confidence scoring
- Require specific code references in reasoning
- Ask for exploitability assessment