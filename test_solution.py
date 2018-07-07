import unittest

from solution import reachable


class ExampleTests(unittest.TestCase):
    def test_case_1(self):
        self.assertTrue(reachable([2, 0, 1, 0]))

    def test_case_2(self):
        self.assertFalse(reachable([1, 0, 3]))
        self.assertTrue(reachable([0]))


if __name__ == "__main__":
    unittest.main()
