# test_autogroth.py
"""
Tests for AutoGroth module.
"""

import unittest
from autogroth import AutoGroth

class TestAutoGroth(unittest.TestCase):
    """Test cases for AutoGroth class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = AutoGroth()
        self.assertIsInstance(instance, AutoGroth)
        
    def test_run_method(self):
        """Test the run method."""
        instance = AutoGroth()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
