
import unittest
from contextlib import redirect_stdout
from io import StringIO

from modules.memory_management import (
    first_fit,
    best_fit,
    worst_fit
)


class TestMemoryManagement(unittest.TestCase):

    def setUp(self):
        self.blocks = [100, 500, 200, 300, 600]
        self.processes = [212, 417, 112, 426]

    def test_first_fit(self):
        output = StringIO()

        with redirect_stdout(output):
            first_fit(self.blocks.copy(), self.processes.copy())

        self.assertIn("First Fit", output.getvalue())

    def test_best_fit(self):
        output = StringIO()

        with redirect_stdout(output):
            best_fit(self.blocks.copy(), self.processes.copy())

        self.assertIn("Best Fit", output.getvalue())

    def test_worst_fit(self):
        output = StringIO()

        with redirect_stdout(output):
            worst_fit(self.blocks.copy(), self.processes.copy())

        self.assertIn("Worst Fit", output.getvalue())


if __name__ == "__main__":
    unittest.main()
