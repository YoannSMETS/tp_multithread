import numpy as np
from manager import QueueClient

from task import Task


class Boss(QueueClient):
    def __init__(self, tasks=10):
        super().__init__()
        self.tasks = tasks

        for _ in range(tasks):
            tache = Task()
            self.task_queue.put(tache)
        print(f" Boss - {tasks} tâches crées")

        for i in range(tasks):
            result = self.result_queue.get()
            np.testing.assert_allclose(result.a @ result.x, result.b, rtol=1e-5, atol=0)
            print(f"Boss - Tâche {i + 1} validée")
        print("Boss - Toutes les tâches sont validées")


if __name__ == "__main__":
    boss = Boss()
