import unittest
from math_utils import multiply

class TestMathUtils(unittest.TestCase):
    def test_multiply(self):
        self.assertEqual(multiply(2, 3), 6)
        self.assertEqual(multiply(-1, 5), -5)
        self.assertEqual(multiply(0, 10), 0)
        self.assertEqual(multiply(2.5, 2), 5.0)

if __name__ == '__main__':
    unittest.main()
