import platform
import unittest
from datetime import datetime
from unittest.mock import patch

from main import get_system_info


class TestGetSystemInfo(unittest.TestCase):
    def test_returns_dict_with_expected_keys(self):
        info = get_system_info()
        self.assertIsInstance(info, dict)
        self.assertEqual(
            set(info.keys()), {"date", "time", "platform", "platform_details"}
        )

    def test_date_format(self):
        info = get_system_info()
        # Raises ValueError if the format is wrong
        datetime.strptime(info["date"], "%Y-%m-%d")

    def test_time_format(self):
        info = get_system_info()
        datetime.strptime(info["time"], "%H:%M:%S")

    def test_platform_matches_system(self):
        info = get_system_info()
        self.assertEqual(info["platform"], platform.system())
        self.assertEqual(info["platform_details"], platform.platform())

    def test_values_are_non_empty_strings(self):
        info = get_system_info()
        for key, value in info.items():
            with self.subTest(key=key):
                self.assertIsInstance(value, str)
                self.assertTrue(value)

    def test_uses_current_datetime(self):
        fixed = datetime(2026, 12, 12, 16, 50, 16)
        with patch("main.datetime") as mock_datetime:
            mock_datetime.now.return_value = fixed
            info = get_system_info()
        self.assertEqual(info["date"], "2026-12-12")
        self.assertEqual(info["time"], "16:50:16")

    def test_uses_mocked_platform(self):
        with patch("main.platform.system", return_value="TestOS"), patch(
            "main.platform.platform", return_value="TestOS-1.0-test"
        ):
            info = get_system_info()
        self.assertEqual(info["platform"], "TestOS")
        self.assertEqual(info["platform_details"], "TestOS-1.0-test")


if __name__ == "__main__":
    unittest.main()
