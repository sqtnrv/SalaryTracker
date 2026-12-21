"""Exercise the actual Streamlit inputs and rendered budget status."""
import unittest
from pathlib import Path

from streamlit.testing.v1 import AppTest


class DashboardTests(unittest.TestCase):
    def test_rent_change_updates_balance_and_warning(self):
        page = AppTest.from_file(str(Path(__file__).with_name("app.py")), default_timeout=60)
        page.run()
        self.assertFalse(page.exception)
        self.assertEqual(page.metric[2].value, "2,650 MAD")
        self.assertTrue(page.success)

        page.number_input(key="exp_Rent").set_value(4500.0).run()
        self.assertFalse(page.exception)
        self.assertEqual(page.metric[2].value, "-650 MAD")
        self.assertFalse(page.success)
        self.assertIn("650 MAD", page.error[0].value)
