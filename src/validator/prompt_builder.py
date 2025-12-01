"""Structured prompt building for vulnerability analysis."""

from typing import Dict, Any
from pathlib import Path
from scanner.vulnerability_patterns import VulnerabilityType
from scanner.project_detector import ProjectDetector, ProjectType


class PromptBuilder:
    """Builds structured prompts for AI vulnerability analysis."""
    
    def __init__(self):
        self.project_detector = ProjectDetector()
        self.prompts_path = Path(__file__).parent.parent.parent / 'prompts'
    
    def build_verification_prompt(self, finding: Dict[str, Any], 
                                code_context: Dict[str, Any],
                                source_path: Path) -> str:
        """Build a project-aware prompt for vulnerability verification."""
        
        # Detect project type
        project_type = self.project_detector.detect_project_type(source_path)
        
        # Load base prompt template
        base_prompt = self._load_prompt_template('base_prompt.txt')
        
        # Load project-specific context
        project_context = self._load_project_context(project_type)
        
        # Format prompt with all context
        vuln_type = finding.get('type', 'unknown')
        file_path = finding.get('file', 'unknown')
        line_number = finding.get('line', 0)
        description = finding.get('description', '')
        
        formatted_prompt = base_prompt.format(
            vuln_type=vuln_type,
            project_type=project_type.value,
            file_path=file_path,
            line_number=line_number,
            description=description,
            code_context=self._format_code_context(code_context),
            project_specific_context=project_context
        )
        
        return formatted_prompt
    
    def _load_prompt_template(self, template_name: str) -> str:
        """Load prompt template from file."""
        template_path = self.prompts_path / template_name
        try:
            return template_path.read_text(encoding='utf-8')
        except FileNotFoundError:
            return self._get_fallback_prompt()
    
    def _load_project_context(self, project_type: ProjectType) -> str:
        """Load project-specific context."""
        context_file_map = {
            ProjectType.BACKEND_PYTHON: 'backend_python.txt',
            ProjectType.BACKEND_JAVA: 'backend_java.txt',
            ProjectType.FRONTEND_REACT: 'frontend_react.txt',
            ProjectType.MOBILE_ANDROID: 'mobile_android.txt'
        }
        
        context_file = context_file_map.get(project_type)
        if not context_file:
            return "GENERAL PROJECT CONTEXT: No specific project type detected."
        
        context_path = self.prompts_path / context_file
        try:
            return context_path.read_text(encoding='utf-8')
        except FileNotFoundError:
            return f"PROJECT CONTEXT: {project_type.value} project detected but no specific context available."
    
    def _get_fallback_prompt(self) -> str:
        """Fallback prompt if template files are not available."""
        return """
You are a security expert analyzing a potential {vuln_type} vulnerability in a {project_type} application.

VULNERABILITY REPORT:
- Type: {vuln_type}
- File: {file_path}
- Line: {line_number}
- Description: {description}

CODE CONTEXT:
{code_context}

{project_specific_context}

ANALYSIS REQUIREMENTS:
1. Determine if this is a TRUE POSITIVE or FALSE POSITIVE
2. Explain your reasoning with specific code references
3. Identify the vulnerability pattern (if present)
4. Assess the exploitability and impact
5. Provide a severity score (1-10)

Please respond in JSON format:
{{
    "is_vulnerable": boolean,
    "confidence": float (0-1),
    "reasoning": "detailed explanation",
    "severity_score": int (1-10),
    "exploitability": "low|medium|high",
    "impact": "low|medium|high|critical"
}}
"""
    
    def _format_code_context(self, context: Dict[str, Any]) -> str:
        """Format code context for the prompt."""
        if 'error' in context:
            return f"Error extracting context: {context['error']}"
        
        formatted = f"File: {context['file_path']}\n"
        formatted += f"Target Line: {context['target_line']}\n\n"
        
        # Add line numbers and code
        for i, line in enumerate(context['context']['before']):
            line_num = context['line_numbers'][i]
            formatted += f"{line_num:4d}: {line.rstrip()}\n"
        
        # Highlight target line
        target_line_num = context['target_line']
        target_line = context['context']['target']
        formatted += f">>> {target_line_num:4d}: {target_line.rstrip()} <<<\n"
        
        # Add after lines
        after_start = len(context['context']['before']) + 1
        for i, line in enumerate(context['context']['after']):
            line_num = context['line_numbers'][after_start + i]
            formatted += f"{line_num:4d}: {line.rstrip()}\n"
        
        return formatted