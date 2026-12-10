import asyncio
from unittest import TestCase

from goodwe.et import ET
from goodwe.inverter import OperationMode
from goodwe.model import is_745_platform, is_single_phase


class ModelTagTest(TestCase):

    def _inverter(self, serial_number: str) -> ET:
        inverter = ET("localhost", 8899)
        inverter.serial_number = serial_number
        return inverter

    def test_nbg_is_745_platform(self):
        # ESA / GW25K-ETA-G20, three phase
        inverter = self._inverter("9025KNBG00000000")
        self.assertTrue(is_745_platform(inverter))
        self.assertFalse(is_single_phase(inverter))

    def test_nbg_offers_self_use(self):
        inverter = self._inverter("9025KNBG00000000")
        modes = asyncio.run(inverter.get_operation_modes(False))
        self.assertIn(OperationMode.SELF_USE, modes)
