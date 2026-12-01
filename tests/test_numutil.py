import sys
import unittest
from pathlib import Path

_SRC = Path(__file__).resolve().parents[1] / "src"
if str(_SRC) not in sys.path:
  sys.path.insert(0, str(_SRC))

from synth.numutil import clamp_int


class ClampIntTests(unittest.TestCase):
  def test_within_range(self):
    self.assertEqual(clamp_int(5, 0, 10), 5)

  def test_below_lo(self):
    self.assertEqual(clamp_int(-3, 0, 10), 0)

  def test_above_hi(self):
    self.assertEqual(clamp_int(20, 0, 10), 10)

  def test_at_bounds(self):
    self.assertEqual(clamp_int(0, 0, 10), 0)
    self.assertEqual(clamp_int(10, 0, 10), 10)

  def test_lo_greater_than_hi_raises(self):
    with self.assertRaises(ValueError):
      clamp_int(5, 10, 0)

  def test_non_int_value_raises_type_error(self):
    with self.assertRaises(TypeError):
      clamp_int(5.0, 0, 10)
    with self.assertRaises(TypeError):
      clamp_int("5", 0, 10)
    with self.assertRaises(TypeError):
      clamp_int(True, 0, 10)

  def test_non_int_lo_or_hi_raises_type_error(self):
    with self.assertRaises(TypeError):
      clamp_int(5, 0.0, 10)
    with self.assertRaises(TypeError):
      clamp_int(5, 0, 10.0)
    with self.assertRaises(TypeError):
      clamp_int(5, False, 10)


if __name__ == "__main__":
  unittest.main()