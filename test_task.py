import unittest

import numpy as np

from src.tp_multithreading.task import Task


class testAXB(unittest.TestCase):
    def setUp(self):
        self.task = Task()

    def test_TRUE(self, size=5):
        self.task.work()
        np.testing.assert_allclose(
            self.task.a @ self.task.x, self.task.b, rtol=1e-5, atol=0
        )

    def test_JSON(self, size=5):
        a = Task()
        txt = a.to_json()
        b = Task.from_json(txt)
        self.assertTrue(a == b)


if __name__ == "__main__":
    unittest.main(verbosity=2)
