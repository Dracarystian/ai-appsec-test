"""Main vulnerability verification logic."""

import json
from typing import Dict, Any, List
from pathlib import Path
from scanner.code_extractor import CodeExtractor
from validator.llm_client import LLMClient
from validator.prompt_builder import PromptBuilder


class VulnerabilityVerifier:
    """Main class for AI-powered vulnerability verification."""
    
    def __init__(self, ai_provider: str = "openai"):
        self.code_extractor = CodeExtractor()
        self.llm_client = LLMClient(ai_provider)
        self.prompt_builder = PromptBuilder()
    
    def verify_finding(self, finding: Dict[str, Any], source_path: Path) -> Dict[str, Any]:
        """Verify a single vulnerability finding."""
        
        # Extract code context
        file_path = source_path / finding.get('file', '')
        line_number = finding.get('line', 1)
        
        code_context = self.code_extractor.extract_context(file_path, line_number)
        
        # Build verification prompt with project context
        prompt = self.prompt_builder.build_verification_prompt(finding, code_context, source_path)
        
        # Get AI analysis
        ai_response = self.llm_client.analyze_vulnerability(prompt)
        
        if 'error' in ai_response:
            return {
                'finding_id': finding.get('id', 'unknown'),
                'verification_status': 'error',
                'error': ai_response['error']
            }
        
        # Parse AI response
        try:
            content = ai_response['content'].strip()
            # Try to extract JSON from response if it contains extra text
            if content.startswith('```json'):
                content = content.split('```json')[1].split('```')[0].strip()
            elif content.startswith('```'):
                content = content.split('```')[1].split('```')[0].strip()
            
            analysis = json.loads(content)
            return {
                'finding_id': finding.get('id', 'unknown'),
                'original_finding': finding,
                'verification_status': 'completed',
                'is_vulnerable': analysis.get('is_vulnerable', False),
                'confidence': analysis.get('confidence', 0.0),
                'reasoning': analysis.get('reasoning', ''),
                'severity_score': analysis.get('severity_score', 1),
                'exploitability': analysis.get('exploitability', 'low'),
                'impact': analysis.get('impact', 'low'),
                'code_context': code_context
            }
        except (json.JSONDecodeError, IndexError, KeyError) as e:
            return {
                'finding_id': finding.get('id', 'unknown'),
                'verification_status': 'error',
                'error': f'Failed to parse AI response as JSON: {str(e)}. Response: {ai_response["content"][:200]}...'
            }
    
    def verify_findings(self, findings: List[Dict[str, Any]], 
                       source_path: Path) -> List[Dict[str, Any]]:
        """Verify multiple vulnerability findings."""
        results = []
        
        for finding in findings:
            result = self.verify_finding(finding, source_path)
            results.append(result)
        
        return results