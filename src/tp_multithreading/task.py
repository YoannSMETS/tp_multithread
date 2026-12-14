import time
import json
import numpy as np


class Task:
    def __init__(self, identifier=0, size=None):
        self.identifier = identifier
        # choosee the size of the problem
        self.size = size or np.random.randint(300, 3_000)
        # Generate the input of the problem
        self.a = np.random.rand(self.size, self.size)
        self.b = np.random.rand(self.size)
        # prepare room for the results
        self.x = np.zeros(self.size)
        self.time = 0

    def work(self):
        start = time.perf_counter()
        self.x = np.linalg.solve(self.a, self.b)
        self.time = time.perf_counter() - start

    def to_json(self) -> str:
        return json.dumps(
            {
                'a' : self.a,
                'b' : self.b,
                'x' : self.x,
                'size': self.size,
                'identifier' : self.identifier
            }
        )

    @staticmethod
    def from_json(text:str) -> "Task":
        pass

    def __eq__(self, other: "Task") -> bool:
        return(
            self.identifier == other.identifier,
            self.size == other.size,
            np.allclose(self.a,other.a),
            np.allclose(self.b,other.b),
            np.allclose(self.x,other.x)
        )

