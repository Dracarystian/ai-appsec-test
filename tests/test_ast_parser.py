"""Tests for AST parser functionality."""

import unittest
from pathlib import Path
from src.scanner.ast_parser import ASTParser


class TestASTParser(unittest.TestCase):
    """Test cases for AST parser."""
    
    def setUp(self):
        self.parser = ASTParser()
        self.sample_file = Path(__file__).parent.parent / 'sample' / 'vulnerable_app' / 'app.py'
    
    def test_parse_file(self):
        """Test parsing a Python file."""
        tree = self.parser.parse_file(self.sample_file)
        self.assertIsNotNone(tree)
    
    def test_extract_functions(self):
        """Test extracting function definitions."""
        tree = self.parser.parse_file(self.sample_file)
        functions = self.parser.extract_functions(tree)
        
        function_names = [f['name'] for f in functions]
        self.assertIn('search_users', function_names)
        self.assertIn('fetch_url', function_names)


if __name__ == '__main__':
    unittest.main()