"""HTML report generation."""

from datetime import datetime
from pathlib import Path
from typing import List, Dict, Any
from jinja2 import Template


class HTMLReporter:
    """Generates HTML format vulnerability reports."""
    
    def generate_report(self, verification_results: List[Dict[str, Any]], 
                       output_path: Path) -> None:
        """Generate HTML report from verification results."""
        
        template_path = Path(__file__).parent / 'templates' / 'report_template.html'
        
        with open(template_path, 'r', encoding='utf-8') as f:
            template = Template(f.read())
        
        report_data = {
            'generated_at': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            'summary': self._generate_summary(verification_results),
            'findings': verification_results
        }
        
        html_content = template.render(**report_data)
        
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(html_content)
    
    def _generate_summary(self, results: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Generate summary statistics for HTML report."""
        total = len(results)
        vulnerable = sum(1 for r in results if r.get('is_vulnerable', False))
        
        return {
            'total_findings': total,
            'true_positives': vulnerable,
            'false_positives': total - vulnerable,
            'accuracy_rate': round(vulnerable / total * 100, 1) if total > 0 else 0
        }