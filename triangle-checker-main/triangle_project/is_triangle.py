import unittest

def is_valid_triangle(a, b, c):
    return a + b > c and a + c > b and b + c > a

class TestTriangleValidation(unittest.TestCase):
    def test_valid_triangle(self):
        self.assertTrue(is_valid_triangle(3, 4, 5))
    
    def test_invalid_triangle(self):
        self.assertFalse(is_valid_triangle(1, 1, 3))
    
    def test_zero_or_negative_sides(self):
        self.assertFalse(is_valid_triangle(0, 4, 5))
        self.assertFalse(is_valid_triangle(-1, 4, 5))

if __name__ == "__main__":
    unittest.main()
