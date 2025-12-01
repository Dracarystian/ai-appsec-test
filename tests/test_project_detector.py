"""Tests for project type detection."""

import unittest
from pathlib import Path
from src.scanner.project_detector import ProjectDetector, ProjectType


class TestProjectDetector(unittest.TestCase):
    """Test cases for project detector."""
    
    def setUp(self):
        self.detector = ProjectDetector()
        self.sample_path = Path(__file__).parent.parent / 'sample'
    
    def test_detect_python_backend(self):
        """Test detection of Python backend project."""
        # Our sample app is a Python Flask application
        project_type = self.detector.detect_project_type(self.sample_path)
        self.assertEqual(project_type, ProjectType.BACKEND_PYTHON)
    
    def test_detection_patterns(self):
        """Test detection pattern structure."""
        patterns = self.detector.DETECTION_PATTERNS
        
        # Verify all project types have required pattern keys
        for project_type, pattern in patterns.items():
            self.assertIn('files', pattern)
            self.assertIn('directories', pattern)
            self.assertIn('extensions', pattern)
            self.assertIn('keywords', pattern)


if __name__ == '__main__':
    unittest.main()