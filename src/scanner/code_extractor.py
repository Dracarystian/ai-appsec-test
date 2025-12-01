"""Code context extraction for vulnerability analysis."""

from pathlib import Path
from typing import Dict, List, Optional


class CodeExtractor:
    """Extracts relevant code context around vulnerabilities."""
    
    def extract_context(self, file_path: Path, line_number: int, 
                       context_lines: int = 5) -> Dict[str, any]:
        """Extract code context around a specific line."""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                lines = f.readlines()
            
            start = max(0, line_number - context_lines - 1)
            end = min(len(lines), line_number + context_lines)
            
            return {
                'file_path': str(file_path),
                'target_line': line_number,
                'context': {
                    'before': lines[start:line_number-1],
                    'target': lines[line_number-1] if line_number <= len(lines) else '',
                    'after': lines[line_number:end]
                },
                'line_numbers': list(range(start + 1, end + 1))
            }
        except Exception as e:
            return {'error': str(e)}
    
    def extract_function_context(self, file_path: Path, line_number: int) -> Optional[Dict]:
        """Extract the entire function containing the specified line."""
        # TODO: Implement function extraction logic
        return None