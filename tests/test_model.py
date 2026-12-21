"""Tests for model detection helpers."""

import unittest
from types import SimpleNamespace

from goodwe.model import is_3_mppt, is_4_mppt


class TestModel(unittest.TestCase):
    """Test MPPT model detection."""

    def test_is_3_mppt_by_model_name(self):
        """3-MPPT model is detected from model_name even if serial does not match."""
        inverter = SimpleNamespace(
            serial_number="9012KEUB000W0000", model_name="GW10K-ET20"
        )
        self.assertTrue(is_3_mppt(inverter))
        self.assertFalse(is_4_mppt(inverter))

    def test_is_3_mppt_by_serial_number(self):
        """3-MPPT model is detected from serial_number."""
        inverter = SimpleNamespace(serial_number="9010KMSU000W0000", model_name=None)
        self.assertTrue(is_3_mppt(inverter))

    def test_is_not_3_mppt(self):
        """Non-3-MPPT model is not detected as 3-MPPT."""
        inverter = SimpleNamespace(
            serial_number="9010KETU000W0000", model_name="GW10K-ET"
        )
        self.assertFalse(is_3_mppt(inverter))


if __name__ == "__main__":
    unittest.main()
