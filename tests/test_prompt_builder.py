"""Tests for enhanced prompt builder."""

import unittest
from pathlib import Path
from src.validator.prompt_builder import PromptBuilder


class TestPromptBuilder(unittest.TestCase):
    """Test cases for enhanced prompt builder."""
    
    def setUp(self):
        self.builder = PromptBuilder()
        self.sample_path = Path(__file__).parent.parent / 'sample'
        self.sample_finding = {
            'id': 'TEST_001',
            'type': 'sql_injection',
            'file': 'vulnerable_app/app.py',
            'line': 16,
            'description': 'Test SQL injection'
        }
        self.sample_context = {
            'file_path': 'test.py',
            'target_line': 16,
            'context': {
                'before': ['# Previous code\n'],
                'target': 'cursor.execute(sql)\n',
                'after': ['# Following code\n']
            },
            'line_numbers': [15, 16, 17]
        }
    
    def test_build_verification_prompt(self):
        """Test building verification prompt with project context."""
        prompt = self.builder.build_verification_prompt(
            self.sample_finding, 
            self.sample_context,
            self.sample_path
        )
        
        # Check that prompt contains expected elements
        self.assertIn('sql_injection', prompt)
        self.assertIn('backend_python', prompt)
        self.assertIn('PYTHON BACKEND CONTEXT', prompt)
        self.assertIn('cursor.execute(sql)', prompt)
    
    def test_project_context_loading(self):
        """Test loading project-specific context."""
        from src.scanner.project_detector import ProjectType
        
        context = self.builder._load_project_context(ProjectType.BACKEND_PYTHON)
        self.assertIn('PYTHON BACKEND CONTEXT', context)
        self.assertIn('SQL Injection', context)
        self.assertIn('Django', context)


if __name__ == '__main__':
    unittest.main()