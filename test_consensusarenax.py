# test_consensusarenax.py
"""
Tests for ConsensusArenaX module.
"""

import unittest
from consensusarenax import ConsensusArenaX

class TestConsensusArenaX(unittest.TestCase):
    """Test cases for ConsensusArenaX class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = ConsensusArenaX()
        self.assertIsInstance(instance, ConsensusArenaX)
        
    def test_run_method(self):
        """Test the run method."""
        instance = ConsensusArenaX()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
