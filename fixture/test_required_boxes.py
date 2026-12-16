import unittest


def required_boxes(units, capacity):
    """Return the minimum number of boxes needed, including a partial box."""
    if units < 0 or capacity <= 0:
        raise ValueError("invalid units or capacity")
    return (units + capacity - 1) // capacity


class BoxContract(unittest.TestCase):
    def test_minimum_box_count(self):
        for units, capacity, expected in (
            (0, 5, 0), (1, 5, 1), (5, 5, 1), (11, 5, 3),
            (10**35 + 1, 10, 10**34 + 1),
        ):
            with self.subTest(units=units, capacity=capacity):
                self.assertEqual(required_boxes(units, capacity), expected)

    def test_invalid_inputs(self):
        for units, capacity in ((-1, 1), (5, 0), (3, -2)):
            with self.assertRaises(ValueError):
                required_boxes(units, capacity)
