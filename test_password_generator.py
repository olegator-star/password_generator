import unittest
import string
from password_generator import generate_password

class TestPasswordGenerator(unittest.TestCase):
    def test_length(self):
        password = generate_password(10)
        self.assertEqual(len(password), 10)

    def test_contains_digit(self):
        password = generate_password(12)
        self.assertTrue(any(c.isdigit() for c in password))

    def test_contains_upper(self):
        password = generate_password(12)
        self.assertTrue(any(c.isupper() for c in password))

    def test_contains_lower(self):
        password = generate_password(12)
        self.assertTrue(any(c.islower() for c in password))

    def test_contains_symbol(self):
        # Дополнительный тест на наличие спецсимвола
        password = generate_password(12)
        symbols = "!@#$%^&*()_+-=[]{}|;:,.<>?"
        self.assertTrue(any(c in symbols for c in password))

if __name__ == '__main__':
    unittest.main()