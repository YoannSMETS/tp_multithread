import numpy as np
from manager import QueueClient

from task import Task


class Boss(QueueClient):
    def __init__(self, tasks=10):
        super().__init__()
        self.nb_tasks = tasks

        for t_id in range(self.nb_tasks):
            tache = Task(identifier=t_id)
            self.task_queue().put(tache)
        print(f"Boss - {self.nb_tasks} tâches créées")

        for i in range(self.nb_tasks):
            result = self.result_queue().get()
            np.testing.assert_allclose(result.a @ result.x, result.b, rtol=1e-5, atol=0)
            print(f"Boss - Tâche {result.identifier} validée")
        print("Boss - Toutes les tâches sont validées")


if __name__ == "__main__":
    boss = Boss()
