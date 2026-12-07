# test_cortexengine.py
"""
Tests for CortexEngine module.
"""

import unittest
from cortexengine import CortexEngine

class TestCortexEngine(unittest.TestCase):
    """Test cases for CortexEngine class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = CortexEngine()
        self.assertIsInstance(instance, CortexEngine)
        
    def test_run_method(self):
        """Test the run method."""
        instance = CortexEngine()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
