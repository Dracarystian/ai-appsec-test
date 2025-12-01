"""Severity scoring and prioritization system."""

from typing import Dict, Any
from enum import Enum


class SeverityLevel(Enum):
    CRITICAL = "critical"
    HIGH = "high"
    MEDIUM = "medium"
    LOW = "low"
    INFO = "info"


class SeverityScorer:
    """Calculates and prioritizes vulnerability severity."""
    
    def calculate_severity(self, verification_result: Dict[str, Any]) -> Dict[str, Any]:
        """Calculate final severity based on AI analysis and context."""
        
        if not verification_result.get('is_vulnerable', False):
            return {
                'severity_level': SeverityLevel.INFO.value,
                'priority_score': 0,
                'rationale': 'Not a real vulnerability'
            }
        
        # Base severity from AI
        ai_severity = verification_result.get('severity_score', 1)
        exploitability = verification_result.get('exploitability', 'low')
        impact = verification_result.get('impact', 'low')
        confidence = verification_result.get('confidence', 0.0)
        
        # Calculate weighted score
        priority_score = self._calculate_priority_score(
            ai_severity, exploitability, impact, confidence
        )
        
        # Map to severity level
        severity_level = self._map_to_severity_level(priority_score)
        
        return {
            'severity_level': severity_level.value,
            'priority_score': priority_score,
            'rationale': self._generate_rationale(ai_severity, exploitability, impact, confidence)
        }
    
    def _calculate_priority_score(self, ai_severity: int, exploitability: str, 
                                impact: str, confidence: float) -> float:
        """Calculate numerical priority score."""
        
        # Weight factors
        exploit_weights = {'low': 0.3, 'medium': 0.6, 'high': 1.0}
        impact_weights = {'low': 0.25, 'medium': 0.5, 'high': 0.75, 'critical': 1.0}
        
        exploit_factor = exploit_weights.get(exploitability, 0.3)
        impact_factor = impact_weights.get(impact, 0.25)
        
        # Normalize AI severity (1-10 to 0-1)
        severity_factor = ai_severity / 10.0
        
        # Calculate weighted score
        score = (severity_factor * 0.4 + exploit_factor * 0.3 + 
                impact_factor * 0.3) * confidence
        
        return round(score * 100, 1)  # Scale to 0-100
    
    def _map_to_severity_level(self, priority_score: float) -> SeverityLevel:
        """Map priority score to severity level."""
        if priority_score >= 80:
            return SeverityLevel.CRITICAL
        elif priority_score >= 60:
            return SeverityLevel.HIGH
        elif priority_score >= 30:
            return SeverityLevel.MEDIUM
        elif priority_score >= 10:
            return SeverityLevel.LOW
        else:
            return SeverityLevel.INFO
    
    def _generate_rationale(self, ai_severity: int, exploitability: str, 
                          impact: str, confidence: float) -> str:
        """Generate human-readable rationale for severity assessment."""
        return (f"AI Severity: {ai_severity}/10, Exploitability: {exploitability}, "
                f"Impact: {impact}, Confidence: {confidence:.2f}")
    
    def prioritize_findings(self, verification_results: list) -> list:
        """Sort findings by priority score (highest first)."""
        return sorted(verification_results, 
                     key=lambda x: x.get('severity', {}).get('priority_score', 0), 
                     reverse=True)