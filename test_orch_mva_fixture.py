import unittest

from orch_mva_fixture import admit


class TestOrchMvaFixture(unittest.TestCase):
    def test_admit_2_3_6_returns_true(self):
        self.assertTrue(admit(2, 3, 6))

    def test_admit_2_3_5_returns_true(self):
        self.assertTrue(admit(2, 3, 5))

    def test_admit_2_4_5_returns_false(self):
        self.assertFalse(admit(2, 4, 5))

    def test_admit_raises_value_error_for_negative_inputs(self):
        cases = [(-1, 3, 5), (2, -1, 5), (2, 3, -1)]
        for used, requested, limit in cases:
            with self.subTest(used=used, requested=requested, limit=limit):
                with self.assertRaises(ValueError):
                    admit(used, requested, limit)


if __name__ == "__main__":
    unittest.main()
