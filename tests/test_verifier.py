"""Tests for vulnerability verifier."""

import unittest
from unittest.mock import Mock, patch
from pathlib import Path
from src.validator.verifier import VulnerabilityVerifier


class TestVulnerabilityVerifier(unittest.TestCase):
    """Test cases for vulnerability verifier."""
    
    def setUp(self):
        self.verifier = VulnerabilityVerifier()
        self.sample_finding = {
            'id': 'TEST_001',
            'type': 'sql_injection',
            'file': 'vulnerable_app/app.py',
            'line': 16,
            'description': 'Test SQL injection'
        }
    
    @patch('src.validator.verifier.LLMClient')
    def test_verify_finding(self, mock_llm):
        """Test single finding verification."""
        # Mock AI response
        mock_llm.return_value.analyze_vulnerability.return_value = {
            'content': '{"is_vulnerable": true, "confidence": 0.9, "reasoning": "Test", "severity_score": 8}'
        }
        
        source_path = Path(__file__).parent.parent / 'sample'
        result = self.verifier.verify_finding(self.sample_finding, source_path)
        
        self.assertEqual(result['finding_id'], 'TEST_001')
        self.assertEqual(result['verification_status'], 'completed')


if __name__ == '__main__':
    unittest.main()