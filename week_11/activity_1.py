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

# Unit test is used to check functionality of a method or class
# if the output of the method is logically correct or not. It is 
# also best to check it worst case scenarios if the function is 
# working or not. It is important to do unit test as it helps to ensure
# code quality and this prevent bugs.