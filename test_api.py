
import unittest

from settings_engine import generate_settings
from device_database import get_device, get_brands, get_models


class GamingSettingsTests(unittest.TestCase):

    def test_pubg_settings(self):
        result = generate_settings(
            "PUBG Mobile",
            "Galaxy A55",
            "Samsung"
        )

        self.assertEqual(result["game"], "PUBG Mobile")
        self.assertEqual(result["brand"], "Samsung")
        self.assertIn("near", result["sensitivity"])
        self.assertIn("medium", result["sensitivity"])
        self.assertIn("far", result["sensitivity"])
        self.assertIn("dpi", result)

    def test_free_fire_settings(self):
        result = generate_settings(
            "Free Fire",
            "POCO X6 Pro",
            "Xiaomi"
        )

        self.assertEqual(result["game"], "Free Fire")
        self.assertIn("dpi", result)

    def test_device_database(self):
        device = get_device("Samsung", "Galaxy A55")

        self.assertIsNotNone(device)
        self.assertEqual(device["screen_hz"], 120)

    def test_brands_exist(self):
        brands = get_brands()

        self.assertIn("Samsung", brands)
        self.assertIn("Xiaomi", brands)

    def test_models_exist(self):
        models = get_models("Samsung")

        self.assertIn("Galaxy A55", models)

    def test_invalid_game(self):
        with self.assertRaises(ValueError):
            generate_settings(
                "Unknown Game",
                "Galaxy A55",
                "Samsung"
            )

    def test_missing_phone(self):
        with self.assertRaises(ValueError):
            generate_settings(
                "PUBG Mobile",
                "",
                "Samsung"
            )


if __name__ == "__main__":
    unittest.main()
