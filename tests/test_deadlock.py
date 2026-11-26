
import unittest
from contextlib import redirect_stdout
from io import StringIO

from modules.deadlock import (
    detect_deadlock,
    bankers_algorithm
)


class TestDeadlock(unittest.TestCase):

    def setUp(self):
        self.available = [3, 3, 2]

        self.allocation = [
            [0, 1, 0],
            [2, 0, 0],
            [3, 0, 2],
            [2, 1, 1],
            [0, 0, 2]
        ]

        self.maximum = [
            [7, 5, 3],
            [3, 2, 2],
            [9, 0, 2],
            [2, 2, 2],
            [4, 3, 3]
        ]

        self.request = [
            [7, 4, 3],
            [1, 2, 2],
            [6, 0, 0],
            [0, 1, 1],
            [4, 3, 1]
        ]

    def test_deadlock_detection(self):
        output = StringIO()

        with redirect_stdout(output):
            detect_deadlock(
                self.available,
                self.allocation,
                self.request
            )

        self.assertIn("No deadlock", output.getvalue())

    def test_bankers_algorithm(self):
        output = StringIO()

        with redirect_stdout(output):
            bankers_algorithm(
                self.available,
                self.allocation,
                self.maximum
            )

        self.assertIn("P2", output.getvalue())


if __name__ == "__main__":
    unittest.main()
