import unittest
from app import response_for

class StoreTests(unittest.TestCase):
    def test_health(self):
        code, body = response_for("/health")
        self.assertEqual(code, 200)
        self.assertEqual(body["status"], "broken")

    def test_store(self):
        code, body = response_for("/")
        self.assertEqual(code, 200)
        self.assertEqual(body["service"], "Student Store")

    def test_missing(self):
        code, _ = response_for("/missing")
        self.assertEqual(code, 404)

if __name__ == "__main__":
    unittest.main()
