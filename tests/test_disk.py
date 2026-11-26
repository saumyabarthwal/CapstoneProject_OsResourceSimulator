
import unittest
from contextlib import redirect_stdout
from io import StringIO

from modules.disk_scheduling import (
    fcfs_disk,
    sstf,
    scan,
    c_scan
)


class TestDiskScheduling(unittest.TestCase):

    def setUp(self):
        self.requests = [82, 170, 43, 140, 24, 16, 190]
        self.head = 50
        self.disk_size = 200

    def test_fcfs(self):
        result = fcfs_disk(self.requests.copy(), self.head)
        self.assertEqual(result, 642)

    def test_sstf(self):
        result = sstf(self.requests.copy(), self.head)
        self.assertEqual(result, 208)

    def test_scan(self):
        result = scan(
            self.requests.copy(),
            self.head,
            self.disk_size
        )
        self.assertEqual(result, 332)

    def test_c_scan(self):
        result = c_scan(
            self.requests.copy(),
            self.head,
            self.disk_size
        )
        self.assertEqual(result, 391)


if __name__ == "__main__":
    unittest.main()
