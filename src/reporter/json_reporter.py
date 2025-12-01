"""JSON report generation."""

import json
from datetime import datetime
from pathlib import Path
from typing import List, Dict, Any


class JSONReporter:
    """Generates JSON format vulnerability reports."""
    
    def generate_report(self, verification_results: List[Dict[str, Any]], 
                       output_path: Path) -> None:
        """Generate JSON report from verification results."""
        
        report = {
            'metadata': {
                'generated_at': datetime.now().isoformat(),
                'tool': 'ai-appsec-triage',
                'version': '0.1.0',
                'total_findings': len(verification_results)
            },
            'summary': self._generate_summary(verification_results),
            'findings': verification_results
        }
        
        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(report, f, indent=2, ensure_ascii=False)
    
    def _generate_summary(self, results: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Generate summary statistics."""
        total = len(results)
        vulnerable = sum(1 for r in results if r.get('is_vulnerable', False))
        false_positives = total - vulnerable
        
        severity_counts = {}
        for result in results:
            severity = result.get('severity', {}).get('severity_level', 'unknown')
            severity_counts[severity] = severity_counts.get(severity, 0) + 1
        
        return {
            'total_findings': total,
            'true_positives': vulnerable,
            'false_positives': false_positives,
            'false_positive_rate': round(false_positives / total * 100, 1) if total > 0 else 0,
            'severity_distribution': severity_counts
        }