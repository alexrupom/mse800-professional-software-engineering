import unittest

#simple add operation method
def add(x, y):
    return x + y

# method to run the unit test
class TestMathOperations(unittest.TestCase):
    def test_add(self):
        # this assert checks if method is working properly with give params
        self.assertEqual(add(2, 3), 5)
        self.assertEqual(add(-1, 1), 0)

if __name__ == '__main__':
    unittest.main()