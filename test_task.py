import unittest

import numpy as np

from task import Task


class testAXB(unittest.TestCase):
    def setUp(self):
        self.task = Task()

    def test_FALSE(self):
        np.testing.assert_allclose(
            self.task.a @ self.task.x, self.task.b, rtol=1e-5, atol=0
        )

    def test_TRUE(self, size=5):
        self.task.work()
        np.testing.assert_allclose(
            self.task.a @ self.task.x, self.task.b, rtol=1e-5, atol=0
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
