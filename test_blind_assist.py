#!/usr/bin/env python3
"""
Test suite for Blind-Assist functionality.
"""

import unittest
import sys
import os

# Add parent directory to path to import blind_assist
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

try:
    from blind_assist import BlindAssist
except ImportError:
    print("Warning: Cannot import blind_assist module. Tests will be skipped.")
    BlindAssist = None


class TestBlindAssist(unittest.TestCase):
    """Test cases for BlindAssist class."""
    
    def setUp(self):
        """Set up test fixtures."""
        if BlindAssist is None:
            self.skipTest("BlindAssist module not available")
        self.assistant = BlindAssist()
    
    def test_initialization(self):
        """Test that BlindAssist initializes correctly."""
        self.assertIsNotNone(self.assistant)
        self.assertIsNotNone(self.assistant.engine)
    
    def test_custom_rate(self):
        """Test initialization with custom speech rate."""
        custom_assistant = BlindAssist(rate=200)
        self.assertIsNotNone(custom_assistant)
    
    def test_custom_volume(self):
        """Test initialization with custom volume."""
        custom_assistant = BlindAssist(volume=0.5)
        self.assertIsNotNone(custom_assistant)
    
    def test_speak_empty_text(self):
        """Test speaking empty text."""
        # Should handle empty text gracefully
        self.assistant.speak("")
    
    def test_speak_normal_text(self):
        """Test speaking normal text."""
        # This test just ensures no exceptions are raised
        self.assistant.speak("Hello, this is a test.")
    
    def test_read_nonexistent_file(self):
        """Test reading a file that doesn't exist."""
        # Should handle missing file gracefully
        self.assistant.read_file("nonexistent_file.txt")


if __name__ == '__main__':
    unittest.main()
