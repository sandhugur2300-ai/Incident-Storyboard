import unittest
from main import inspect
class Tests(unittest.TestCase):
 def test_signals(self):self.assertIn('urgency',inspect('Act now!')['signals'])
 def test_benign(self):self.assertEqual(inspect('hello friend')['heuristic_score'],0)
if __name__=='__main__':unittest.main()
