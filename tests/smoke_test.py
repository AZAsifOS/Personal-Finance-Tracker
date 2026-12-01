import unittest
from app import app

class AppSmokeTest(unittest.TestCase):
    def test_homepage(self):
        with app.test_client() as client:
            response = client.get("/")
            self.assertEqual(response.status_code, 200)
            self.assertIn(b"My Finance", response.data)
    def test_health(self):
        with app.test_client() as client:
            response = client.get("/health")
            self.assertEqual(response.status_code, 200)
            self.assertEqual(response.json["phase"], 1)

if __name__ == "__main__":
    unittest.main()
