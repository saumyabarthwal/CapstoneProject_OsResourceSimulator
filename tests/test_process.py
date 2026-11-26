
import unittest
from contextlib import redirect_stdout
from io import StringIO

from modules.process_scheduling import (
    fcfs,
    sjf,
    round_robin,
    priority_scheduling
)


class TestProcessScheduling(unittest.TestCase):

    def setUp(self):
        self.processes = [
            {"pid": "P1", "arrival_time": 0, "burst_time": 5, "priority": 2},
            {"pid": "P2", "arrival_time": 1, "burst_time": 3, "priority": 1},
            {"pid": "P3", "arrival_time": 2, "burst_time": 8, "priority": 3},
            {"pid": "P4", "arrival_time": 3, "burst_time": 6, "priority": 2}
        ]

    def test_fcfs(self):
        output = StringIO()

        with redirect_stdout(output):
            fcfs(self.processes.copy())

        self.assertIn("FCFS Scheduling", output.getvalue())

    def test_sjf(self):
        output = StringIO()

        with redirect_stdout(output):
            sjf(self.processes.copy())

        self.assertIn("SJF Scheduling", output.getvalue())

    def test_round_robin(self):
        output = StringIO()

        with redirect_stdout(output):
            round_robin(self.processes.copy(), 2)

        self.assertIn("Round Robin", output.getvalue())

    def test_priority(self):
        output = StringIO()

        with redirect_stdout(output):
            priority_scheduling(self.processes.copy())

        self.assertIn("Priority Scheduling", output.getvalue())


if __name__ == "__main__":
    unittest.main()
