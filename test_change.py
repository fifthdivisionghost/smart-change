import math
import unittest

import change


class ChangeTests(unittest.TestCase):
    def test_greedy(self):
        self.assertEqual(change.greedy(788), {500: 1, 200: 1, 50: 1, 20: 1, 10: 1, 5: 1, 2: 1, 1: 1})
        self.assertEqual(change.greedy(0), {})

    def test_greedy_is_best_for_rupees(self):
        for amount in range(0, 1000):
            self.assertEqual(change.pieces(change.greedy(amount)),
                             change.pieces(change.fewest(amount)))

    def test_greedy_can_lose(self):
        self.assertEqual(change.greedy(6, [1, 3, 4]), {4: 1, 1: 2})
        self.assertEqual(change.fewest(6, [1, 3, 4]), {3: 2})

    def test_greedy_can_get_stuck(self):
        self.assertIsNone(change.greedy(6, [4, 3]))
        self.assertEqual(change.fewest(6, [4, 3]), {3: 2})
        self.assertIsNone(change.fewest(5, [4, 3]))

    def test_boxes(self):
        for items in range(50):
            for size in range(1, 12):
                self.assertEqual(change.boxes_needed(items, size), math.ceil(items / size))

    def test_rejects_bad_input(self):
        for call in (lambda: change.greedy(-1), lambda: change.fewest(5, []),
                     lambda: change.greedy(5, [0, 1]), lambda: change.boxes_needed(5, 0)):
            with self.assertRaises(ValueError):
                call()

    def test_describe(self):
        self.assertEqual(change.describe({1: 2, 5: 1}), "1 x 5 + 2 x 1")
        self.assertEqual(change.describe(None), "not possible")
        self.assertEqual(change.describe({}), "nothing to give")


if __name__ == "__main__":
    unittest.main()
