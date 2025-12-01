"""End-to-end integration tests."""

import unittest
from pathlib import Path
from unittest.mock import patch
from src.utils.file_utils import load_json_file


class TestEndToEnd(unittest.TestCase):
    """End-to-end test cases."""
    
    def setUp(self):
        self.project_root = Path(__file__).parent.parent
        self.sample_path = self.project_root / 'sample'
        self.findings_file = self.sample_path / 'findings.json'
    
    def test_load_sample_findings(self):
        """Test loading sample findings file."""
        findings = load_json_file(self.findings_file)
        self.assertIsInstance(findings, list)
        self.assertGreater(len(findings), 0)
        
        # Check first finding structure
        first_finding = findings[0]
        required_fields = ['id', 'type', 'file', 'line', 'description']
        for field in required_fields:
            self.assertIn(field, first_finding)
    
    def test_sample_app_structure(self):
        """Test sample vulnerable app structure."""
        app_path = self.sample_path / 'vulnerable_app'
        
        required_files = ['app.py', 'database.py', 'api.py', 'utils.py']
        for filename in required_files:
            file_path = app_path / filename
            self.assertTrue(file_path.exists(), f"Missing file: {filename}")


if __name__ == '__main__':
    unittest.main()