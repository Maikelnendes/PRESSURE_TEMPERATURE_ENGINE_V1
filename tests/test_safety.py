import unittest
from core.safety_engine import check_upper_limit

class SafetyTests(unittest.TestCase):
    def test_normal(self):
        self.assertEqual(check_upper_limit("P", 70, 100).status, "NORMAL")
    def test_warning(self):
        self.assertEqual(check_upper_limit("P", 95, 100).status, "WARNING")
    def test_exceeded(self):
        self.assertEqual(check_upper_limit("P", 101, 100).status, "EXCEEDED")

if __name__ == "__main__":
    unittest.main()
