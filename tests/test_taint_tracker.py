"""Tests for taint tracking functionality."""

import unittest
from src.scanner.taint_tracker import TaintTracker


class TestTaintTracker(unittest.TestCase):
    """Test cases for taint tracker."""
    
    def setUp(self):
        self.tracker = TaintTracker()
    
    def test_initialization(self):
        """Test tracker initialization."""
        self.assertIsInstance(self.tracker.sources, set)
        self.assertIsInstance(self.tracker.sinks, set)
        self.assertIn('request.args', self.tracker.sources)
        self.assertIn('execute', self.tracker.sinks)


if __name__ == '__main__':
    unittest.main()